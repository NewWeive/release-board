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

## Install

**Claude Code.** Clone this repo into your skills folder:

```bash
git clone https://github.com/NewWeive/release-board.git ~/.claude/skills/release-board
```

To get a newer version later, run `git pull` inside that folder.

**Claude apps.** Download [`dist/release-board.skill`](dist/release-board.skill) and add it under Skills in your settings.

## Set up a board

1. **Ask for one.** In your project, say something like "set up a release board for this project", and mention what is in progress, waiting or done.
2. **Claude builds it.** It creates the page, publishes it privately to your Claude account, fills it with your real work and gives you the link.
3. **Say yes to the pointer.** Claude offers to add one line to your project's `CLAUDE.md`, so that later sessions know the board exists and keep it current.

After that, open the link whenever you want to know where things stand.

## Good to know

- **It is built for one owner.** The board is your view of your own project, not a shared team tool.
- **It needs a Claude app with live Artifacts** (pages that can store data and take comments). Where that isn't available, Claude says so and offers a plain status list in chat instead.
- **Start only works while a Claude session is listening.** If none is, the button says so and you ask in chat.
- **The setup script needs Python 3.**

## Make it your own

The board is a single page file, and its look and wording are meant to be changed: the group names, the colours, the fonts, the title. [`references/customizing.md`](references/customizing.md) lists what is safe to change and the few parts to leave alone. You can also just ask Claude, for example "rename Designs to In review on my board".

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
