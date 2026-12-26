#!/usr/bin/env python3
"""Put one piece of writing into the studio page.

Usage: python3 fill_studio.py piece.json studio.html

Reads the draft and the coach's notes from piece.json, checks them, and writes
a finished page. It only reads and writes the files you name, and uses no network.
"""
import json
import re
import secrets
import sys
from pathlib import Path

BLOCK = re.compile(r'(<script type="application/json" id="piece">).*?(</script>)', re.S)
TEXT = ["id", "kind", "title", "overview"]


def problems(piece):
    if not isinstance(piece, dict):
        return ["piece.json must hold one object"]
    found = [f'"{k}" is missing or empty' for k in TEXT
             if not isinstance(piece.get(k), str) or not piece[k].strip()]
    paragraphs = piece.get("paragraphs")
    if not isinstance(paragraphs, list) or not paragraphs or not all(isinstance(p, str) and p.strip() for p in paragraphs):
        return found + ['"paragraphs" must be a list of the draft\'s paragraphs']
    for name, keys in (("notes", ["quote", "note", "ask"]), ("keep", ["quote", "why"])):
        items = piece.get(name)
        if not isinstance(items, list):
            found.append(f'"{name}" must be a list')
            continue
        for i, item in enumerate(items, 1):
            if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip() for k in keys):
                found.append(f"{name} {i} needs {', '.join(keys)}")
            elif not any(item["quote"] in p for p in paragraphs):
                found.append(f'{name} {i}: these exact words are not in one paragraph: "{item["quote"]}"')
    return found


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    piece = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    found = problems(piece)
    if found:
        sys.exit("Please fix these first:\n- " + "\n- ".join(found))
    for key, default in (("writer", ""), ("context", ""), ("lessons", []), ("connected", True)):
        piece.setdefault(key, default)
    # Every page gets an id of its own, so two pieces never share saved work in one browser.
    piece["id"] = piece["id"].strip() + "-" + secrets.token_hex(4)
    # "<" is written as an escape so nothing in a draft can break out of the data block.
    data = json.dumps(piece, ensure_ascii=False, indent=1).replace("<", "\\u003c")
    page = Path(__file__).with_name("studio-template.html").read_text(encoding="utf-8")
    page, count = BLOCK.subn(lambda m: m[1] + "\n" + data + "\n" + m[2], page)
    if count != 1:
        sys.exit("The studio template is damaged: expected one data block.")
    Path(sys.argv[2]).write_text(page, encoding="utf-8")
    print(f"Wrote {sys.argv[2]} with {len(piece['notes'])} notes.")


if __name__ == "__main__":
    main()
