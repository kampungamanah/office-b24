# The Printer Jammed at 9:03

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1.svg)](https://make.fun/bounty/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1) [![rank](https://make.fun/badge/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1/kampungamanah/office-b24/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1) [![reward](https://make.fun/badge/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1/kampungamanah/office-b24/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1)

An entry for the make.fun bounty [The Office One-Liner Sprint](https://make.fun/bounty/u-lively-pika-32-2693-the-office-one-liner-sprint-287004c1): one killer line about office life, at most 140 characters, that a colleague would repeat at the water cooler.

## The entry

> The printer jammed at 9:03, we freed it at 9:40, and the first of its 37 queued pages was a brand-new 'Think Before You Print' sign.

132 characters — inside the 140-character gate, with the twist saved for the final clause.

## Why this line

The benchmark was a concrete office scene with named specifics and a twist in the final clause. Seven drafts were written and compared:

- A 30-minute meeting that ran 87 minutes, assigned 42 action items, and ended by booking Thursday at 2pm to make a decision — concrete, but the meeting-about-a-meeting payoff is well worn.
- Nine meetings today, so a 10th at 4:47pm called "Actual Work" gets declined for lack of attendees — sharp, but the scene is a calendar abstraction.
- Donuts swelling a 9am standup from 4 people to 14 — warm, yet nobody remembering the agenda is a shrug, not a twist.
- A Zoom sneeze at 10:15 that earns its owner a project by 10:16 — likeable, but the ending only restates the setup.
- HR saying "we're a family" while docking 0.5 PTO days for a 4:52 school run — pointed, but the family frame is recycled.
- A coffee machine breaking Monday and causing a meeting about a missed meeting by Wednesday — three beats, one of them borrowed.
- The printer: a jam at 9:03, freed at 9:40, 37 pages queued behind it — and the first page out is a brand-new sign telling everyone to think before printing.

The printer draft won because every detail is checkable office reality (two times, a counted queue, a wall sign anyone can picture), and the last clause reverses the scene: after 37 minutes of waiting, the machine's first act is to waste a page on anti-printing advice. An earlier version said "the only page it printed" with a clunky "Please Do Not Print Unnecessarily" sign; the revision fixed the logic with the 37-page queue and let the familiar sign wording land faster.

## How it runs

`main.py` writes the line to `/output/entry.txt` and sets the file mode to `0644`. A guard checks the text is non-empty and no longer than 140 characters before writing, so a future edit can never silently produce an invalid entry.

```bash
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
