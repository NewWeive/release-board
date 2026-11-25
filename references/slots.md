# The slots panel

Use it when work has to take turns on something scarce: device simulators, a staging environment, a GPU, a shared test database. It answers the two questions an owner asks while waiting: who is testing right now, and who is next.

The panel is driven by one document, `meta/slots` (collection `meta`, doc id `slots`). When the document doesn't exist the panel is hidden and no line carries a slot label. Delete the document to turn the panel off.

## The document

```json
{
  "label": "Test runners",
  "max": 2,
  "slots": [
    { "ticket": "CART-3", "task": "checkout tests", "device": "runner-a", "since": "2030-01-15T13:47:00Z" },
    { "ticket": "", "task": "", "device": "", "since": "" }
  ],
  "queue": ["AUTH-2", "GIFT-1"],
  "updatedAt": "2030-01-15T13:50:00Z"
}
```

| Field | Meaning |
|---|---|
| `label` | The panel's heading. Name the resource in the project's words: "Test runners", "Staging", "GPU". Defaults to "Test slots". |
| `max` | How many slots exist. The panel draws this many rows; one without a `ticket` shows as Free. |
| `slots[].ticket` | The id of whoever holds the slot, spelled exactly as on its board line. |
| `slots[].task` | A few words on what it's running. |
| `slots[].device` | Optional: which machine, simulator or environment. |
| `slots[].since` | ISO UTC time the slot was granted. |
| `slots[].covers` | Optional list of ticket ids this run is testing on behalf of, for a run that tests several merged branches at once. |
| `queue` | Ticket ids waiting for a slot, in order. Plain strings, one id each. |
| `updatedAt` | ISO UTC time of this write. |

## What the lines show

The page works the labels out from this document; no board line needs an extra field.

- **Testing · slot N** - the line's ticket holds slot N.
- **In merge test · slot N** - the ticket is listed in a holder's `covers`.
- **Next for a slot** / **Waiting for a slot · #N** - the ticket is in `queue`, at that position.

Done lines never show a label.

## Keeping it true

- Rewrite the document every time a slot is granted or freed, pinned with `if_version`, with `updatedAt` from `date -u +%Y-%m-%dT%H:%M:%SZ`. Labels go stale silently otherwise: a line keeps saying "Testing" long after the run ended.
- Spell ticket ids exactly as on the lines. The match is exact, so `cart-3` won't label `CART-3`.
- Keep `queue` to bare ids. Put what the run is for in the ticket's own line. Anything longer in the queue shows up as a long chip and labels nothing.
- A merge run that tests several tickets holds one slot under its own id (`MERGE`, `NIGHTLY`) and lists those tickets in `covers`. Don't also put them in `queue`, or the Next chips show them as still waiting for a run of their own.
- If only one run is allowed for a while (a quiet machine, a long job), set `max` to 1 for that time, so the panel doesn't advertise a Free slot nobody may use.
