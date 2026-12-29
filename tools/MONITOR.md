# 銀行公告監測與信用卡資料安全更新

## 1. 快速啟用

1. 將本次差異套用到 card-picker，確認測試通過，再自行提交至 GitHub 的 main。
2. 到 Actions → 信用卡官方公告監測 → Run workflow。第一次先建立網頁內容 SHA-256 基準，並產生報告；沒有預先核准的續期對應時，不產生任何新優惠。
3. 每日排程 UTC 23:17（台灣次日 07:17），GitHub 排程可能延遲，需維持 Actions 啟用。長期不活動的公開 repository 排程可能被停用。
4. 下載 Actions 的 **card-benefit-monitor** artifact（保留 30 天）：
   - monitor-status.json：監測快照與逐來源狀態、日期訊號、到期提醒、候選數、新發現網址。
   - report.md：人工審核用摘要。
   - watch-templates.json：潛在規則對應，全部 approved=false；不是已查證優惠。
   - candidate/tools/verified_updates.json：既有核准清單，加上嚴格續期新候選。
   - candidate/cards.json：完整候選卡庫，不是已發布版本。
5. 預設 GitHub 權限僅讀取。不需 API key、不需銀行帳號、不需要後端。

## 2. 監測邏輯

- 從 cards.json 的 src 抽取完整 HTTPS 網址、依 tools/monitor_config.json 的各銀行白名單確認來源；不使用理財部落格作為自動更新證據。
- 2026-12-29 基準盤點：59 張卡、78 個原始官方網址、35 個優先網址涉及 30 張在 2027-01-01 無有效規則的卡。這是既有資料的網址盤點，不代表已成功讀取 78 頁或查證銀行的 2027 權益。
- 參考日平時為次日；年底 31 天內使用下一年元旦。先查參考日缺規則的卡，再查 30 天內到期卡，其餘最後。
- 每個來源分為 baseline、changed、unchanged、error；上次成功 SHA 與日期保留，error 不覆蓋成功內容。changed 待審狀態持續到維護者把該 URL 的當前 SHA 加到 tools/monitor_ack.json 的 acknowledged 清單，例如物件有 url 和 sha 欄位。
- 使用 HTML 可見文本及 PDF 文字，去除 script/style，以 NFKC 正規化；比對整頁 SHA-256。附完整西元／民國日期區間差異訊號，但不以正則直接猜卡片回饋。網頁改版可能是假陽性；圖片公告、掃描 PDF、JS 動態頁面、驗證碼、跳轉網址及存取受限頁面會漏判或報失敗，應人工查證。
- 讀取 robots.txt、禁止不允許的監測、拒絕非白名單、非公開 DNS、非 HTTPS、登入資訊或不允許 port；不繞過封鎖；每來源限制大小、超時、同站節流。跳轉會標記需人工檢查，不直接追蹤。
- 官方頁面上的公告連結亦列在 discovered_links；同站、無 query、公用信用卡活動型路徑且非登入／申請，最多挑 20 個於下一輪監測；僅探索一層。其他新來源可人工確認後加入 announcement_sources.json（sources 陣列物件：card_id、url）。
- Actions cache 只保存快照雜湊、日期區間及錯誤；快取失效會重新建立基準。公開報告不保存銀行網頁全文。報告日期不是優惠生效日期。未變化或發生錯誤都不能當成續期。

## 3. 自動更新的明確安全門檻

### A. 建立核准對應，才能自動續期

初始 renewal_watch.json 故意是空的：不把尚未經官方查核的 2027 優惠偷偷延長。

1. 從 watch-templates.json 挑一個對應，打開 source_url，逐項確認舊規則（old_rule_sha）與官網的回饋率、通路、支付、資格、上限、排除、方案、期間均吻合；確認該日期區間是此規則適用的活動期間，而不是帳單或其他活動期間。
2. 只有官網完整明示舊期間才能核准。人工將對應物件加入 tools/renewal_watch.json 的 watches，將 approved 改成 true。保留 masked_sha、old_end、rule 指紋和來源。同一來源的不同規則可建多筆對應，每一筆都需人工確認。
3. 下一次執行，只有官方頁面**完整正規化文字除了那一個明確日期區間外完全相同**、新期間起日晚於舊截止日、截止日仍有效、匹配唯一、續期不超過兩年且終日距查核日不超過三年、原規則存在、與已建檔接續不衝突時，才產生新的規則；不改回饋率或其他條件。條件稍有異動（甚至非相關頁面改版）就需重新人工審查。完成後需重新建立下一次續期的 watch。
4. 候選資料只是候選。即使開啟自動 PR，也一定先做人審；不得自動合併。
5. 舊規則及日期保留。資料 updated 只在核准更新時前進，不是每日掃描日。

### B. 已查到回饋率、上限或其他條件改變

維護者自行依官網確認完整條款，從既有規則複製並修改新的明確條件，新增一個 tools/verified_updates.json 的 updates 物件：
- method: human_reviewed
- approved: true
- card_id: 既有卡 id
- old_rule_sha: 欲接續的舊規則 SHA-256，使用 monitored_rules.fingerprint 計算
- source_url: 信用卡所屬銀行官方白名單網址
- source_sha: 官方正規化頁面的 SHA-256（監測報告給出）
- verified_at: YYYY-MM-DD 人工查證日
- evidence: 有足夠查核資訊的簡要說明（不要整頁複製）
- rule: 完整規則，含 s、e、sl、r、at、pay、lab 及適用的其他欄位

執行 python tools/build_cards.py 重新生成 cards.json。經驗證才會寫出，舊規則不會被覆寫。人工審核必須自行確認證據；程式不能判斷自然語言公告是否真的支持你填的數字。卡片整體 note 如有過時內容也應手動修正 builder。需要新增卡、增加問題、提早終止舊規則、同期間相同適用範圍改動或處理其他結構，請直接人工修正 builder 並另行測試；不要強行繞過 overlay 驗證。

### C. 可選自動 PR（預設關閉）

Settings → Secrets and variables → Actions → Variables，新增 repository variable：
- CARD_PICKER_AUTO_PR = true：有嚴格續期候選才嘗試建立 draft PR。只在 main 的工作流程執行，檢查 main SHA、既有 automation PR、重新生成 cards.json 並與候選檔比較，僅寫入新 automation 分支，不推送 main、不自動合併。需要 repo 允許 Actions 建立 pull request；若組織政策不允許，請維持關閉並手動下載 artifact。
- CARD_PICKER_ISSUE_ALERTS = true：每日一個 Issue 摘要，條件為到期門檻（30／7／1／0 天）、新增公告異動、新失敗、新增無有效規則卡或更新候選。相同日期標題不重複建立；可依 GitHub 通知設定接收通知。公開 repo 的 Issue 也是公開的；不包含個人卡片或消費資料。

請勿啟用 GitHub auto-merge。排程沒有直接部署權限；合併仍由維護者掌控。若目前 main 已有更新，請重新執行監測，勿硬套用候選 JSON。

## 4. 網頁到期提醒

「任務」→ 優惠到期提醒：
- 依持卡／全部卡查看 7 天、30 天、未來一年；包含近 7 日或近 30 日到期歷史。
- 依規則完整內容比較次日是否有相同接續；相關通路或同一回饋分類不等於相同規則。
- 顯示今日無有效規則、次日無有效規則以及尚待查證。首頁／其他頁顯示持卡 7 天內到期或今日無有效規則提示。
- 行事曆匯出：只匯出持卡且未見相同接續的未來一年日期，使用穩定 UID、全天事件及 30／7／1／0 天提醒（已過門檻略過）。匯入 iOS／Google 等行事曆後，仍須由行事曆 App 允許通知；不同客戶端匯入多個提醒的行為可能不同。日曆檔是快照，不會自動同步銀行更新；重新匯入前請處理舊事件。網站未串接 Web Push，因此關閉網站時不會由網站自行推播。
- 監測儀表板讀取同源 monitor-status.json；初始未發布，不顯示虛假的監測時間。每次有草稿更新 PR 時附帶快照；若無資料更新，也可以從 artifact 手動把 monitor-status.json 複製到 repo 根目錄並審核發布。查看最新執行報告可直接點 GitHub Actions。發布前不會自行同步 artifact。
- 持有卡片、付款記錄、回饋估算與偏好仍在本機，不上傳銀行或 Actions。

## 5. 本機測試與執行

在 repository 根目錄：

    python3 -m pip install -r tools/monitor-requirements.txt
    python3 -m unittest discover -s tools/tests -v
    node --test tools/tests/test-expiry.cjs
    python3 tools/build_cards.py
    python3 tools/monitor_benefits.py --inventory --as-of 2026-12-29
    python3 tools/monitor_benefits.py

最後一條需要可連線銀行官方網頁，使用 Asia/Taipei 日期，產物在 monitor-report/，歷史快照在 .monitor-cache/（已忽略 Git 追蹤）。前面的盤點與測試無需外部網路。若希望只讀 PR 且不發 Issue，不設定任何 variables。
