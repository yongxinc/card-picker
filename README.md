# 刷哪張卡

選你在的店，看看刷哪張信用卡最划算。純靜態網頁，不需要伺服器，也不收集個人資料。

## 部署到 GitHub Pages

1. 把這個資料夾裡的所有檔案放到專案的最上層。
2. 到 Settings → Pages，Source 選 **Deploy from a branch**，Branch 選 `main`、資料夾選 `/ (root)`，按 Save。
3. 等一兩分鐘，網址是 `https://你的帳號.github.io/專案名稱/`。

## 更新資料

1. 改 `tools/build_cards.py`（不要直接改 `cards.json`）。
2. 執行 `python3 tools/build_cards.py`，程式會檢查地點和條件有沒有寫錯。
3. commit 並 push。

## 檔案

| 檔案 | 用途 |
|---|---|
| `index.html` | 畫面與計算 |
| `cards.json` | 信用卡回饋資料（由下面的程式產生） |
| `tools/build_cards.py` | 資料原稿，改完執行 `python3 tools/build_cards.py` |
| `manifest.webmanifest`、`sw.js`、`icon-*.png` | 手機桌面圖示與離線使用 |

## 說明

資料整理自銀行官網與公開網站，權益會變動，刷卡前請以發卡銀行公告為準。內容只比較回饋，不是辦卡或理財建議。卡面是示意圖，與各銀行無關。

## 銀行公告監測、優惠更新與到期提醒（第三階段）

詳細設定及審核流程見 [tools/MONITOR.md](tools/MONITOR.md)。

- GitHub Actions → **信用卡官方公告監測**：每天台灣時間約 07:17 執行，也可以手動 Run workflow。初次建立基準，不假定續期。
- 來源由已收錄卡片的官方網域白名單產生，優先檢查參考日無有效規則及近期到期的卡；讀取失敗、頁面改動、發現新公告網址及完整日期區間都會列在報告。
- 只有人工核准關聯且官方頁面除唯一明確日期區間外完全相同的續期，才可由程式提議 append-only 資料更新。其他條件變更必須人工查證。
- 預設只產生報告與候選檔，**不寫入 main、不開 PR、不建立 Issue**。可選擇開啟草稿 PR 及 GitHub Issue 提醒。人工審核後才合併。
- 網頁「任務」顯示私人持卡到期狀態，並可匯出 30、7、1 天前與當天行事曆提醒。銀行監測儀表板顯示已發布快照，不代表即時查詢。
