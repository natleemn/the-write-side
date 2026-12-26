# The Write Side

**The writing coach on your side.** By Natasha Lee.

On-demand writing coach: your complete writing feedback loop. Get feedback on your next draft whenever you need it. Spar with the coach until you're happy. Save your preferences and use them next time.

Paste in a draft and the coach picks the few lines that need work, tells you what a reader will trip over, and asks you a question that helps you fix it. Your draft sits on one side of the page and the coach sits on the other. You can argue with it, ask it to write a line for you, or keep your own.

## What you need

A Claude account. The coach works in Claude Code. In Cowork and in normal Claude chat, the page may not open. If it doesn't, you'll get the same coaching in the chat instead.

## Install it

In Claude on the web or in the desktop app:

1. Open **Customize**, then **Plugins**.
2. Choose **Add**, then **Add marketplace**. (A marketplace is just the list a plugin comes from. Nothing is sold here.)
3. Paste the link to this page.
4. Choose **The Write Side** and add it.

In Claude Code, type these two lines:

```
/plugin marketplace add natleemn/the-write-side
/plugin install the-write-side@the-write-side
```

If you use Claude through work, your admin may have turned plugins off.

## Use it

Start a new chat, type `/`, choose **coach** and paste in your draft.

| Command | What it does |
| --- | --- |
| `/the-write-side:coach` | Reads your draft and gives you notes |
| `/the-write-side:learn` | Remembers what you told the coach about your writing |

When you've finished a piece, press **Finish** on the page, copy the text and paste it back into Claude. The coach will suggest rules to remember.

## Your own rules

The coach starts with 15 principles, which you can read in [principles.md](plugins/the-write-side/skills/coach/principles.md). Your own rules go in a file called `My writing rules.md`, and they win whenever the two disagree.

The file is yours. It stays in your folder, updates can't change it, and you can edit or delete it at any time. In normal chat, Claude can't save the file for you, so it gives you the text to add to a Claude Project.

## Your privacy

This plugin doesn't send your writing to its author, and it has no tracking. Your drafts go to Claude, in the same way as anything else you type there. The page talks only to Claude, through your own account, and loads nothing from anywhere else. It is private unless you share it.

Worth knowing before you coach something confidential:

- Each message to the coach sends Claude your whole post as it stands, your rules and your chat about that note.
- While **Coach replies to my edits** is on, the coach sees each paragraph you change or cut as soon as you click away. Switch it off if you'd rather it waited for you to ask.
- The page keeps your first draft as well as your edits. Use **Copy post** for your final text, and don't pass the page on as the finished piece.
- Your progress is saved in your own browser. **Erase my saved progress**, under your post, clears it.
- The text from the **Finish** button holds the lines the notes were about that are still in your post, what you said and what you rewrote. It doesn't add your whole post. Read it before you copy it.
- `My writing rules.md` is saved in the folder you're working in. If you share that folder, the people in it can read your rules.

Talking to the coach on the page uses your own Claude plan. The page asks for Claude's most capable model and uses the best one your plan allows.

## What you may do with it

It's free to use and change, including at work. You can't use it to make a product that competes with it. The full terms are in [LICENSE.md](LICENSE.md).
