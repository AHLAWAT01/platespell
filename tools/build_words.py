import wordfreq, re, json
M = set('ILZSGBO')
SERIES_OK = re.compile('^[A-HJ-NP-Z]{1,2}$')
BLOCK = set('''ASS ASSES PISS PIS BOOB BOOBS SOB SOBS ISIS ISIL FAG FAGS JIZZ SPAZ NADS LSD KKK
HOS HOES NAZIS NAZI WTF FML STFU BJ BJS SEXS DIS DISS ISSI GAYS LESBO LEZ LEZZ HELLS JEW JEWS ARAB ARABS KILL KILLS DRUG DRUGS GUNS RAPES RAPIS PISSS NUDES ISLAMIS SLUTS ABUS HELL DUMB TITS BUTTS COCKS FUCKS SHITS JIHADIS NIGG TERRORIS DEAD DEATHS SUICID BOMBS BOMB'''.split())
top = [w.upper() for w in wordfreq.top_n_list('en', 30000) if re.fullmatch('[a-z]+', w)]
def has_vowel(w): return re.search('[AEIOUY]', w)
def num_ok(part):
    return 1 <= len(part) <= 4 and set(part) <= M and (part[0] != 'O' or len(part) == 4)
# series combos: series (1-3 letters, no I/O) + number letters
combos = []
for w in top:
    if w in BLOCK or not (3 <= len(w) <= 6) or not has_vowel(w): continue
    splits = []
    for k in range(1, min(2, len(w) - 1) + 1):
        s, n = w[:k], w[k:]
        if SERIES_OK.match(s) and num_ok(n): splits.append(k)
    if splits: combos.append([w, splits])
# prefix words: 2 state letters + 1-2 mapped digits
prefix = [w for w in top if re.fullmatch('[A-Z]{2}[ILZSGBO]{1,2}', w) and w not in BLOCK and has_vowel(w)]
print(len(combos), len(prefix))
print([c[0] for c in combos[:200]])
print(prefix[:120])
json.dump({'combos': combos, 'prefix': prefix}, open(__file__.replace('build_words.py','auto.json'), 'w'), separators=(',',':'))
