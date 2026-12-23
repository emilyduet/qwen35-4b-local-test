# 10 題日常工作，每題都有程式能判斷的答案。EmilyDuet, CC BY-NC 4.0
import re,json
def js(s):
    m=re.search(r'\[.*\]|\{.*\}',s,re.S); return json.loads(m.group())
def nums(s): return [float(x.replace(',','')) for x in re.findall(r'\d[\d,]*(?:\.\d+)?',s)]
def simp(s):   # Big5 編不出來的中文字，就當成簡體字
    r=set()
    for ch in s:
        if '\u4e00'<=ch<='\u9fff':
            try: ch.encode('big5')
            except UnicodeEncodeError: r.add(ch)
    return r
def code(s):
    m=re.search(r'```(?:python)?\s*(.*?)```',s,re.S); return m.group(1) if m else s
def runfn(s,name,cases):
    g={}; exec(code(s),g); return all(g[name](*a)==b for a,b in cases)
long_=''.join(f'第{i}條：{t}。\n' for i,t in enumerate(['辦公室冷氣設定在二十六度','最後離開的人要關燈','影印紙放在三樓櫃子','訪客需要在一樓換證','會議室要提前預約','垃圾每天下午四點收','飲水機每季保養一次','停車位依部門分配']*15,1)).replace('第77條：會議室要提前預約。','第77條：出差住宿費每晚上限三千二百元，超過要主管簽名。')
T=[
('抓待辦','從會議紀錄抓出待辦，只輸出 JSON 陣列，每筆欄位 who、task、due（YYYY-MM-DD）。\n會議日期 2026-12-24（星期四）。小美：下週一前把報價單寄給客戶。阿德：明天要訂好會議室。志明說他對新版網站沒意見。小美月底前要交年度報告。',
 lambda s:sorted((x['who'],x['due']) for x in js(s))==sorted([('小美','2026-12-28'),('阿德','2026-12-25'),('小美','2026-12-31')])),
('收據加總','這些花費總共多少元？最後一行只寫數字。\n便當 85、咖啡 120、計程車 235、影印 46、停車 3 小時每小時 40、文具 199 打八折後四捨五入到整數',lambda s:nums(s.strip().splitlines()[-1])[-1:]==[765.0]),
('分帳','四個人聚餐，餐點加酒一共 3,280 元，其中酒錢是 800 元，結帳時整筆再加一成服務費。小華沒喝酒，所以酒錢由另外三人平分，其他四人平分，服務費照各人金額算。小華要付多少元？最後一行只寫數字。',lambda s:nums(s.strip().splitlines()[-1])[-1:]==[682.0]),
('長文找答案','規定如下：\n'+long_+'\n問題：出差住宿一晚最多報多少錢？寫在第幾條？',lambda s:('3200' in s.replace(',','') or '三千二百' in s) and '77' in s),
('英翻中','把這封信翻成繁體中文（台灣用語），只輸出譯文：\nHi Emily, the shipment of 1,250 units will arrive on January 8 instead of January 5. Please confirm the new delivery address by Friday. The total stays at $4,300.',lambda s:('1,250' in s or '1250' in s or '一千二百五十' in s) and re.search(r'1\s*月\s*8\s*日',s) and re.search(r'1\s*月\s*5\s*日',s) and ('4,300' in s or '4300' in s) and 'shipment' not in s and not simp(s)),
('轉台灣用語','改成台灣的繁體中文用語，只輸出改好的句子：\n这个软件的视频质量很好，请把文件发送到我的邮箱。',lambda s:'軟體' in s and '影片' in s and ('品質' in s or '畫質' in s) and ('信箱' in s or '電子郵件' in s) and '檔案' in s and not simp(s)),
('客訴回信','幫我回覆客訴，100 字以內（含標點），要道歉、要提到訂單編號 A2093、要說三天內退款，不要列點，用繁體中文，只輸出回信內容。客人說：杯子收到就破了。',lambda s:len(s.strip())<=100 and 'A2093' in s and '退款' in s and ('抱歉' in s or '歉' in s) and ('三天' in s or '3天' in s or '3 天' in s or '三日' in s) and not simp(s)),
('寫程式','寫一個 Python 函式 fmt(sec)，把秒數變成「1:02:03」；不到一小時變成「2:03」。只輸出程式碼。',lambda s:runfn(s,'fmt',[((3723,),'1:02:03'),((123,),'2:03'),((5,),'0:05'),((3600,),'1:00:00')])),
('Excel 公式','A 欄是日期、B 欄是金額（第 2 到 100 列）。寫一個公式加總 2026 年 12 月的金額，只輸出公式。',None),
('星期幾','2027 年 2 月 14 日是星期幾？最後一行只寫「星期」加一個字。',lambda s:re.search('星期[日天]',s.strip().splitlines()[-1])),
]
def excel(s):
    s=s.replace('`','').replace('$','').upper().replace('B:B','B2:B100').replace('A:A','A2:A100')
    a=re.search(r'SUMIFS\(B2:B100',s) and s.count('A2:A100')>=2 and re.search(r'DATE\(2026,12,1\)|2026[/-]12[/-]0?1',s) and re.search(r'DATE\(2027,1,1\)|2027[/-]0?1[/-]0?1|DATE\(2026,12,31\)|2026[/-]12[/-]31|EOMONTH',s)
    b='SUMPRODUCT' in s and 'YEAR(A2:A100)=2026' in s.replace(' ','') and 'MONTH(A2:A100)=12' in s.replace(' ','') and 'B2:B100' in s
    return bool(a or b)
T[8]=(T[8][0],T[8][1],excel)
