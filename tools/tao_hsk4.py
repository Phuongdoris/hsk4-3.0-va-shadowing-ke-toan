import sys,json;from exam import *;from giong_doc import *;from concurrent.futures import ThreadPoolExecutor
O=S+'hsk4/audio/';cn='零一二三四五六七八九十';num=lambda n:cn[n] if n<=10 else (cn[n//10] if n>19 else '')+'十'+(cn[n%10] if n%10 else '')
n=1;P=[];intro=[('问','大家好！欢迎参加中文水平模拟考试，四级。听力部分一共三十二题，每题只听一次。'),('问','第一部分，第一到十四题。请选出正确答案。现在开始第一题。'),('问','第二部分，第十五到三十二题。请选出正确答案。现在开始第十五题。')]
need=list(intro)
for i,x in enumerate(LS):
    if i%2 and i<14 : x['s']=[({'男':'男2','女':'女2'}[r] if i%4==3 else r,t) for r,t in x['s']]
    x['n0']=n;n+=len(x['q']);m=x['n0'];k=len(x['q'])
    x['head']=f'第{num(m)}题。' if k==1 else f'第{num(m)}到{num(m+k-1)}题，根据下面这段话回答问题。'
    x['ask']=[(f'第{num(m+j)}题。' if k>1 else '')+(('问：' if k==1 else ''))+q[0] for j,q in enumerate(x['q'])]
    need+=[('问',x['head'])]+x['s']+[('问',a) for a in x['ask']]
assert n==33
fetch(need)
full=[sil(1),wav(*intro[0]),sil(1.5),wav(*intro[1]),sil(1.5)];cue=[];t=0
def tl(): return sum(map(len,full))/SR
jobs=[]
for i,x in enumerate(LS):
    if x['n0']==15: full+=[ding(),sil(1),wav(*intro[2]),sil(1.5)]
    b=[wav(*s) for s in x['s']];q=[wav('问',a) for a in x['ask']]
    cue.append([round(tl(),1),x['n0']])
    item=[]
    for y in b: item+=[y,sil(.45)]
    item+=[sil(.6)]
    solo=list(item);full+=[wav('问',x['head']),sil(.8)]+item
    for y in q: solo+=[y,sil(1.2)];full+=[y,sil(15)]
    jobs.append((np.concatenate([sil(.05)]+solo),O+f'q{x["n0"]:02}.mp3','48k'))
full+=[wav(*('问',intro[0][1])) *0] if 0 else [ding(660),sil(1)]
print('full min',tl()/60);jobs.append((np.concatenate(full),O+'nghe-ca-phan.mp3','48k'))
with ThreadPoolExecutor(4) as e: list(e.map(lambda j:save(*j),jobs))
strip=lambda r:r[0]
d=dict(L=[dict(n=x['n0'],s=[[strip(r),t] for r,t in x['s']],q=x['q'],w=x['n']) for x in LS],B1=B1,B2=B2,RC=RC,RD=RD,RP=RP,RG=RG,WR=WR,E=ESSAY)
open(S+'hsk4/data.js','w').write('const DATA='+json.dumps(d,ensure_ascii=False,indent=0)+';\n')
