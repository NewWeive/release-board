# Release Board

A skill for Claude that gives your project a live status page, kept up to date by Claude while it works.

Created by Li-Wei Chen. It is free to use and free to change: redesign it, customize it for your own way of working, or build something new on top of it. You don't need to ask.

## The problem it solves

When Claude works on a project for hours or days, the only record of where things stand is the chat itself. That causes four problems:

- **You can't see the state at a glance.** To know what's finished and what's left, you scroll through the conversation or ask for a summary, which is out of date an hour later.
- **You can't tell what changed while you were away.** Coming back after lunch or the next morning, nothing shows you what moved.
- **Things waiting on you get buried.** A decision only you can make sits in the middle of a long message while the work stalls.
- **Starting the next task means typing it out,** even when the next piece of work is already agreed.

## What you get

One private web page with a link, which you can open on your computer or your phone. Every piece of work is one row, sorted into groups:

| Group | What sits there |
|---|---|
| Needs your input | Decisions and checks only you can do |
| In progress | What Claude is working on now |
| Designs | Designs or specs being drawn up, or waiting for your pick |
| Done, waiting to merge | Finished and tested, not yet released |
| Queued | Agreed, not started |
| Done | Finished work, folded by day |

Groups with nothing in them don't show.

Three things make it more than a list:

- **Changed rows are highlighted.** Any row Claude added or updated since you last looked is amber. Tap it to mark it read.
- **Queued rows have a Start button.** Pressing it sends the request to Claude. A row that can't start yet shows what it is waiting for.
- **Claude updates it as things happen.** A ticket starting, tests passing, a blocker appearing: each one is written to the board at that moment, not at the end of the day.

## Getting started

This takes you from nothing to a working board.

### Before you start

You need:

- **Claude Code**, signed in. The board has been tried in Claude Code inside the Claude desktop app.
- **Python 3**, which the setup script uses. Check with `python3 --version`.
- **git**, only if you install with the one-line command below.

### Step 1: Install the skill

**With git (Mac or Linux).** In a terminal, run:

```bash
git clone https://github.com/NewWeive/release-board.git ~/.claude/skills/release-board
```

**Without git.** On this page, click **Code**, then **Download ZIP**. Unzip it, rename the folder from `release-board-main` to `release-board`, and move it into the `.claude/skills` folder in your home folder.

**In the Claude apps instead.** Download [`dist/release-board.skill`](dist/release-board.skill). In Claude, go to **Customize > Skills**, click **+**, then **Create skill**, then **Upload a skill**. Code execution has to be switched on in your settings. If the upload refuses the file, rename it to end in `.zip`; it is the same file.

### Step 2: Check Claude can see it

Open Claude Code and type `/release-board`. If it doesn't appear in the list, type `/reload-skills` and try again.

### Step 3: Ask for a board

Open your project in Claude Code and describe where things stand, in your own words. For example:

> Set up a release board for this project. The checkout redesign is in progress, the coupon field is finished and waiting to merge, gift cards are agreed but wait on the coupon field, and I still owe you a decision on the refund wording.

You don't need ticket numbers. Claude gives each piece of work a short name and tells you what it chose.

### Step 4: Approve what Claude asks

Claude asks permission to run the setup script, publish the page and add your rows. The page is private to your Claude account. Claude also saves the board's link in a `.claude/release-board` folder inside your project; keep that folder out of a public repo.

### Step 5: Open the link

Claude gives you a link. On the page:

- **Amber rows are new or changed** since you last looked. Tap a row to mark it read, or use "Mark all read".
- **"Needs your input"** at the top is the list of things only you can do.
- **Done** is folded by day.

### Step 6: Say yes to the pointer

Claude offers to add one line to your project's `CLAUDE.md`. Accept it. Without it, a new Claude session doesn't know the board exists and won't keep it current.

### Step 7: Keep working as usual

Claude updates the board whenever something starts, finishes, gets blocked or needs you. If it ever looks behind, say "update the board".

### Step 8: Use the Start buttons

Each queued row has a **Start** button. Pressing it sends the request to the Claude session that made the board, and that session hands the ticket to a new session of its own. Several tickets can then run at once, and the board keeps listening for the next press.

- **In the Claude desktop app,** a "New session" card appears in the board's chat. Click it once and the ticket starts.
- **In chat,** saying "start CART-3" works too, and starts the session straight away.
- **Where Claude can't open new sessions,** it does the work in the board's own session and says so on the row.

Start only works while the session that made the board is open. In a later session, paste the board's link into the chat first, so that session can listen. If you'd rather keep every ticket in one session, tell Claude and it will note that for the board.

### Step 9: Make it yours

Ask Claude for changes in plain words, for example "rename Designs to In review" or "use our brand colour for the highlight". See [Make it your own](#make-it-your-own) for what can change.

### Step 10: Get updates

If you installed with git, run `git pull` inside `~/.claude/skills/release-board`. Otherwise download the repo again. A board you already made keeps the page it was published with; ask Claude to bring it up to the current template.

### If something goes wrong

| What you see | What it means |
|---|---|
| Claude says it can't make a live board here | Your Claude app doesn't support live pages in this place. Claude offers a plain status list in chat instead. |
| Start says "No Claude session is listening" | Paste the board's link into a Claude Code chat for that project, then try again. |
| Claude wants to make a second board | The saved link is missing from this copy of the project. Tell Claude the board already exists and paste its link. |

## Good to know

- **It is built for one owner.** The board is your view of your own project, not a shared team tool.
- **It needs a Claude app with live Artifacts** (pages that can store data and take comments). Where that isn't available, Claude says so and offers a plain status list in chat instead.
- **Keep secrets off it.** A board gets screenshotted and left open on a second monitor. The skill tells Claude to write no keys, passwords or personal details into the rows.

## Make it your own

The board is a single page file, and its look and wording are meant to be changed: the group names, the colours, the fonts, the title. [`references/customizing.md`](references/customizing.md) lists what is safe to change and the few parts to leave alone.

If you take it further and change how the skill itself behaves, [`SKILL.md`](SKILL.md) is the place to start: it holds the instructions Claude follows.

## What's in this repo

```
SKILL.md       the instructions Claude follows
assets/        the board page template
references/    notes Claude reads when customizing a board or using the slots panel
scripts/       the script that makes a new board page from the template
evals/         test cases for the skill (not part of the package)
dist/          release-board.skill, the packaged copy for the Claude apps
tools/         the script that rebuilds that package
```

After changing the skill, rebuild the package with `python3 tools/build_package.py`.

## License

[MIT](LICENSE). Use, copy and change it freely; keep the copyright notice.
