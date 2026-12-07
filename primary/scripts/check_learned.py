"""用法:
  python3 primary/scripts/check_learned.py 4A-U3 "Sentence or passage to check..."
  python3 primary/scripts/check_learned.py 4A-U3 --write "..."   # 产出题（拼写/默写/填空）模式
  python3 primary/scripts/check_learned.py 4A-U3 --all "..."     # 把已学可拼写的词也打印出来

按 all_vocab.csv（含 2026-11-28 出题身份）判断文本中每个词到 <册-单元> 为止的身份：
  已学可拼写  —— 教材黑体词，可出拼写/默写
  见过不考拼写 —— 非黑体、课文见过未进词表、指令/专名/剧本、或裁定的数词月份；可进阅读，不考拼写
  超纲        —— 尚未见到，或课标有但 8 册课文未出现（beside / catch / doll）

2026-11-28：词表审计更正（3B 23 词 U5→U6；5B second 只在 U2）；
并写入维护者裁定的出题身份（status / status_cn）。
"""
import csv,re,sys,os
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,D)
DATA=os.path.join(D,'..','data','vocab')
from kb_forms import forms
BOOKS=['3A','3B','4A','4B','5A','5B','6A','6B']

def okey(spec):
    bk,u=spec.split('-'); u=u.upper()
    return BOOKS.index(bk)*10+(0 if u in('W','WELCOME') else 9 if u in('P','PLAYS') else int(u.lstrip('U')))

# 一词可能有多条记录（如 may 情态动词 vs May 月份）；查询时按目标单元选最优身份
idx={}  # token -> list of records
for r in csv.DictReader(open(os.path.join(DATA,'all_vocab.csv'),encoding='utf-8-sig')):
    rec=dict(r)
    try: rec['_ok']=int(r['order_key'])
    except: rec['_ok']=999
    rec['_status']=r.get('status') or (
        'can_spell' if r['type']=='词表词' and '黑体' in (r.get('首次词表级别') or '') and '非黑体' not in (r.get('首次词表级别') or '')
        else 'seen_not_spelling' if r['type']!='课标有但课文未出现' else 'unseen')
    for f in forms(r['word']):
        for t in [f] if ' ' not in f else []:
            idx.setdefault(t,[]).append(rec)
    # 2026-12-02：缩写词条（如 let's = let us）与短语词条（如 take care of sb / sth、
    # look at、living room、Chinese knot）里的单词也入索引，身份沿用该短语词条；
    # 否则 Let's 的 let、Look at 的 at 等课本已教的词会被误判"词库中没有"。
    # 单词另有自己的词条时，pick() 仍按目标单元择优（如 at 后来作为黑体词学到）。
    w=r['word'].lower().replace('’',"'")
    part=w.split('=')[1] if '=' in w else w
    toks=re.findall(r"[a-z]+", part)
    if '=' in w or len(toks)>1:
        for t in toks:
            if t in ('sb','sth'): continue
            if rec not in idx.get(t,[]):
                idx.setdefault(t,[]).append(rec)

RANK={'can_spell':0,'seen_not_spelling':1,'unseen':2}

def lookup_all(tok):
    hits=list(idx.get(tok,[]))
    if hits: return hits
    for suf,rep in (('ies','y'),('ied','y'),('es',''),('s',''),('ed',''),('ed','e'),('d',''),('ing',''),('ing','e'),('er',''),('est',''),('ly',''),('ier','y'),('iest','y')):
        if tok.endswith(suf) and tok[:-len(suf)]+rep in idx:
            return list(idx[tok[:-len(suf)]+rep])
    return []

def pick(recs, lim):
    """在目标单元下选一条：能拼写优先于见过；超纲（未出现或尚未见到）垫后。"""
    available=[]
    unseen_only=[]
    for r in recs:
        if r['_status']=='unseen':
            unseen_only.append(r); continue
        if r['_ok']<=lim:
            available.append(r)
    if available:
        available.sort(key=lambda r:(RANK.get(r['_status'],9), r['_ok']))
        return available[0], False  # False = not future
    # 尚未见到：指出最早的一条
    future=[r for r in recs if r['_status']!='unseen']
    if future:
        future.sort(key=lambda r:r['_ok'])
        return future[0], True
    if unseen_only:
        return unseen_only[0], False
    return None, False

def label(r):
    st=r.get('status_cn') or {'can_spell':'已学可拼写','seen_not_spelling':'见过不考拼写','unseen':'超纲'}.get(r['_status'], r['_status'])
    src=r.get('status_from') or r.get('type') or ''
    lv=r.get('首次词表级别') or ''
    return st, src, lv

if __name__=='__main__':
    args=sys.argv[1:]
    write='--write' in args; show_all='--all' in args
    args=[a for a in args if a not in ('--write','--all')]
    if len(args)<2:
        print(__doc__.strip()); sys.exit(2)
    lim=okey(args[0]); text=' '.join(args[1:])
    text=text.replace('’',"'").lower()
    # 2026-12-02：can't / won't 先还原，否则 n't 规则会切出 "ca" / "wo" 误判超纲
    text=re.sub(r"\bcan't\b","can not",text); text=re.sub(r"\bwon't\b","will not",text)
    text=re.sub(r"n't\b"," not",text); text=re.sub(r"'(m|re|s|ll|ve|d)\b"," ",text)
    seen=set()
    n={'can_spell':0,'seen_not_spelling':0,'unseen':0,'unknown':0}
    lines=[]
    for tok in re.findall(r"[a-z][a-z-]*",text):
        if tok in seen: continue
        seen.add(tok)
        recs=lookup_all(tok)
        if not recs:
            n['unknown']+=1
            lines.append(f'✗ {tok}: 超纲（词库中没有）')
            continue
        r,future=pick(recs,lim)
        st_code=r['_status']
        st,src,lv=label(r)
        where=f"{r['first_book']} {r['first_unit']}"
        typ=r['type']
        if st_code=='unseen' and not future:
            n['unseen']+=1
            lines.append(f'✗ {tok}: 超纲（课标二级有，但 8 册课文与剧本均未出现）')
        elif future:
            n['unseen']+=1
            when='才学' if st_code=='can_spell' else '才见过'
            extra=f'，届时为{st}' if st_code!='unseen' else ''
            lines.append(f'✗ {tok}: 超纲（{where} {when}；{typ}{extra}）')
        elif st_code=='can_spell':
            n['can_spell']+=1
            if show_all:
                lines.append(f'✓ {tok}: 已学可拼写（{where}，黑体）')
        else:
            n['seen_not_spelling']+=1
            reason=src or typ
            lines.append(f'◇ {tok}: 见过不考拼写（{where}；{typ}；{reason}）' if reason else f'◇ {tok}: 见过不考拼写（{where}；{typ}）')
    # 默认：只打印问题（超纲 + 见过不考拼写）。--write 同样列出见过，提醒不要出拼写。
    # 已学可拼写默认不打印，除非 --all。
    for L in lines:
        print(L)
    if args[0].upper().startswith('6B'):
        print('注意：6B 数据来自早期版，待正式本核对。')
    print(f"— 到 {args[0]} 为止：已学可拼写 {n['can_spell']}，见过不考拼写 {n['seen_not_spelling']}，超纲 {n['unseen']+n['unknown']}")
    if write and n['seen_not_spelling']:
        print('（--write：上面标 ◇ 的词可进阅读，不要出拼写/默写/填空要求会写）')
