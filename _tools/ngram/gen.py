import json, random, math, itertools, os
HERE=os.path.dirname(os.path.abspath(__file__))
random.seed(7)
MONTHS = ["Dec '25","Jan '26","Feb '26","Mar '26","Apr '26","May '26","Jun '26","Jul '26","Aug '26","Sep '26","Oct '26","Nov '26"]
# season shapes over Dec..Nov
def shape(kind):
    m = range(12)
    if kind=='winter': return [1.6,1.7,1.4,0.9,0.5,0.35,0.3,0.3,0.45,0.8,1.3,1.8][:]
    if kind=='summer': return [0.35,0.35,0.5,0.9,1.3,1.6,1.7,1.6,1.2,0.8,0.5,0.4]
    if kind=='spring': return [0.6,0.6,0.9,1.5,1.8,1.4,1.1,0.9,0.8,0.8,0.7,0.8]
    if kind=='holiday': return [2.1,0.8,0.7,0.8,0.9,0.9,0.9,0.9,0.9,1.0,1.2,1.9]
    return [0.9,0.85,0.9,1.05,1.15,1.15,1.1,1.05,1.0,1.0,0.95,1.0]
SITES = {
 'site_a': ('Site A', [  # street gear
   ('heated gloves','winter',9,3.4),('heated jacket liner','winter',6,3.8),('mesh jacket','summer',7,4.1),
   ('full face helmet','flat',12,4.6),('modular helmet','flat',7,4.2),('rain suit','spring',4,2.9),
   ('bluetooth intercom','holiday',8,5.2),('riding boots','flat',6,3.6),('leather jacket','winter',6,3.1),
   ('textile pants','flat',3,3.3),('tank bag','summer',3,4.4),('gift card','holiday',2,7.5),('brake pads','spring',4,5.6),
   ('chain lube','spring',2,6.1),('back protector','flat',2,3.9)]),
 'site_b': ('Site B', [  # off-road
   ('dirt bike boots','spring',9,3.9),('mx goggles','summer',5,4.7),('dirt bike helmet','flat',10,4.3),
   ('chest protector','spring',4,3.6),('knee braces','flat',4,2.8),('dirt bike tires','spring',7,4.9),
   ('air filter','spring',3,6.2),('jersey and pants','summer',6,4.0),('hydration pack','summer',3,3.5),
   ('graphics kit','holiday',4,3.2),('kids dirt bike gear','holiday',5,3.7),('heated grips','winter',2,4.1),('sprocket kit','flat',3,5.4)]),
 'site_c': ('Site C', [  # cruiser / v-twin
   ('saddlebags','summer',8,4.0),('exhaust pipes','spring',9,3.3),('handlebar risers','flat',3,4.6),
   ('heated seat','winter',3,3.0),('leather vest','summer',5,4.4),('half helmet','summer',8,4.8),
   ('windshield','spring',5,3.9),('floorboards','flat',3,5.1),('oil filter','spring',3,6.8),
   ('backrest sissy bar','flat',4,3.7),('led headlight','holiday',5,4.2),('heated gloves','winter',4,3.3),('fork seals','flat',2,4.9)]),
}
MODS = ['', '', 'motorcycle', 'best', 'mens', 'womens', 'waterproof', 'cheap', 'sale', 'near me', 'free shipping', 'black', 'kids']
def terms_for(products):
    out=[]
    for prod,season,w,roas in products:
        mods = random.sample(MODS, 8)
        for mod in mods:
            for tail in ['', '', 'review', 'size chart', 'used'][:random.randint(1,4)]:
                words=[x for x in (mod, prod, tail) if x]
                t=' '.join(words)
                out.append((t,season,w,roas, mod, tail))
    # dedupe
    seen=set(); res=[]
    for x in out:
        if x[0] in seen: continue
        seen.add(x[0]); res.append(x)
    return res
def series(season,w,roas,mod,tail):
    base = w*random.uniform(260,520)
    if mod in ('','motorcycle'): base*=1.8
    if tail: base*=0.25
    rmul = {'cheap':0.6,'used':0.3,'review':0.5,'size chart':0.9,'near me':0.7,'free shipping':1.3,'sale':1.2}
    r = roas*rmul.get(mod,1)*rmul.get(tail,1)*random.uniform(0.75,1.25)
    trend = random.uniform(-0.03,0.04)
    sh = shape(season)
    cost=[];conv=[];impr=[];clk=[]
    for i in range(12):
        c = base*sh[i]*(1+trend*i)*random.uniform(0.85,1.15)
        cpc = random.uniform(0.7,1.6)
        k = c/cpc
        ctr = random.uniform(0.025,0.08) * (0.6 if tail=='used' else 1)
        cost.append(c); clk.append(k); impr.append(k/ctr); conv.append(c*r*random.uniform(0.7,1.3))
    return cost,impr,conv,clk
def build(products, TOP=90):
    terms = terms_for(products)
    sizes={'1gram':{},'2gram':{},'3gram':{}}
    for t,season,w,roas,mod,tail in terms:
        s = series(season,w,roas,mod,tail)
        toks=t.split()
        for n in (1,2,3):
            grams={' '.join(toks[i:i+n]) for i in range(len(toks)-n+1)}
            for g in grams:
                d=sizes[f'{n}gram'].setdefault(g,[[0]*12 for _ in range(4)])
                for k in range(4):
                    for i in range(12): d[k][i]+=s[k][i]
    out={'months':MONTHS,'sizes':['1gram','2gram','3gram'],
         'size_labels':{'1gram':'1-word','2gram':'2-word','3gram':'3-word'},
         'meta':{'unique_terms':len(terms)*random.randint(310,380),
                 'unique_by_size':{},'date_range':"Dec 2025 – Nov 2026",'top_n':TOP}}
    for sz,d in sizes.items():
        out['meta']['unique_by_size'][sz]=len(d)*random.randint(140,210)
        tot=lambda g,k: sum(d[g][k])
        top={'cost':sorted(d,key=lambda g:-tot(g,0))[:TOP],
             'impressions':sorted(d,key=lambda g:-tot(g,1))[:TOP],
             'conv_value':sorted(d,key=lambda g:-tot(g,2))[:TOP]}
        pool=set(itertools.chain(*top.values()))
        out[sz]={'top':top,'ngrams':{g:{'cost':[round(v) for v in d[g][0]],'impressions':[round(v) for v in d[g][1]],
                 'conv_value':[round(v) for v in d[g][2]],'clicks':[round(v) for v in d[g][3]]} for g in pool}}
    return out
payload={'brands':list(SITES),'brandLabels':{k:v[0] for k,v in SITES.items()},'currentBrand':'site_a',
         'data':{k:build(v[1]) for k,v in SITES.items()}}
js=json.dumps(payload,separators=(',',':'))
src=open(os.path.join(HERE,'src.html')).read()
assert '__DATA__' in src
open(os.path.join(HERE,'../../portfolio/demos/ngram-trends.html'),'w').write(src.replace('__DATA__',js))
print(len(js), {k:{s:len(payload['data'][k][s]['ngrams']) for s in ('1gram','2gram','3gram')} for k in SITES})
