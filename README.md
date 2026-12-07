# Listening Age Calculator

A small Python project that estimates a **"listening age"** from my Apple Music Replay 2026 top songs, based on when my favorite music was released.

**My result: a listening age of 54.**

**Try it live:** https://kailamoore-creator.github.io/listening-age/

Built with Python, HTML, CSS, and JavaScript, and hosted on GitHub Pages.

## How it works

People tend to bond most with music from their teenage years. So each song implies an age: how old you'd be today if you were a teenager when that song came out.

```
implied age = (current year - release year) + anchor age
```

- **Current year:** 2026
- **Anchor age:** 16 (an assumption, and easy to change at the top of the script)

Songs are combined with a **rank-weighted average**, so my #1 song counts the most and my #22 song counts the least.

| Method | Avg. release year | Listening age |
|---|---|---|
| Rank-weighted (main result) | 1988.4 | **54** |
| Unweighted (for comparison) | 1986.4 | 56 |

## Data

- 22 songs from my Apple Music **Replay 2026** playlist, entered manually in rank order
- Release years were entered by hand
- I kept the sample at 22 songs on purpose to keep this a small, scoped project

## Design decisions

- **Why rank weighting?** Replay shows the order of songs but not play counts, so rank is the best signal available for what I listen to most.
- **Why manual entry?** I looked at pulling data through the Apple Music API and at reading song titles from a Replay screenshot with OCR. For a fun v1, I chose to type the songs in manually so I could build and test the core calculation first.

## Limitations

- Apple does not publish exactly how Replay ranks songs. It uses plays and time spent listening, so rank is a proxy for how much I listen to a song.
- The 16-year anchor age is an assumption, not a measured value.
- A sample of 22 songs is small, so the result is for fun, not a scientific measurement.
- Release years were entered manually and could contain errors.

## Run it

**In the browser:** open the live link above. The page uses the same logic, rewritten in JavaScript (`index.html`), and lets you enter your own songs.

**In Python:**

1. Install Python 3
2. Download `listening_age.py`
3. Run: `python listening_age.py`

Output includes the weighted average release year, the listening age, and my oldest and newest songs.

## Next steps

- [x] Add a simple web version (GitHub Pages) so others can try it
- [ ] Add a decade breakdown chart
- [ ] Let users upload a Replay screenshot and read the songs with OCR
- [ ] Explore pulling listening data through Apple Music instead of typing it in
- [ ] Look up release years automatically

## About

Built by Kaila Moore, Information Systems student at UNLV.
