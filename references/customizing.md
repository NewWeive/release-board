# Customizing the board page

The page is one self-contained file: `.claude/release-board/board.html` in the project, copied from `assets/board.html`. Edit the project's copy, never the template, and republish it to the same artifact so the board keeps its URL, its rows and its read state. Omit `capabilities` and `icon` on a republish; the stored ones carry forward.

Only the session that first published the file can republish by file path alone. From any other session, pass the board's `url` (from `board.md`) and read the artifact first (Artifact `read` with that URL): without the URL the publish creates a second, empty board, and without the read it is refused. The live page may also be newer than the local file; if so, start from the live one.

## Bringing an older board up to the current template

A board keeps the page it was published with; a newer `assets/board.html` in this skill doesn't reach it by itself. To pick up fixes, compare the project's copy with the template (`diff`), carry over the changes you want by hand so the project's own wording, groups and colours survive, and republish to the board's URL as above. The rows and the read state are stored apart from the page and are not touched.

## Title

The name appears twice: in `<title>` (the artifact's name in the gallery and the browser tab) and in the `<h1>`. Keep them the same. Keep the title stable once published.

## Groups

The sections and their headings are the `GROUPS` array near the top of the script:

```js
const GROUPS = [
  { key: "input",  label: "Needs your input" },
  { key: "wip",    label: "In progress" },
  { key: "design", label: "Designs" },
  { key: "merge",  label: "Done, waiting to merge" },
  { key: "queued", label: "Queued" },
  { key: "done",   label: "Done" },
];
```

- Change a `label` freely: "Waiting to ship", "In review".
- Reorder the entries to reorder the sections.
- Keep the keys `queued` and `done`: Start buttons hang off `queued`, and the day folding off `done`.
- A new key needs a matching `group` value in the rows and, for a coloured dot beside its heading, a `.g-<key> .ghead::before` rule in the CSS.
- A row whose `group` matches no key is not shown. After renaming a key, update the rows in one batch.

## Colours

The palette is a set of tokens in the `:root` block at the top of the `<style>`, with dark values repeated in the two blocks under it (`@media (prefers-color-scheme: dark)` and `:root[data-theme="dark"]`). Change a token in all three places, or one theme will show the old colour.

- `--amber`, `--amber-soft`: the unread highlight. `--amber-strong` and `--amber-foreground`: the fill and the text of the "Added" / "Updated" tag, white on a deeper amber. They are set once and used in both themes; the fill is deeper than `--amber` on purpose, because white on the lighter amber is too faint to read. If you change either, check the tag is still easy to read in light and dark.
- `--tone-input`, `--tone-wip`, `--tone-done`: the dots beside the group headings.
- `--primary`: the Start button.

## Fonts

The template uses system fonts and loads nothing from another site, so opening the board makes no third-party request. To use a web font, add a Google Fonts `<link rel="stylesheet">` under the `<title>` (the only font host an Artifact page may load from) and put the family first in `--font-sans` or `--font-mono`, keeping the fallbacks.

## Wording

The subtitle under the title, the empty-state sentence, the Start button notes and the slot labels ("Testing · slot", "In merge test · slot", "Waiting for a slot") are plain strings in the file. Search for the sentence and edit it. The text a Start press sends ("Start TICKET (title) — sent from the release board.") is in `startControls`; if you change it, the session that receives it must still be able to tell which ticket it names.

## Things to leave alone

- The unread rule (`isUnread`) and the read stamp (`markRead`). A read is stamped with the `updatedAt` it acknowledges, not with the viewer's clock, so a phone whose clock is off can't hide an update.
- Setting text with `textContent`. Row content is data and must never be inserted as HTML.
- The side gutter and safe-area rules on `body` and `body::before`, which keep the page clear of a phone's system bars.
