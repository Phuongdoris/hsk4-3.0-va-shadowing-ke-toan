from lesson import *;from giong_doc import *;import json
lines=[(i,l) for i,s in enumerate(scenes) for l in s[2]]
pats=[e for p in patterns for e in p[2]]
fetch([(l[0],l[1]) for _,l in lines]+[('慢',v[0]) for v in vocab]+[('小阮',e[0]) for e in pats])
O=S+'shadowing/audio/';C=[wav(l[0],l[1]) for _,l in lines]
for i,x in enumerate(C): save(np.concatenate([sil(.05),x]),O+f'l{i+1:02}.mp3')
for i,v in enumerate(vocab): save(wav('慢',v[0]),O+f'v{i+1:02}.mp3')
for i,e in enumerate(pats): save(wav('小阮',e[0]),O+f'p{i+1:02}.mp3')
def build(f):
    r=[sil(.5)];ps=-1
    for (s,l),x in zip(lines,C):
        if s!=ps and ps>=0: r+=[sil(.6),ding(),sil(.8)]
        ps=s;r+=f(l,x)
    return np.concatenate(r+[sil(1)])
save(build(lambda l,x:[x,sil(.55)]),O+'1-hoi-thoai-tu-nhien.mp3')
subprocess.run(['ffmpeg','-v','error','-y','-i',O+'1-hoi-thoai-tu-nhien.mp3','-af','atempo=0.75','-b:a','64k',O+'2-hoi-thoai-cham.mp3'],check=True)
gap=lambda x:sil(len(x)/SR*1.25+.7)
save(build(lambda l,x:[x,gap(x),x,gap(x)]),O+'3-shadowing-co-khoang-lap.mp3')
save(build(lambda l,x:[sil(.2),ding(1320,.2),sil(len(x)/SR*1.35+.8)] if l[0]==R else [x,sil(.3)]),O+'4-dong-vai-ke-toan.mp3')
d=dict(scenes=[dict(t=s[0],d=s[1],lines=[dict(r=l[0],h=l[1],p=l[2],v=l[3]) for l in s[2]]) for s in scenes],vocab=vocab,patterns=patterns)
open(S+'shadowing/data.js','w').write('const DATA='+json.dumps(d,ensure_ascii=False,indent=0)+';\n')
