# Reference

## mydedalo.json

| Key | What it is |
|---|---|
| `kind` | `connector`, `module`, `plugin` or `theme` |
| `name` | 2 to 40 small letters, digits and hyphens. It stays the same for good |
| `title`, `author`, `licence` | What people see. At most 60, 60 and 40 characters |
| `description` | At most 200 characters |
| `version` | Three numbers. Every new version needs a higher one |
| `tags` | 1 to 5 from the list |
| `main` | A module: its `.json` file, or a folder with `module.json`, `index.html` and its scripts. A theme: its `.json` file. A connector or plugin: its file or folder |
| `icon` | Optional: a square PNG or JPEG of at most 100 kB, or the name of one of our own icons |
| `screenshots` | Optional: at most 5 PNG or JPEG pictures of at most 500 kB each |
| `min_app`, `changes` | Optional: the oldest MyDedalo it works with, and what is new (500 characters) |
| `access`, `needs`, `sends_out` | Connectors only: what it adds (`{"workout": "add"}`), what one needs for it, and what it sends to whom |

**The tags there are:** `health`, `training`, `food`, `sleep`, `mind`, `money`, `tasks`, `habits`, `notes`, `calendar`, `reading`, `learning`, `home`, `travel`, `data-in`, `charts`, `timer`, `look`, `dark`, `light`.

Below is what goes into `module.json`.

## The data you can use

Units are in the names: `_s` seconds, `_m` metres, `_g` grams. `calories` is kcal. Fields with * are always there.

| Type | Fields | Its day is |
|---|---|---|
| `workout` | `start`*, `sport`*, `duration_s`, `distance_m`, `calories` | when it started |
| `sleep` | `start`*, `end`*, `duration_s` | the morning it ended |
| `measurement` | `at`*, `kind`*, `value`*, `unit` | when it was measured |
| `transaction` | `date`*, `amount`*, `currency`*, `description`, `category` | its date |
| `meal` | `at`*, `name`*, `calories`, `protein_g`, `carbs_g`, `fat_g` | when it was eaten |
| `task` | `title`*, `due`, `done_at` | when it is due |
| `event` | `title`*, `start`*, `end`, `location` | when it starts |

Every type also has `source`: `web`, `garmin:...`, and so on. `sport` and `kind` are always in small letters. There are no types of your own yet.

The examples below use this data. Today is Monday 21 December 2026, in Rome.

```json data
{
  "workout": [
    {"start": "2026-12-15T07:00:00+01:00", "sport": "run", "distance_m": 8000, "duration_s": 2700},
    {"start": "2026-12-18T18:00:00+01:00", "sport": "ride", "distance_m": 20000, "duration_s": 3600},
    {"start": "2026-12-21T07:00:00+01:00", "sport": "run", "distance_m": 5000, "duration_s": 1650}
  ],
  "transaction": [
    {"date": "2026-12-01", "amount": "1900.00", "currency": "EUR", "description": "Salary", "category": "income"},
    {"date": "2026-12-03", "amount": "-42.10", "currency": "EUR", "description": "CAFFÈ ROMA", "category": "eating out"},
    {"date": "2026-12-19", "amount": "-12.50", "currency": "EUR", "description": "Bakery", "category": "groceries"},
    {"date": "2026-12-20", "amount": "-30.00", "currency": "CHF", "description": "Train", "category": "travel"}
  ],
  "task": [
    {"title": "Renew the passport", "due": "2026-12-20"},
    {"title": "Buy oat milk", "due": "2026-12-21"},
    {"title": "Call Ada", "due": "2026-12-22", "done_at": "2026-12-19T12:00:00+01:00"}
  ],
  "sleep": [
    {"start": "2026-12-20T23:00:00+01:00", "end": "2026-12-21T06:30:00+01:00"}
  ]
}
```

## Blocks

Every block may have a `title` (at most 80 characters) and `"hidden": true`.

### Figure: one number

```json block
{"kind": "figure", "title": "Run this week", "format": "distance", "compare": true,
 "query": {"from": "workout", "where": {"sport": "run"}, "range": "this_week", "sum": "distance_m"}}
```

`compare` adds the same number for the period before. For `this_week` and `this_month` that is the same days of last week or last
month: on a Wednesday, last Monday to Wednesday.

```json result
{"value": 5000, "previous": 8000}
```

### Chart: a number for each day, week, month or category

```json block
{"kind": "chart", "title": "Time by sport", "style": "bar", "format": "duration",
 "query": {"from": "workout", "range": "4_weeks", "group": "sport", "sum": "duration_s"}}
```

```json result
{"points": [{"key": "run", "value": 4350}, {"key": "ride", "value": 3600}]}
```

`style` is `bar` or `line`. `group` is `day`, `week` (named by its Monday), `month`, or a text field. Text groups come largest first, at most 100.
Days without anything are left out of the answer; the chart draws them as empty.

### Table: the entries themselves

```json block
{"kind": "table", "title": "To do", "columns": ["title", "due"], "done": true,
 "query": {"from": "task", "where": {"done_at": null, "due": {"lte": "today"}}, "sort": "due", "limit": 10}}
```

```json result
{"rows": [{"id": "…", "title": "Renew the passport", "due": "2026-12-20"}, {"id": "…", "title": "Buy oat milk", "due": "2026-12-21"}], "more": false}
```

At most 8 columns and 100 rows at a time (20 when you say nothing); people can ask for more. `sort` is a field; with `-` in front the largest
or newest first. `done` puts a tick box on each task. It needs `"task": "edit"`.

### Form: add an entry

```json block
{"kind": "form", "title": "Quick note of a payment", "creates": "transaction", "fields": ["amount", "currency", "category", "date"]}
```

Leave `fields` out for all of them. Required fields must be in the list, except dates and times: those become now. It needs `add` or `edit`.

### Notes: a folder of notes

```json block
{"kind": "notes", "title": "Training notes", "folder": "training"}
```

The 20 changed last. `""` is all notes. It needs `"note": "read"`.

## Queries

| Key | What |
|---|---|
| `from` | The type. It must be in `access` |
| `where` | Conditions; all of them must hold |
| `range` | `today`, `this_week`, `this_month`, `7_days`, `4_weeks`, `8_weeks`, `12_months`, `all`. The current day, week or month is always part of it |
| `sum`, `avg`, `min`, `max` | The name of a number field. Or `"count": true`. Exactly one, for figures and charts |
| `group` | For charts |
| `sort`, `limit` | For tables |

Weeks start on Monday. Days are the person's own, in their time zone.

**Conditions:** a value, `null` (not set), or one or more of `gte` (at least), `lte` (at most), `in` (one of these) and `contains` (part of a
text; capitals do not matter, in any language). A date may be `"yesterday"`, `"today"` or `"tomorrow"`.
`source` without a colon means all of that kind: `"garmin"` finds every `garmin:...`.

```json block
{"kind": "figure", "title": "Coffee", "format": "money",
 "query": {"from": "transaction", "where": {"description": {"contains": "caffè"}, "amount": {"lte": "0"}}, "range": "this_month", "sum": "amount"}}
```

```json result
{"value": "-42.10", "currency": "EUR"}
```

**What two devices saw counts once**, in every block. You do not have to do anything for it.

**Kilograms and pounds** in one figure or chart are worked out in the unit used most. Other units that differ are refused: choose one with
`where`.

## Money

Amounts are text, such as `"-12.50"`, because they are exact. Money out is negative. To leave income out: `{"amount": {"lte": "0"}}`.

**Currencies are never added up.** With more than one, you get one answer for each, in `split`:

```json block
{"kind": "figure", "title": "Spent", "format": "money",
 "query": {"from": "transaction", "where": {"amount": {"lte": "0"}}, "range": "this_month", "sum": "amount"}}
```

```json result
{"value": null, "split": [{"currency": "CHF", "value": "-30.00"}, {"currency": "EUR", "value": "-54.60"}]}
```

## Formats

| `format` | For |
|---|---|
| `number` | Counts, and fields without a unit in their name |
| `duration` | Fields that end in `_s` |
| `distance` | Fields that end in `_m` |
| `energy` | `calories` |
| `money` | `amount` |

## When something is wrong

You get every problem at once, each with its place. This block:

```json wrong
{"kind": "figure", "format": "number", "query": {"from": "transaction", "range": "this_week", "sum": "amout"}}
```

is refused with:

```text problem
blocks[0].query.sum: must name a number field of transaction: amount.
```

And this one, in a module that has no access to sleep:

```json wrong
{"kind": "chart", "style": "line", "format": "duration", "query": {"from": "sleep", "range": "4_weeks", "group": "day", "avg": "duration_s"}}
```

```text problem
blocks[0].query.from: reads sleep, so add "sleep": "read" (or more) to the module's access.
```
