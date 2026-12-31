import os,certifi
# Máy đi qua proxy có chứng chỉ riêng thì đặt SSL_CERT_FILE
if os.environ.get('SSL_CERT_FILE'): certifi.where=lambda:os.environ['SSL_CERT_FILE']
import edge_tts,asyncio,hashlib,subprocess,numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
os.makedirs(S+'raw',exist_ok=True)
SR=24000
V={'王经理':('zh-CN-YunyangNeural','-8%'),'小阮':('zh-CN-XiaoxiaoNeural','-8%'),'李明':('zh-CN-YunxiNeural','-8%'),'男':('zh-CN-YunxiNeural','-8%'),'女':('zh-CN-XiaoxiaoNeural','-8%'),'男2':('zh-CN-YunjianNeural','-8%'),'女2':('zh-CN-XiaoyiNeural','-8%'),'问':('zh-CN-YunyangNeural','-10%'),'慢':('zh-CN-XiaoxiaoNeural','-20%')}
def path(r,t): return S+'raw/'+hashlib.md5((r+t+str(V[r])).encode()).hexdigest()+'.mp3'
async def one(sem,r,t):
    p=path(r,t)
    if os.path.exists(p) and os.path.getsize(p)>0: return
    async with sem:
        for k in range(5):
            try:
                await edge_tts.Communicate(t,V[r][0],rate=V[r][1],proxy=os.environ.get('HTTPS_PROXY')).save(p+'.t');os.rename(p+'.t',p);return
            except Exception as e: err=e;await asyncio.sleep(1+2*k)
        print('FAIL',r,t,repr(err)[:200])
def fetch(items):
    async def go():
        s=asyncio.Semaphore(5);await asyncio.gather(*[one(s,*i) for i in dict.fromkeys(items)])
    asyncio.run(go())
def wav(r,t):
    b=subprocess.run(['ffmpeg','-v','error','-i',path(r,t),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    x=np.frombuffer(b,np.float32);e=np.where(np.abs(x)>.012)[0];x=x[max(0,e[0]-1400):e[-1]+3600].copy()
    return x/np.abs(x).max()*.82
sil=lambda s:np.zeros(int(s*SR),np.float32)
def ding(f=880,d=.35):
    t=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*f*t)*np.exp(-9*t)*.25).astype(np.float32)
def save(x,p,br='64k'):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a',br,p],input=np.asarray(x,np.float32).tobytes(),check=True)
