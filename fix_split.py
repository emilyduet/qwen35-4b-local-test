# EmilyDuet, CC BY-NC 4.0
# 踩坑：分帳題換成「一步一步算好的問法」再試 3 次
import json,time,urllib.request
P='聚餐分帳。第一步：不含酒的餐點是 3280-800 元，4 個人平分。第二步：每人金額乘以 1.1（服務費）。每人不含酒要付多少元？最後一行只寫數字。'
R=[]
for k in range(3):
    b=json.dumps(dict(model='qwen3.5:4b',messages=[dict(role='user',content=P)],think=True,stream=False,options=dict(num_ctx=16384,num_predict=12000))).encode(); t=time.time()
    r=json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:11434/api/chat',b,{'Content-Type':'application/json'}))); a=r['message']['content']
    R.append(dict(prompt=P,sec=round(time.time()-t,1),tok=r['eval_count'],done=r['done_reason'],ok=a.strip().endswith('682'),answer=a)); print(R[-1]['ok'],R[-1]['sec'],R[-1]['tok'],a[-80:].replace('\n',' / '))
json.dump(R,open('results/fix_split.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
