# EmilyDuet, CC BY-NC 4.0
# 用 tasks.py 的規則重新改分，輸出 results/summary.csv
import json,csv
from tasks import T
R=json.load(open('results/raw.json',encoding='utf-8')); g={t[0]:t[2] for t in T}
for r in R[1:]:
    try: r['ok']=bool(g[r['task']](r['answer']))
    except Exception: r['ok']=False
json.dump(R,open('results/raw.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
w=csv.writer(open('results/summary.csv','w',encoding='utf-8-sig',newline='')); w.writerow(['題目','不思考 答對/3','平均秒','思考 答對/3','平均秒'])
tot={}
for t in g:
    row=[t]
    for th in (False,True):
        q=[r for r in R[1:] if r['task']==t and r['think']==th]; row+=[sum(r['ok'] for r in q),round(sum(r['sec'] for r in q)/len(q),1)]; tot.setdefault(th,[]).extend(q)
    w.writerow(row); print(*row)
for th,q in tot.items(): print(th,sum(r['ok'] for r in q),'/',len(q),'平均',round(sum(r['sec'] for r in q)/len(q),1),'秒','tps',round(sum(r['tps'] for r in q)/len(q)))
