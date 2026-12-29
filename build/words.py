#!/usr/bin/env python3
"""Builds the Songwriter's rhyming dictionary and thesaurus from the public-domain Moby lists (Grady Ward, Project Gutenberg).

Inputs: mpron.txt (Moby Pronunciator II, Gutenberg #3205) and mthesaur.txt (Moby Thesaurus II, Gutenberg #3202).
Outputs: site/words/words.json and site/words/thesaurus.json, loaded by the page the first time the Songwriter opens.

  python3 build/words.py path/to/mpron.txt path/to/mthesaur.txt

words.json:     {"w": [words, most common first], "k": [rhyme keys], "ki": [key index per word], "s": "syllable counts as characters (48 + n)",
                 "t": "which syllable carries the main stress, counted from 0, as characters (48 + i)"}
                A rhyme key is the sounds from the stressed vowel to the end, in ARPAbet ("night" and "tonight" -> "AY T").
thesaurus.json: {"h": [word index of each head], "s": [[word indexes of its most common similar words]]}
Commonness is how many thesaurus entries a word appears in, a fair proxy for how familiar it is.
"""
import json, re, sys, collections, os, math

V = {'@': 'AH', 'I': 'IH', 'i': 'IY', 'A': 'AA', 'E': 'EH', '&': 'AE', 'oU': 'OW', 'eI': 'EY', 'aI': 'AY', 'O': 'AO', 'u': 'UW', 'U': 'UH', '[@]': 'ER', 'AU': 'AW', '(@)': 'EH',
     'Oi': 'OY', 'Ou': 'OW', 'a': 'AA', 'e': 'EH', 'o': 'OW', 'Y': 'UW', 'R': 'ER'}
C = {'r': 'R', 't': 'T', 'n': 'N', 'l': 'L', 's': 'S', 'k': 'K', 'd': 'D', 'm': 'M', 'p': 'P', 'b': 'B', 'f': 'F', 'g': 'G', 'v': 'V', 'S': 'SH', 'N': 'NG', 'w': 'W', 'h': 'HH', 'z': 'Z',
     'dZ': 'JH', 'j': 'Y', 'tS': 'CH', 'T': 'TH', 'D': 'DH', 'Z': 'ZH', 'hw': 'W', 'c': 'K', 'y': 'Y', 'x': 'K', 'W': 'W', 'V': 'V'}
# slurs are left out of the suggestions (they can still be typed, and still get counted)
BLOCK = set('nigger nigga niggers chink chinks gook gooks spic spick spics wetback kike kikes faggot faggots fag fags dyke dykes tranny retard retards coon coons darkie darky jap japs paki pakis raghead towelhead gyp gypsy wop wops dago kraut'.split())

SONG = """i me my mine you your yours he him his she her hers we us our ours they them their it its the a an and but or so if
then than when where why how what who this that these those here there now never ever always again too very just only also not no yes
yeah oh ooh hey whoa la na baby babe darling honey sugar sweetheart tonight today tomorrow yesterday someday sometime forever goodbye hello
alright okay anymore anyway everything nothing something anything everyone someone anyone nobody somebody everybody everywhere somewhere
nowhere inside outside upon into onto without within around above below beneath between behind beside across along through till until
cause because though although while whenever wherever whatever whoever myself yourself ourselves themselves heartbeat heartache sunshine
moonlight starlight daylight midnight highway skyline sunset sunrise rainbow lullaby melody goodnight tonight's lonely ready crazy pretty
little maybe really only away alone along tomorrow's dancing singing crying flying dying trying lying falling calling running feeling
walking talking waiting thinking dreaming loving missing burning breaking shining fading holding staying leaving coming going knowing
heaven angel ocean river city summer winter window shadow pillow mirror whisper thunder lover mother father brother sister daughter
friend friends boy girl man woman kid kids child children people world home heart soul mind eyes hands lips skin face name voice song
sky sea sun moon star stars rain snow fire wind light night day time life love"""

def tokens(p):
    out, i = [], 0
    while i < len(p):
        ch = p[i]
        if ch == '/':
            j = p.find('/', i + 1); j = len(p) if j < 0 else j; out.append(p[i + 1:j]); i = j + 1
        else:
            out.append(ch); i += 1
    return out

def parse(p):
    """ARPAbet phones with stress marks ('1' before the primary-stressed syllable), or None if a symbol isn't understood."""
    ph = []
    for t in tokens(p):
        if t in ("'",): ph.append("'")
        elif t in (',', '', ' ', '-', '_'): ph.append('_' if t in ('_', '-') else None)
        elif t in V: ph.append(V[t])
        elif t in C: ph.append(C[t])
        elif t == 'ju': ph += ['Y', 'UW']
        else: return None
    return [x for x in ph if x]

def rhyme(ph):
    vow = [i for i, x in enumerate(ph) if x[0] in 'AEIOU']
    if not vow: return None, 0, 0
    marks = [i for i, x in enumerate(ph) if x == "'"]
    start = None
    if marks:
        after = [i for i in vow if i > marks[-1]]
        start = after[0] if after else vow[-1]
    else:
        last_word = max([i for i, x in enumerate(ph) if x == '_'] + [-1])
        vv = [i for i in vow if i > last_word] or vow
        start = vv[0]
    key = ' '.join(x for x in ph[start:] if x not in ("'", '_'))
    return key, len(vow), (vow.index(start) if marks else 0)

def derive(w, pron):
    """A missing inflection from its base word: eyes, singing, loved."""
    last = lambda k: k.split(' ')[-1]
    def via(b, f):
        return f(*pron[b][:2]) + (pron[b][2],) if b in pron else None
    s_ = lambda k, n: (k + ' IH Z', n + 1) if last(k) in ('S', 'Z', 'SH', 'ZH', 'CH', 'JH') else (k + ' S', n) if last(k) in ('P', 'T', 'K', 'F', 'TH') else (k + ' Z', n)
    ed = lambda k, n: (k + ' IH D', n + 1) if last(k) in ('T', 'D') else (k + ' T', n) if last(k) in ('P', 'K', 'F', 'TH', 'S', 'SH', 'CH') else (k + ' D', n)
    ing = lambda k, n: (k + ' IH NG', n + 1)
    if w.endswith('ies'): r = via(w[:-3] + 'y', s_)
    elif w.endswith('es') and via(w[:-2], s_): r = via(w[:-2], s_)
    elif w.endswith('s'): r = via(w[:-1], s_)
    elif w.endswith('ing'): b = w[:-3]; r = via(b, ing) or via(b + 'e', ing) or (len(b) > 2 and b[-1] == b[-2] and via(b[:-1], ing)) or None
    elif w.endswith('ied'): r = via(w[:-3] + 'y', ed)
    elif w.endswith('ed'): b = w[:-2]; r = via(b, ed) or via(w[:-1], ed) or (len(b) > 2 and b[-1] == b[-2] and via(b[:-1], ed)) or None
    else: r = None
    return r

def main(mpron, thes, outdir):
    pron = {}
    for line in open(mpron, encoding='latin-1').read().splitlines():
        if ' ' not in line: continue
        w, p = line.split(' ', 1); lw = w.lower()
        if not re.fullmatch(r"[a-z][a-z']*", lw) or (w != lw and lw in pron): continue
        ph = parse(p.strip())
        if not ph: continue
        k, n, t = rhyme(ph)
        if k and (w == lw or lw not in pron): pron[lw] = (k, n, t)
    freq = collections.Counter(); heads = {}
    for line in open(thes, encoding='latin-1').read().splitlines():
        parts = [x.strip() for x in line.split(',') if x.strip()]
        if not parts: continue
        heads.setdefault(parts[0].lower(), parts[1:])
        for x in parts:
            if re.fullmatch(r"[a-z][a-z']*", x): freq[x] += 1
    # inflections the thesaurus actually uses (loved, singing, eyes), worked out from their base words
    for w in list(freq):
        if w not in pron and re.search(r'(s|ed|ing)$', w):
            d = derive(w, pron)
            if d: pron[w] = d
    vocab = [w for w, _ in freq.most_common() if w in pron and len(w) <= 14 and freq[w] >= 2 and w not in BLOCK][:40000]
    have = set(vocab)
    # everyday words a thesaurus seldom lists, which songs use all the time
    for w in dict.fromkeys(SONG.split()):
        if w not in pron:
            d = derive(w, pron)
            if d: pron[w] = d
        if w in pron and w not in have: vocab.append(w); have.add(w)
    idx = {w: i for i, w in enumerate(vocab)}
    keys = sorted({pron[w][0] for w in vocab}); ki = {k: i for i, k in enumerate(keys)}
    words = {'w': vocab, 'k': keys, 'ki': [ki[pron[w][0]] for w in vocab], 's': ''.join(chr(48 + min(pron[w][1], 70)) for w in vocab), 't': ''.join(chr(48 + min(pron[w][2], 70)) for w in vocab)}
    # similar words ranked by how much their own entries overlap with the word's (cosine over the two lists), so a word with many
    # meanings ("flat") doesn't crowd out a close one ("unhappy"), with a little lean towards familiar words
    sets = {h: set(x.lower() for x in v) for h, v in heads.items()}
    th_h, th_s = [], []
    for w in vocab[:9000]:
        S = sets.get(w)
        if not S: continue
        cand = [x for x in dict.fromkeys(x.lower() for x in heads[w]) if x in idx and x != w]
        if len(cand) < 2: continue
        def score(x):
            T = sets.get(x)
            if not T: return 0
            return len(S & T) / math.sqrt(len(S) * len(T)) * (1 + 0.12 * math.log(1 + freq[x]))
        cand.sort(key=score, reverse=True)
        th_h.append(idx[w]); th_s.append([idx[x] for x in cand[:24]])
    os.makedirs(outdir, exist_ok=True)
    json.dump(words, open(os.path.join(outdir, 'words.json'), 'w'), separators=(',', ':'))
    json.dump({'h': th_h, 's': th_s}, open(os.path.join(outdir, 'thesaurus.json'), 'w'), separators=(',', ':'))
    print(f'{len(vocab)} words, {len(keys)} rhyme sounds, {len(th_h)} thesaurus entries')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(__file__), '..', 'site', 'words'))
