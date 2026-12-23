# EmilyDuet, CC BY-NC 4.0
import json,time,urllib.request,os,sys
from tasks import T
M='qwen3.5:4b'; L='gpu.lock'
try: f=os.open(L,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
except FileExistsError: sys.exit('顯示卡有人在用')
os.write(f,json.dumps(dict(owner='test',note='實測')).encode()); os.close(f)
def ask(p,think,n=12000):
    b=json.dumps(dict(model=M,messages=[dict(role='user',content=p)],think=think,stream=False,keep_alive='10m',options=dict(num_ctx=16384,num_predict=n))).encode()
    t=time.time(); r=json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:11434/api/chat',b,{'Content-Type':'application/json'}),timeout=600)); return r,time.time()-t
R=json.load(open('results/raw.json',encoding='utf-8')) if os.path.exists('results/raw.json') else []
have={(x['think'],x['task'],x['run']) for x in R if 'task' in x}   # 做過的不重做
try:
    r,s=ask('你好',False); print('首次載入',round(r['load_duration']/1e9,1),flush=True); R[:0]=[] if R else [dict(load=r['load_duration']/1e9)]
    os.system('ollama ps & nvidia-smi --query-gpu=memory.used --format=csv')
    for think in (False,True):
        for i,(n,p,c) in enumerate(T):
            for k in range(3):
                if (think,n,k+1) in have: continue
                r,s=ask(p,think); a=r['message']['content']
                try: ok=bool(c(a))
                except Exception as e: ok=False
                R.append(dict(think=think,task=n,run=k+1,ok=ok,sec=round(s,1),tok=r['eval_count'],tps=round(r['eval_count']/r['eval_duration']*1e9,1),done=r['done_reason'],answer=a))
                json.dump(R,open('results/raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
            q=[x for x in R if x.get('task')==n and x['think']==think]; print(think,n,[x['ok'] for x in q],[x['sec'] for x in q],[x['tok'] for x in q],q[0]['tps'],flush=True)
finally: os.remove(L)
