import json as j,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
M=dict(happy='yay',sad='sorry',tired='rest',anxious='breathe',angry='vent',excited='thrilling',lonely='company',bored='game')
i=os.listdir('/input')[0]
d=j.load(open('/input/'+i))
m={w for w in W(d['message'].lower())if len(w)>2}
b=[h[6:]for h in d['history']if h[:6]=='user: 'and any(len(w)>2 and w in m for w in W(h[6:].lower()))]
r=list(dict.fromkeys(x for l in b for x in N(l)))
p=f"{d['name']}, {M[d['mood']]}!"
if r:p+=' '+' '.join(r)
c=[h[11:]for h in d['history']if h[:11]=='companion: ']
if c and W(p.lower())==W(c[-1].lower()):p+=' again'
s=[]
for n in dict.fromkeys(N(d['message'])):
 if s and len(s[-1])+1+len(n)<101:s[-1]+=' '+n
 else:s.append(n)
open('/output/'+i[:-3]+'.out','w').write(j.dumps({'reply':p,'remember':s})+'\n')
