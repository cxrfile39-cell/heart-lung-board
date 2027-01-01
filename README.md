# Heart & Lung Guideline Board

心臟（內科、外科、放射）與肺臟（內科、外科、放射）的最新指引與期刊文章：https://cxrfile39-cell.github.io/heart-lung-board/

| 檔案 | 內容 | 更新方式 |
|---|---|---|
| `index.html` | 網頁本體（先選心臟／肺臟，再選科別） | 改版時才動 |
| `data.json` | 50 個主題的重點指引（含一句繁中重點）、搜尋關鍵字、期刊 | 每週一由 Claude 排程更新 |
| `feed.json`、`abstracts.json` | PubMed 最新文章與摘要 | GitHub Actions 每天自動產生，不要手改 |
| `handbook/` | 心臟、肺臟重點筆記（見 `handbook/README.md`） | 每週一由 Claude 排程更新 |
| `nhi.html` | 心肺用藥健保給付規定，讀取同網域 `/-nhi-drug-rules/data/` | 該站改網址或格式時才動 |
| `meetings.html`、`meetings.json` | 心肺國際會議日期、地點、截止日（`o`：1 為官網確認，0 為第三方資料） | `meetings.json` 每週一由 Claude 排程更新 |
| `teach/`（cmr.html、cmr.js、refs.js、terms.js、sim.js、teach.js、teach.css） | 心臟 MRI 教學。引用寫 `[[PMID]]`，整張表同一來源時在表格加 `c:"PMID"`，編者整理寫 `[[x]]`；新名詞加在 terms.js，會自動補英文；影像由 sim.js 計算，捲到才畫。改檔後 cmr.html 的 `?v=` 與 sw.js 版號加一 | 手動 |
| `scripts/build_feed.mjs` | 查詢 PubMed 的程式 | |

- Secret `NCBI_API_KEY`（選用）：Settings → Secrets and variables → Actions；沒有也能跑，只是較慢。
- 心肺限定詞與四區查詢式同時寫在 `index.html` 與 `scripts/build_feed.mjs`，修改時兩邊要一致。
- `data.json` 的科別代號：`h` 開頭是心臟（hmed、hsurg、hrad），`l` 開頭是肺臟（lmed、lsurg、lrad）。
- 內容為篩選整理，請以原文為準，不構成臨床建議。

製作者：JHC，以 Claude 協助開發

## 顯示與速度規則（2027-01-02，與腹部泌尿婦科站一致）
- 顯影劑寫「商品名（學名）」，例：Primovist（gadoxetate）。筆記內容檔只寫學名，`handbook/build.py` 的 `BRAND` 會自動加商品名；新藥在那裡補一筆。
- MRI sequence 與 phase 名稱全用英文（T1WI、fat-suppressed T2WI、arterial phase、bi-phase CT）。首頁指引重點的中文句子也一樣。
- 手機按鍵文字不可斷行；比較表一列一個選項，第一欄要有欄名。
- `sw.js`：頁面先開手機裡的備份，背景更新後顯示「這一頁有新版，點此更新」。改版時把 `CACHE` 版號加一；改 js／css 時把各頁與 `PRE` 裡的 `?v=` 一起加一。
- `abstracts.json` 很大，點「摘要」才下載，不要改回開頁就載入。
- `reload.js`：App 內每一頁的重新整理鍵與新版提示；`nowrap.js`：數字與單位等不拆行。新頁面都要載入這兩支。
