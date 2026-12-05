[![reward](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/dengjunqian2/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/dengjunqian2/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# THE WORLD IN ONE DAY — Friday 4 December 2026

A newspaper-front-page image summing up the world news of Friday
4 December 2026, as reported by 16:00 UTC. Entry v2 for the
make.fun competition `news-image-20261204`.

See [the bounty page](https://make.fun/bounty/news-image-20261204).

## The image

- 1024 x 1024 PNG, one file: `entry.png`
- Masthead names the day: **FRIDAY 4 DECEMBER 2026**, with the fixed line
  **AS OF 4 DEC 2026 · 16:00 UTC**
- 3 lead stories (Kyiv mall strike, US Senate Epstein files bill, India
  women's reservation bills) plus 52 further stories in a grid — **55
  stories** across politics, conflict, diplomacy, markets, tech, science,
  sport, culture, weather and disasters
- Every story has a code-drawn pictogram, a short headline and a one-line
  factual summary. No hype, no speculation, no invented numbers.

## How to run

```sh
python3 main.py
```

Writes `out/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
Standard library only — no network, no fonts, no external assets. The
program draws everything itself: its own 5x7 bitmap font, its own PNG
encoder (zlib + struct), and geometric icons. Two runs produce
byte-identical output (deterministic: fixed constants, sorted iteration,
no wall-clock time, no randomness).

## Stories and sources

All stories were verified from news reported by 16:00 UTC on
4 December 2026 (sources: Reuters, AP, AFP, BBC, Al Jazeera, The Economic
Times, The Times, and the Dec 4 news round-ups). Events are from
4 December or were first reported on 4 December; late Dec 3 events
reported in the Dec 4 news cycle are included as reported that day.

Leads: Russian strikes hit a Kyiv shopping mall, killing four, on a third
straight day of attacks; the US Senate passes the Epstein Files
Transparency Act II by voice vote and sends it to Trump (the House had
backed it 419-4); India's Rajya Sabha clears three delimitation and
women's reservation bills, 177-65.

Grid (52): Sarov nuclear centre blast kills five; four Syrian officers die
at a Saudi base; Trump signs the permitting overhaul; Bitcoin hits a
two-year low; UAE quits the Sudan peace Quad; UN warns of a $2.8bn hunger
gap; Kim Jong Un wraps his state visit to China; Hasina delays her
Bangladesh return; Nepal declares 3,915 August flood missing dead (toll
above 5,000); Rubio warns of Ukraine war spillover; up to 500 foreign
troops may deploy to Gaza's Rafah within 60 days; UN report on Lebanon;
Norway to axe the Nobel committee chief; Kristersson re-elected in Sweden;
ADB $350m for Bangladesh schools; Nepal's Kathmandu Valley Vision 2040;
Romania president defends speech; Ladakh votes in hill council polls;
Flipkart names Rohit Bhagat CEO; Anthropic plans an India AI lab; RBI
hikes the repo rate 50 points to 6%; Nvidia chief grilled on China chips;
94,584 cars recalled by five makers in South Korea; Razorpay files IPO
papers; UP sugarcane price up to Rs 450 a quintal; Gukesh draws Game 8
(Sindarov leads 5-3); Haaland's 100th goal at the Etihad; Arsenal held by
Brentford; Manchester United lose at Newcastle; Gagan Narang elected
unopposed to lead the Indian Olympic body; Abhishek Sharma hits 140; CAT
2026 answer key; strongest El Nino set to peak; ancient mountain range
found; Turkey M5.5 quake; Alaska M5.7 quake in the Bering Sea; DRDO gets a
new chairman; four tigers found dead in Maharashtra; migrant boat capsizes
off Mauritania (more than 100 feared dead); Fort Hood execution set for
Dec 5 as lawyers appeal; US man held over temple threat; settlers set fire
to churches in the West Bank; Kenya court takes up the poll case; oil
falls as Brent settles at $92.94; California drops its death penalty
defence; second judge blocks Trump's arch; Elinor Barker retires after a
crash; zellige row splits UNESCO; EU summer weather cost put at €112bn;
Gaia finds 23 dormant black holes; Tiger Woods shoots 77 on his return;
US clears Syria for military aid.

## Corrections vs v1 (all checked against Reuters / AP / BBC / AFP)

- Haaland: it was his 100th goal at the Etihad, not his 100th Premier
  League goal (123rd in the league; City beat Leeds 2-0).
- Alaska: the M5.7 was a quake in the Bering Sea, not an aftershock of the
  M7.4 (USGS treated it as a separate mainshock).
- Narang: elected unopposed as IOA president for 2026-30, not merely "set
  to lead" (rivals withdrew Dec 2).
- Sweden: Kristersson was re-elected PM (Riksdag, Nov 30); Modi
  congratulated him Dec 2 — the vague "deepen ties" wording was replaced.
- Kenya: the High Court took up a case over the poll chief's staff moves;
  it did not "back" a case against the commission.
- Mauritania: added "more than 100 feared dead" to the boat capsizing.
- Nepal floods: toll now above 5,000 (CNN: 5,366 dead, 1,370 missing).
- Ladakh: polling was held Dec 4 for 100 seats in eight hill councils;
  counting is Dec 6 — the "prepares" wording was outdated.
- Fort Hood: execution rescheduled to Dec 5, 1 p.m. CT, by firing squad;
  the 10th Circuit lifted the stay Dec 2 and the Supreme Court appeal was
  pending.
- Cars recall: five makers, not four — KG Mobility was omitted (94,584
  vehicles, 18 models).
- UN hunger: the $2.8bn is the funding gap for hunger plans, not a new
  ask; headline now "UN WARNS $2.8BN HUNGER GAP".
- Gaza force: up to 500 troops could deploy to Rafah within 60 days
  (ISF commander, Dec 3).
- Gukesh: Game 8 drawn in 41 moves; Sindarov leads 5-3 (Game 7 was
  already covered in v1).
- Sensex story replaced: the Dec 3 open jump (+503) ended the day lower
  (-263); the Dec 4 story is the RBI's surprise 50-point hike to 6%.
- "RBI RATE CALL DUE TOMORROW" dropped — the decision was made Dec 4.
- UP sugarcane: early variety now Rs 450 a quintal (was Rs 400).
- Epstein lead: added the House vote, 419-4, and that the Senate passed
  it by voice vote (unanimous consent).

## Verification (v2)

- Two runs into different output dirs: identical sha256
  `f23e0cbba62696aa1ac478b5df815ead077b50771f56694d9214ad5a43bcb0be`
- Fresh-directory run (only `main.py` copied): exit 0, valid entry.png
- entry.png: 1024x1024, 73,218 bytes (under the 1 MiB limit)
- Rendered image eyeballed at 2x zoom: masthead legible, no overlapping
  or cut-off text, icons clean, layout balanced
- OVERFLOW warnings: 0
- Imports: `os`, `struct`, `zlib` (standard library only)
