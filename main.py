import json,os,re,sys
LIM=400
W=re.compile(r'[^\W_]+')
M={'happy':('yay','wonderful','delighted','celebrate','glad','sunshine'),'sad':('sorry','hug','comfort','gentle','tissues','heart'),'tired':('rest','nap','cozy','recharge','cheer','pillow'),'anxious':('breathe','steady','safe','calm','slowly','grounded'),'angry':('vent','unfair','fuming','rant','frustrating','steam'),'excited':('thrilling','buzzing','woohoo','eager','ecstatic','hype'),'lonely':('company','together','friend','beside','alone','visit'),'bored':('game','puzzle','adventure','explore','riddle','quest')}
def ws(s):return W.findall(s)
def ns(s):return[w for w in ws(s)if w[0].isupper()and w!='I']
def cf(s):return[w.casefold()for w in ws(s)]
a=sys.argv
if len(a)>2:i,o=a[1],a[2]
else:
 f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0];i='/input/'+f;o='/output/'+f[:-3]+'.out'
d=json.load(open(i,encoding='utf-8'))
n=d['name'];h=d['history'];m=d['message']
mw={w.casefold()for w in ws(m)if len(w)>2}
r=[]
for x in h:
 if x.startswith('user: '):
  t=x[6:]
  if any(w.casefold()in mw for w in ws(t)if len(w)>2):
   for y in ns(t):
    if y not in r:r.append(y)
L=''
for x in h:
 if x.startswith('companion: '):L=x[11:]
lw=cf(L)
def ok(s):return cf(s)!=lw
ml=M[d['mood']]
p=None
for w in ml:
 s=f"{n}, {w}!"+(f" I remember {' '.join(r)}." if r else " I am here for you.")
 if ok(s):p=s;break
if p is None:p=f"{n}, {ml[0]}!"+(f" I remember {' '.join(r)}." if r else " I am here for you.")+" again"
if len(p)>LIM:
 p=f"{n}, {ml[0]} {' '.join(r)}"
 if not ok(p):p+=' again'
mn=[]
for y in ns(m):
 if y not in mn:mn.append(y)
rem=[];g=[]
for y in mn:
 if g and len('mentioned '+', '.join(g+[y]))>100:rem.append('mentioned '+', '.join(g));g=[y]
 else:g.append(y)
if g:rem.append('mentioned '+', '.join(g))
os.makedirs(os.path.dirname(o)or'.',exist_ok=True)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':rem})+'\n')
