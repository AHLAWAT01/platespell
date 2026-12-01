# PlateSpell

Find the choice number that makes your Indian number plate spell a word.

Pick your state and district, and PlateSpell shows:

1. What your fixed state + district code already spells (e.g. **BR 01** reads "BRO").
2. 4-digit numbers that spell words in English, Hindi and your state's main language (e.g. **8055** = BOSS, **8010** = BOLO).
3. Words that run from your current series letters into the number, once you enter the series.

Only these digits count as letters: 1 = I/L, 2 = Z, 5 = S, 6 = G, 8 = B, 0 = O.

Suggestions are ideas only, not live availability. Check and book numbers on the official
[Parivahan fancy number portal](https://fancy.parivahan.gov.in/).

## Editing

- `tools/template.html` is the page source. `tools/auto.json` is the generated word list.
- `python tools/build_words.py` regenerates `auto.json` (needs `pip install wordfreq`).
- `python tools/make_page.py` rebuilds `index.html`, which GitHub Pages serves.
