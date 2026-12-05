# The World Today — 5 December 2026

[![competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/zhumy0323-hue/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/zhumy0323-hue/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

One image summing up the world's news of Saturday 5 December 2026, drawn as a
newspaper front page. `main.py` copies `entry.png` to `/output/entry.png`.

## The day's stories

- **Lead — Kim returns home after China trip.** North Korea's leader ends a
  state visit to Beijing; Xi and Kim agree to tighten ties.
  (Agence France-Presse / The Manila Times, 5 December 2026)
- **Blast at Russia's Sarov nuclear centre kills five.** An explosion and fire
  at the Federal Nuclear Centre; officials say there is no radiation risk.
  (Associated Press / Reuters / USA TODAY, 5 December 2026)
- **62 dead in Papua riots.** Two days of unrest in Indonesia's Papua region
  linked to the independence movement; 62 dead, 69 injured, 11,000 flee.
  (AFP / Reuters, 4–5 December 2026)
- **Senate sends Epstein files bill to Trump.** The US Senate passes a bill
  letting states and victims sue for the Epstein files.
  (Associated Press, 5 December 2026)
- **Gaza floods; RBI lifts rate to 6%.** Winter rain floods displacement camps
  in Gaza; India's central bank raises its repo rate to 6%.
  (UN / Associated Press, 5 December 2026)

## How it is built

`draw_frontpage.py` draws the 1024×1024 front page with Pillow (deterministic:
no randomness, no clock, no network) and writes `entry.png`. `main.py`
(standard library only) copies it to `/output/entry.png`.

Entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261205)
"Sum up 5 December's world news in one image".
