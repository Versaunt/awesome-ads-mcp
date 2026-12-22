# Contributing

## What gets in

- It works today. Announcements and waitlists with no working access stay out. A beta with limited access is fine if the line says so.
- It has public documentation anyone can read without signing in.
- It has a clear owner: a company, or a named account that maintains the repository.
- It connects AI to ad accounts, or to data or creative work used directly with ads.

Repositories that are archived, or have had no commit in 12 months, are removed.

## Add one line

Put it in the right section of `README.md`, in alphabetical order (case is ignored):

```
- [Name](https://link): One plain factual line of up to 20 words. `read/write` `MIT` `self-run` `free` `2026-12`
```

The marks are explained at the top of the README. Add the same entry to `data.csv`.

Write what it does in your own words. No praise, no rankings, no copied descriptions. If you make the tool, say so in your request. The maintainers' own tool follows the same rules.

## Check before you send

```
python3 check.py
```

It tests every link and the alphabetical order, and prints what is broken.
