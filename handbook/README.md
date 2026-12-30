# 心肺重點筆記

個人整理，僅供參考；非任何學會或醫院的官方文件。

- 心臟：https://cxrfile39-cell.github.io/heart-lung-board/handbook/heart.html （[Markdown](HANDBOOK_heart.md)）
- 肺臟：https://cxrfile39-cell.github.io/heart-lung-board/handbook/lung.html （[Markdown](HANDBOOK_lung.md)）

## 修改方式

1. 內容寫在 `content_heart.py` 與 `content_lung.py`。每一條格式為 `("文字", "來源代號 來源代號")`，表格用 `T(欄名, 列, "來源", "說明")`。
   多句條目逐句標示：來源以 `|` 分組，組數須等於句數；整條只有一筆來源時不必重複寫。
2. 來源代號：純數字為 PubMed PMID（書目在 `refs.json`）；`W_` 開頭為網頁（`web_refs.json`）。
3. 執行 `python3 handbook/build.py` 產生 `heart.html`、`lung.html` 與 Markdown。沒有來源、來源不存在、有未使用的來源，都會停止。

- 只寫實際讀到的內容；數字、門檻、族群須與來源一致。`refs.json` 的 `lv` 是實際讀到的範圍（全文／摘要／僅書目）。
- 內容用英文，句子要短；章名中英並列。各學會建議不同時要寫明是哪個學會。
- `seen.json` 是已評估過的連結，避免每週更新重複處理。

- 兩本筆記以放射科為主：章節順序為「先看這裡」→ 放射（hr-、lr- 開頭）→ 內科 → 外科；「先看這裡」的 Imaging 表放在臨床表之前。
- 每週更新時，影像相關的候選先評估、先收錄（ACR 適用性準則、Lung-RADS／CAD-RADS／PE-RADS、SCCT、SCMR、ASE、ASNC、ESCR、Fleischner、ESTI、STR、CIRSE／SIR 等），再處理內外科。臨床指引若含影像建議，寫進對應的 hr-／lr- 章節。

更新紀錄：2026-12-31 建立；同日改版頁首。

2026-12-31 放射科內容擴充：心臟放射 3 → 8 章、胸腔放射 3 → 11 章，Lung-RADS 更新為 v2026。
