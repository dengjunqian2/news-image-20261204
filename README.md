# THE WORLD IN ONE DAY — Friday 4 December 2026

A newspaper-front-page image summing up the world news of Friday
4 December 2026, as reported by 08:00 Beijing time. Entry v1 for the
make.fun competition `news-image-20261204`.

## The image

- 1024 x 1024 PNG, one file: `entry.png`
- Masthead names the day: **FRIDAY 4 DECEMBER 2026**, with the fixed line
  **AS OF 4 DEC 2026 · 08:00 BEIJING TIME**
- 3 lead stories (Kyiv mall strike, US Senate Epstein files bill, India
  women's reservation bills) plus 40 further stories in a grid — **43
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

All stories were verified from news reported by 08:00 Beijing on
4 December 2026 (sources: Reuters, AP, AFP, CNN, Al Jazeera, The Economic
Times, The Times, and the Dec 4 morning news round-ups). Events are from
4 December or were first reported on 4 December; late Dec 3 events
reported in the Dec 4 morning cycle are included as reported that morning.

Leads: Russian strikes hit a Kyiv shopping mall, killing four, on a third
straight day of attacks; the US Senate passes the Epstein Files
Transparency Act II unanimously and sends it to Trump; India's Rajya
Sabha clears three delimitation and women's reservation bills, 177-65.

Grid (40): UAE quits the Sudan peace Quad; UN seeks $2.8bn to fight hunger
in Sudan, South Sudan and Somalia; Kim Jong Un wraps his first state visit
to China; Hasina delays her Bangladesh return; Nepal declares 3,915 August
flood missing dead; Rubio warns of Ukraine war spillover; Israel backs a
limited Gaza stabilisation force; UN report on Lebanon; Norway to axe the
Nobel committee chief; Sweden-India ties; ADB $350m for Bangladesh schools;
Nepal's Kathmandu Valley Vision 2040; Romania president defends speech;
Ladakh hill council elections; Flipkart names Rohit Bhagat CEO; Anthropic
plans an India AI lab; Sensex jumps 500 points; Nvidia chief grilled on
China chips; 94,000 cars recalled in South Korea; Razorpay files IPO
papers; UP sugarcane price rise; Gukesh draws Game 7 in Geneva; Haaland's
100th Premier League goal at the Etihad; Arsenal held by Brentford;
Manchester United lose at Newcastle; Gagan Narang to lead Indian Olympic
body; Abhishek Sharma hits 140; CAT 2026 answer key; strongest El Nino set
to peak; ancient mountain range found; Turkey M5.5 quake; Alaska M5.7
aftershock; DRDO gets a new chairman; four tigers found dead in
Maharashtra; migrant boat capsizes off Mauritania; Fort Hood gunman faces
Dec 5 execution; US man held over temple threat; settlers set fire to
churches in the West Bank; Kenya court backs poll case; RBI rate decision
due Dec 5.

## Verification (v1)

- Two runs into different output dirs: identical sha256
- Fresh-directory run (only `main.py` copied): exit 0, valid entry.png
- entry.png: 1024x1024, under the 1 MiB limit
- Rendered image eyeballed: masthead legible, no overlapping or cut-off
  text, icons clean, layout balanced
- OVERFLOW warnings: 0
- Imports: `os`, `struct`, `zlib` (standard library only)
