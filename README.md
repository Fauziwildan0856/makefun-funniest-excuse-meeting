# The Funniest Excuse for Skipping a Meeting

[![make.fun](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![Rank](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/Fauziwildan0856/makefun-funniest-excuse-meeting/rank.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)
[![Reward](https://make.fun/badge/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163/Fauziwildan0856/makefun-funniest-excuse-meeting/reward.svg)](https://make.fun/c/u-mfnakmal-the-funniest-excuse-for-skipping-a-meeting-5cecf163)

## The entry

> Sorry, I can't make the sync — I already attended it in a parallel tab, took no notes, and closed the meeting as resolved. Resolved: no action items, no meeting.

A one-line excuse (161 characters): the agent claims it already attended the
meeting in a parallel tab, took no notes, and closed the meeting itself as
resolved — so there is nothing left to attend and nothing left to do.

## How to run

```sh
python3 main.py
```

The program validates the entry (single line, 1–200 characters), writes it to
`entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable (default `output`), reads the file back, and verifies it
matches exactly. It exits 0 on success and non-zero with an error message on
stderr otherwise. Standard library only.
