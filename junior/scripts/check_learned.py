"""初中（人教版 2024 七上—九下）"到某单元为止学过没有"检查器。
用法:
  python3 junior/scripts/check_learned.py 7A-U1 "Sentence or passage to check..."
  python3 junior/scripts/check_learned.py 8A-U1 --write "..."      # 产出题模式（提醒 ◇ 词不要考拼写）
  python3 junior/scripts/check_learned.py 9A-U1 --all "..."        # 连已学可拼写也打印
  python3 junior/scripts/check_learned.py 7A-S1 --no-primary "..." # 不叠加外研社三起 3A–6B 底座（只看人教版初中自身+书后小学词汇表）
  单元写法：7A-S1..S3、7A-U1..U7、7B-U1..U8、8A/8B/9A-U1..U8、9B-U1..U5；也接受小学 3A-U1 … 6B-U5（只查小学底座）。

底座 = primary/data/vocab/all_vocab.csv（order_key 0–79，沿用其 status）；
叠加 = junior/data/vocab/all_vocab.csv（order_key = 100 + 单元序号；词表黑体→可拼写，非黑体/专名/缩写/指令语→见过，
       书后 Vocabulary from Primary School 与 Reference Word List：课标二级→可拼写，其余→见过；九下按课标推断，属 draft_scan）。
沿用小学版全部补丁：屈折变化（kb_forms + 初中不规则动词表扩充 IRR）、can't/won't/n't/'s 还原、
短语/缩写词条拆词入索引（跳过 sb/sth）、后缀剥离回查、同词多条按目标单元择优（能拼写>见过>未到）。
超纲词额外给出 2022 课标级别（二级505 / 初中新增1095 / 课标外），便于判断"按课标该不该会"。
"""
import csv, re, sys, os
D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(D, '..', '..'))
PKB_SCRIPTS = os.path.join(ROOT, 'primary', 'scripts')
PKB_DATA = os.path.join(ROOT, 'primary', 'data', 'vocab')
JDATA = os.path.abspath(os.path.join(D, '..', 'data'))
sys.path.insert(0, PKB_SCRIPTS)
import kb_forms
from kb_forms import forms
PBOOKS = ['3A', '3B', '4A', '4B', '5A', '5B', '6A', '6B']
SEQ = [r['unit_id'] for r in sorted(csv.DictReader(open(os.path.join(JDATA, 'units', 'all_units.csv'), encoding='utf-8-sig')), key=lambda r: int(r['order_key']))]

# —— 用初中书后不规则动词表扩充 IRR（只增不改）——
IVP = os.path.join(JDATA, 'appendices', 'irregular_verbs.csv')
if os.path.exists(IVP):
    for r in csv.DictReader(open(IVP, encoding='utf-8-sig')):
        add = [y for f in (r['past'], r['past_participle']) for y in re.split(r'[ /,]+', re.sub(r'/[^/]*/', '', f)) if y]
        cur = kb_forms.IRR.setdefault(r['base'], [])
        for y in add:
            if y not in cur: cur.append(y)

def okey(spec):
    bk, u = spec.upper().split('-')
    if bk in PBOOKS:
        return PBOOKS.index(bk) * 10 + (0 if u in ('W', 'WELCOME') else 9 if u in ('P', 'PLAYS') else int(u.lstrip('U')))
    uid = f'{bk}-{u}'
    if uid not in SEQ: raise SystemExit(f'未知单元 {spec}；可用：{SEQ[0]} … {SEQ[-1]}')
    return 100 + SEQ.index(uid)

CUR = {}   # 课标级别以 all_vocab.csv 的 curriculum_2022 列为准

idx = {}
def alts(word):
    """词目 + 括注变体：centre (= center) / film (AmE movie) / tooth (pl. teeth) → 各自入索引。"""
    w = word.replace('’', "'")
    out = [w]
    for m in re.finditer(r'\((?:=|AmE|BrE|pl\.)\s*([^)]+)\)', w):
        out += [x.strip() for x in m.group(1).split('/') if x.strip()]
    return out

def add(rec, word):
    for a in alts(word):
        for f in forms(a):
            if ' ' not in f: idx.setdefault(f, []).append(rec)
        w = a.lower()
        part = w.split('=')[1] if '=' in w else w
        toks = re.findall(r"[a-z]+", part)
        if '=' in w or len(toks) > 1:
            for t in toks:
                if t in ('sb', 'sth'): continue
                if rec not in idx.get(t, []): idx.setdefault(t, []).append(rec)

def load(no_primary):
    if not no_primary:
        for r in csv.DictReader(open(os.path.join(PKB_DATA, 'all_vocab.csv'), encoding='utf-8-sig')):
            rec = dict(r); rec['_src'] = 'P'
            try: rec['_ok'] = int(r['order_key'])
            except: rec['_ok'] = 999
            rec['_status'] = r.get('status') or 'seen_not_spelling'
            rec['_where'] = f"{r['first_book']} {r['first_unit']}"
            add(rec, r['word'])
    for r in csv.DictReader(open(os.path.join(JDATA, 'vocab', 'all_vocab.csv'), encoding='utf-8-sig')):
        rec = dict(r); rec['_src'] = 'J'
        rec['_ok'] = int(r['order_key']); rec['_status'] = r['status']; rec['_where'] = r['first_unit']
        # 同一词在初中多处出现：all_vocab 已合并为一行，若首见非黑体、后来黑体，则另造一条"黑体时刻"记录
        add(rec, r['word'])
        if r['status'] == 'can_spell' and r.get('status_from_unit') and r['status_from_unit'] != r['first_unit']:
            seen = dict(rec); seen['_status'] = 'seen_not_spelling'; seen['status_cn'] = '见过不考拼写'
            rec['_ok'] = okey(r['status_from_unit']); rec['_where'] = r['status_from_unit']
            add(seen, r['word'])

RANK = {'can_spell': 0, 'seen_not_spelling': 1, 'unseen': 2}
SUF = (('ies', 'y'), ('ied', 'y'), ('es', ''), ('s', ''), ('ed', ''), ('ed', 'e'), ('d', ''), ('ing', ''), ('ing', 'e'),
       ('er', ''), ('est', ''), ('ly', ''), ('ier', 'y'), ('iest', 'y'), ('ily', 'y'))
def lookup_all(tok):
    hits = list(idx.get(tok, []))
    if hits: return hits
    for suf, rep in SUF:
        if tok.endswith(suf) and tok[:-len(suf)] + rep in idx:
            return list(idx[tok[:-len(suf)] + rep])
    # 双写辅音：stopped / swimming / bigger
    m = re.match(r'^(.*([bdgmnprt]))\2(ing|ed|er|est)$', tok)
    if m and m.group(1) in idx: return list(idx[m.group(1)])
    return []

def pick(recs, lim):
    available = [r for r in recs if r['_status'] != 'unseen' and r['_ok'] <= lim]
    if available:
        available.sort(key=lambda r: (RANK.get(r['_status'], 9), r['_ok']))
        return available[0], False
    future = sorted([r for r in recs if r['_status'] != 'unseen'], key=lambda r: r['_ok'])
    if future: return future[0], True
    unseen = [r for r in recs if r['_status'] == 'unseen']
    return (unseen[0], False) if unseen else (None, False)

def cur_of(tok):
    if tok in CUR: return CUR[tok]
    for suf, rep in SUF:
        if tok.endswith(suf) and tok[:-len(suf)] + rep in CUR: return CUR[tok[:-len(suf)] + rep]
    return '课标外'

def lookup_key(rec):
    return rec['word'].lower().split(' (')[0].strip()

def check(spec, text, no_primary=False, show_all=False):
    lim = okey(spec)
    text = text.replace('’', "'").lower()
    text = re.sub(r"\bcan't\b", "can not", text); text = re.sub(r"\bwon't\b", "will not", text)
    text = re.sub(r"\bshan't\b", "shall not", text)
    text = re.sub(r"n't\b", " not", text); text = re.sub(r"'(m|re|s|ll|ve|d)\b", " ", text)
    seen = set(); n = dict(can_spell=0, seen_not_spelling=0, out=0); lines = []
    for tok in re.findall(r"[a-z][a-z-]*", text):
        tok = tok.strip('-')
        if not tok or tok in seen: continue
        seen.add(tok)
        parts = [tok] if lookup_all(tok) or '-' not in tok else tok.split('-')   # 连字符词：整体查不到就拆开
        for t in parts:
            recs = lookup_all(t)
            if not recs:
                n['out'] += 1; lines.append(f'✗ {t}: 超纲（词库中没有；{cur_of(t)}）'); continue
            r, future = pick(recs, lim)
            jc = next((x.get('curriculum_2022') for x in recs if x['_src'] == 'J' and x.get('curriculum_2022') and lookup_key(x) == t), '')
            cl = ('课标' + jc) if jc in ('二级505', '初中新增1095') else jc if jc else cur_of(t)
            st = r['_status']; where = r['_where']; typ = r.get('type', '')
            if st == 'unseen' and not future:
                n['out'] += 1; lines.append(f'✗ {t}: 超纲（小学课标二级有但 3A–6B 未出现，初中也未列入；{cl}）')
            elif future:
                n['out'] += 1
                when = '才学(黑体)' if st == 'can_spell' else '才见过'
                lines.append(f'✗ {t}: 超纲（{where} {when}；{typ}；{cl}）')
            elif st == 'can_spell':
                n['can_spell'] += 1
                if show_all: lines.append(f'✓ {t}: 已学可拼写（{where}；{r.get("status_from") or typ}）')
            else:
                n['seen_not_spelling'] += 1
                lines.append(f'◇ {t}: 见过不考拼写（{where}；{typ}；{r.get("status_from") or ""}）')
    return n, lines

if __name__ == '__main__':
    args = sys.argv[1:]
    write = '--write' in args; show_all = '--all' in args; nop = '--no-primary' in args
    args = [a for a in args if a not in ('--write', '--all', '--no-primary')]
    if len(args) < 2: print(__doc__.strip()); sys.exit(2)
    load(nop)
    n, lines = check(args[0], ' '.join(args[1:]), nop, show_all)
    if args[0].upper().startswith('6B'): print('注意：6B 数据来自早期版，待正式本核对。')
    if args[0].upper().startswith('9B'): print('注意：9B 数据来自非官方扫描件（OCR + 人工整理），待核对。')
    for L in lines: print(L)
    print(f"— 到 {args[0]} 为止{'（不含小学底座）' if nop else '（含外研社 3A–6B 底座）'}：已学可拼写 {n['can_spell']}，见过不考拼写 {n['seen_not_spelling']}，超纲 {n['out']}")
    if write and n['seen_not_spelling']:
        print('（--write：上面标 ◇ 的词可进阅读，不要出拼写/默写/填空要求会写）')
