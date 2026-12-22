# Make a module for MyDedalo

A module is a page of figures, charts, tables and forms over a person's data. It has no code: you say what to show, and
MyDedalo works it out. So it cannot send anything anywhere, and it uses only what the person approves.

This one works as it is: **My sleep** shows how long you sleep and lets you add a night. Change it into yours. It takes about ten minutes, all in
the browser.

## 1. Make your own copy

You need a free GitHub account.

1. At the top of this page choose **Use this template**, then **Create a new repository**.
2. Give it a name, choose **Public**, and create it.

You can do this as often as you like: one repository for each add-on.

**If you use Fork instead**, that works too, but GitHub allows only one fork for each account, and it switches two things off in
a fork. Turn them on: **Actions**, then the button that enables workflows; and **Settings**, **General**, **Features**, then
**Issues**, so that people can report problems.

## 2. Change it

Open a file, choose the pencil, change it, and commit. There are two that matter:

- **`mydedalo.json`** says what it is. Change `name`, `title`, `description`, `author` and `tags`. The name stays the same for good.
- **`module.json`** is the page. `access` says what it may use, `blocks` what it shows, from top to bottom.

A first change to try: in the first block write `"range": "4_weeks"` instead of `"7_days"`, and "last 4 weeks" in its title.

Everything you can write is in [REFERENCE.md](REFERENCE.md): the data there is, the five kinds of block, and the questions they can ask.

**Or let an AI write it.** Give it this repository and one sentence, such as "a module that shows what I spent on eating out each week".
[AGENTS.md](AGENTS.md) tells it how.

## 3. Test it

GitHub checks your add-on each time you save. Open **Actions** and the newest run: a green tick means it is right. If not, the page
of the run says what is wrong, and where.

On your own computer, with Python 3.10 or newer: `python3 check.py` (on Windows `python check.py`). It is the same check that
MyDedalo makes when an entry is added.

The check cannot know whether your page is useful. Look at it with no data, with one entry, and with a year of entries.

## 4. Try it in your own MyDedalo

You need an AI that is connected to your MyDedalo, such as Claude (the start page there shows how).

1. Under **Actions**, open the newest run. Below **Try it** is a text. Copy all of it. (On your own computer: `python3 check.py show`.)
2. Give it to your AI. It proposes the module.
3. Open MyDedalo. You see what the module wants to use and what it looks like. Approve it.

To change it, do the same again. To take it away, remove it in its settings; your data stays.

## 5. Hand it in

1. Is the tick under **Actions** green, and your name in `mydedalo.json`?
2. Open the page of your newest commit (**Commits**, then the top one) and copy its whole id: 40 letters and digits.
3. Fill in [the form](https://github.com/MyDedalo/marketplace/issues/new?template=hand-in.yml).

We add exactly this commit. What you change afterwards reaches nobody until you hand it in again, with a higher `version`.
At first people see **Not checked**. When one of us has read it, they see **Checked by MyDedalo**, with the date and what we looked at. A new version
is "Not checked" again; until then, people who have the checked one keep it. We cannot promise when we get to it.

People may install a module without code before we have read it, after a warning.

**What we look at in a safety check**

- It asks for no more than it needs: `read` when it only shows, `add` when it has a form, `edit` only to tick off tasks.
- It does what its description says, and its titles say truly what the numbers are, and for when.
- Nobody could take it for somebody else's, or for one of ours.
- It tells nobody what to do about their health or money as if it knew.

## When blocks are not enough

A module can also be a small web page with code of its own, such as a timer. Those are switched off on most servers, open only in some browsers, and
can be installed only after we have read every line. This starter is not for them. Begin with blocks.

## Licence

MIT, see [LICENSE](LICENSE): everybody may use and change it, also what you make from it. You may choose another licence for your own work.
Then change `licence` in `mydedalo.json`, add its text, and keep our notice for the parts that came from here.
