# 3 GB 的免費 AI 在自己電腦跑：先思考再回答，30 次從對 10 次變 24 次

> **English:** Hands-on test of the official Qwen3.5 4B (3.3 GB) running locally with Ollama on Windows. Ten everyday office tasks in Traditional Chinese, 3 runs each, auto-graded: thinking off 10/30, thinking on 24/30. Includes prompts, grader, raw answers, and one pitfall (endless thinking) with a workaround.

不用帳號、不用付費，問題留在自己的電腦。小模型開不開「思考」，差別很大。

| 不思考：答 804，錯 | 先思考：答 765，對 |
|---|---|
| ![不思考](screenshots/2_think_off_wrong_804.png) | ![先思考](screenshots/3_think_on_right_765.png) |

## 3 步驟使用

1. 到 [Ollama 官網](https://ollama.com/download) 下載安裝。
2. 打開命令提示字元或 PowerShell，輸入 `ollama run qwen3.5:4b`。第一次會下載 3.3 GB。
3. 直接打中文問它。思考預設是開的；想關掉就加 `--think=false`，想看花多久就加 `--verbose`。

![第一次對話](screenshots/0_first_run.png)

![模型資訊](screenshots/1_model_info.png)

## 測試結果（2026-12-24，每題每種設定 3 次）

環境：Windows 11、RTX 5090、Ollama 0.40.21、`qwen3.5:4b`（Q4_K_M）。上下文設 16,384，每次最多輸出 12,000 token。

| 題目 | 不思考 | 平均秒數 | 先思考 | 平均秒數 |
|---|---|---|---|---|
| 會議紀錄抓待辦和日期 | 0/3 | 0.5 | 3/3 | 16.7 |
| 收據加總（有打折） | 0/3 | 0.1 | 3/3 | 10.1 |
| 聚餐分帳（有人沒喝酒） | 1/3 | 6.0 | 0/3 | 45.4 |
| 120 條規定裡找答案 | 3/3 | 0.5 | 3/3 | 4.8 |
| 英文信翻中文 | 2/3 | 0.3 | 3/3 | 19.7 |
| 改成台灣用語 | 2/3 | 0.1 | 2/3 | 17.0 |
| 100 字內回覆客訴 | 0/3 | 0.3 | 3/3 | 25.3 |
| 寫一個 Python 小函式 | 1/3 | 0.4 | 3/3 | 19.2 |
| Excel 加總公式 | 0/3 | 0.3 | 3/3 | 22.0 |
| 算星期幾 | 1/3 | 0.1 | 1/3 | 30.0 |
| **合計** | **10/30** | **0.9** | **24/30** | **21.0** |

- 速度每秒約 270 token。測試時整張顯示卡用了約 5.4 GB 記憶體，含其他程式約 0.9 GB。其他顯示卡會比較慢，我們沒有測。
- 每次答案都不一樣，3 次只能看出大方向。
- 截圖是另外在命令列各跑 1 次，不算在上面的 60 次裡。
- 改分程式跑完後放寬過一次：「星期天」、整欄寫法 `B:B`、「一千二百五十」原本被當成錯，其實都對，已改成算對。

## 踩到的坑

| 坑 | 解法 |
|---|---|
| 「聚餐分帳」開思考，3 次都想到 12,000 token 的上限，45 秒後沒交出答案 | 把題目拆成第一步、第二步再問，3 次都答對 682，平均 15.5 秒（[紀錄](results/fix_split.json)） |
| 為了快把思考關掉，算錢 3 次都錯 | 算錢、排日期要開思考；只是在長文裡找答案，關掉也對 |
| 它說得很有把握，還是會錯 | 金額和日期自己再核對一次 |

![拆步驟](screenshots/4_split_steps_682.png)

## 檔案

| 位置 | 內容 |
|---|---|
| [`tasks.py`](tasks.py) | 10 題的題目和改分規則 |
| [`run.py`](run.py)、[`regrade.py`](regrade.py) | 跑測試、重新改分（開頭的 `L=` 是我們自己的顯示卡排隊檔，請改成你電腦上的路徑） |
| [`results/`](results) | 全部原始答案和總表 |

## 影片

1 分鐘實測影片：<https://www.youtube.com/shorts/SsLgPnHCCew>

EmilyDuet 頻道：<https://www.youtube.com/channel/UC3T-DiCgDp4_JdcTGE6ZIFQ>

## 原專案與授權

- [Qwen3.5 4B](https://huggingface.co/Qwen/Qwen3.5-4B)：Apache-2.0。[Ollama](https://github.com/ollama/ollama)：MIT。這裡沒有放模型。
- 本專案的題目、程式、紀錄、截圖：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hant)，分享請標示 EmilyDuet 並附上本專案連結，不可以商業使用。
- 我們和 Qwen、Ollama 沒有關係。
