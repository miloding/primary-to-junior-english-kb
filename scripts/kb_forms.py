import re
IRR={'be':['am','is','are','was','were','been',"'s"],'go':['went','gone','goes'],'see':['saw','seen'],'say':['said'],'come':['came'],'take':['took','taken'],'get':['got'],'make':['made'],'eat':['ate','eaten'],'run':['ran'],'sit':['sat'],'give':['gave'],'tell':['told'],'find':['found'],'buy':['bought'],'bring':['brought'],'think':['thought'],'can':['could'],'will':['would'],'leave':['left'],'feel':['felt'],'know':['knew'],'become':['became'],'begin':['began'],'break':['broke','broken'],'write':['wrote','written'],'lose':['lost'],'meet':['met'],'steal':['stole'],'dig':['dug'],'sing':['sang'],'swim':['swam'],'drink':['drank'],'fly':['flew','flies'],'grow':['grew','grown'],'teach':['taught'],'catch':['caught'],'keep':['kept'],'sleep':['slept'],'spend':['spent'],'win':['won'],'have':['has','had'],'do':['does','did','done'],'wake':['woke'],'hit':['hit'],'put':['put'],'read':['read'],'hear':['heard'],'wear':['wore'],'stand':['stood'],'understand':['understood'],'draw':['drew'],'throw':['threw'],'fall':['fell'],'hide':['hid'],'ride':['rode'],'send':['sent'],'learn':['learnt'],'sell':['sold'],'speak':['spoke'],'forget':['forgot'],'i':['me','my','mine'],'he':['him','his'],'she':['her','hers'],'we':['us','our'],'they':['them','their'],'child':['children'],'man':['men'],'woman':['women'],'foot':['feet'],'tooth':['teeth'],'mouse':['mice'],'good':['better','best'],'bad':['worse','worst'],'many':['more','most'],'much':['more','most'],'little':['less'],'sheep':['sheep'],'fish':['fish'],'leaf':['leaves'],'knife':['knives'],'wolf':['wolves'],'this':['these'],'that':['those']}
def inflect(w):
    f=[w,w+'s',w+'es',w+'ing',w+'ed',w+'d',w+'er',w+'est',w+'ly']
    if w.endswith('y'): f+= [w[:-1]+'ies',w[:-1]+'ied',w[:-1]+'ier',w[:-1]+'iest',w[:-1]+'ily']
    if w.endswith('e'): f+= [w[:-1]+'ing']
    if re.search(r'[^aeiou][aeiou][bdgmnprt]$',w): f+= [w+w[-1]+'ing',w+w[-1]+'ed',w+w[-1]+'er',w+w[-1]+'est']
    f+=IRR.get(w,[])
    return f
def forms(en):
    e=en.lower().replace('’',"'").strip()
    e=re.sub(r'\s*\(.*?\)\s*',lambda m:' ' if not re.match(r'\s*\((\w+)\)',m.group(0)) else m.group(0),e)
    if e.startswith('be ('): return ['be','am','is','are',"'s"]
    if e.startswith('a (an)'): return ['a','an']
    if e.startswith("let's"): return ["let us"]
    m=re.match(r"^([\w'-]+) \(([\w'-]+)\)$",e)
    if m: return inflect(m.group(1))+inflect(m.group(2))
    e=re.sub(r"\b(sb|sth)\b",'',e).replace('/',' ').replace('…','').replace('...','')
    e=re.sub(r'[!?.,]','',e); e=re.sub(r'\s+',' ',e).strip()
    if ' ' not in e: return inflect(e)
    ws=e.split(); return [' '.join([x]+ws[1:]) for x in inflect(ws[0])]
def headword_tokens(en):
    toks=set()
    for f in forms(en): toks.update(f.split())
    return toks
