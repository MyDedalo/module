# For an AI that builds a MyDedalo module here

The person says in a sentence what they want to see. You make it by changing two files: `mydedalo.json` and `module.json`.
A module is data, not code. Do not add scripts, styles, pages or packages: they do nothing.

## Steps

1. Read `REFERENCE.md`. It has every type of data, block, query and format that exists. What is not there does not exist; do not invent keys or fields.
2. See whether the seven types hold what is asked. If they do not (there are no types of one's own yet), say so and offer the nearest thing that works.
3. Write `module.json`. The first figure or chart answers the person's question, and it also goes on their Home. Then a chart over time, then
   a table, then a form if they want to add something. Three to six blocks are enough.
4. Give `access` the least that works: `read` to show, `add` for a form, `edit` only for `"done": true` on tasks.
5. Fill in `mydedalo.json`: a new `name` that says what it is and stays for good, `title`, `description` (at most 200 characters, only what is true), `tags` from the
   list. Ask the person which name to use as `author`; do not guess it.
6. Run `python3 check.py` until it says "Good". It names every problem with its place. Without a terminal, say that the result is under "Actions" on GitHub.
7. Rewrite the first lines of `README.md`: what the module shows, and what it uses. Leave out our instructions if the person wants to publish it.

## Try it

When you are connected to the person's MyDedalo, call `save_module` with what `python3 check.py show` prints. It waits until they approve it there. You cannot approve it.

## Often wrong

- Money out is negative. For spending add `"where": {"amount": {"lte": "0"}}`. Currencies are never added up.
- `sport` and `kind` are in small letters: `"run"`, `"weight"`.
- A figure has no `group`, a chart must have one, and only a table has `sort` and `limit`.
- `format` must fit the field: `duration` for `_s`, `distance` for `_m`, `energy` for calories, `money` for amount, else `number`.
- The title of a block says for when: "Distance this week".
- Leave `name`, `title`, `version` and `description` out of `module.json`: they come from `mydedalo.json`.

## Do not

- change `check.py`, `.github/` or `REFERENCE.md`;
- write that MyDedalo made, checked or approved it, or use that name in the title, name or author;
- put anybody's data into the repository: it is public.

After each change that people should get: a higher `version`, and `changes` in `mydedalo.json` with what is new.
