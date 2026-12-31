# Gộp mỗi trang thành một file HTML duy nhất (audio, logo, dữ liệu nằm bên trong).
# Dùng: python3 tao_html_don.py THU_MUC_XUAT
import base64,glob,json,os,sys
G=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1];os.makedirs(O,exist_ok=True)
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
HELP='''<script>
const FILES=%s,URLS={};
const U=p=>URLS[p]||(URLS[p]=URL.createObjectURL(new Blob([Uint8Array.from(atob(FILES[p]),c=>c.charCodeAt(0))],{type:'audio/mpeg'})));
</script>
'''
def thay(s,a,b):
    assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
def gop(d,ten,sua):
    D=f'{G}/{d}/';s=open(D+'index.html').read()
    au={'audio/'+os.path.basename(f):b64(f) for f in sorted(glob.glob(D+'audio/*.mp3'))}
    for a,b in sua: s=thay(s,a,b)
    s=s.replace('"ada-logo.png"','"data:image/png;base64,'+b64(D+'ada-logo.png')+'"')
    for j in('data.js','pics.js'):
        if os.path.exists(D+j): s=thay(s,f'<script src="{j}"></script>','<script>\n'+open(D+j).read()+'</script>\n'+(HELP%json.dumps(au) if j=='data.js' else ''))
    open(f'{O}/{ten}','w').write(s);print(ten,round(os.path.getsize(f'{O}/{ten}')/1e6,1),'MB',len(au),'audio')
gop('shadowing','shadowing-ke-toan.html',[('a.src=src;','a.src=src.startsWith("audio/")?U(src):src;'),('src="audio/${f[0]}.mp3"','src="${U(`audio/${f[0]}.mp3`)}"'),('<a href="audio/${f[0]}.mp3" download>','<a href="${U(`audio/${f[0]}.mp3`)}" download="${f[0]}.mp3">')])
gop('hsk4','de-thi-thu-hsk4-3.0.html',[("au.src='audio/nghe-ca-phan.mp3'","au.src=U('audio/nghe-ca-phan.mp3')"),('au.src=`audio/${d.au}.mp3`','au.src=U(`audio/${d.au}.mp3`)')])
