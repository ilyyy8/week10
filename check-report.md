# 實際執行檢查

前置檢查：
```
PASS 七份來源登錄
PASS FM01 來源與適用條件
PASS FM02 來源與適用條件
PASS FM03 來源與適用條件
PASS FM06 來源與適用條件
PASS FM07 來源與適用條件
PASS FM08 來源與適用條件
PASS FM09 來源與適用條件
PASS FV
PASS 年金
PASS 股利折現
PASS CAPM
PASS NPV
PASS IRR
PASS WACC
15/15 passed
```
生成 HTML：
最終檢查：
```
PASS 七份來源登錄
PASS FM01 來源與適用條件
PASS FM02 來源與適用條件
PASS FM03 來源與適用條件
PASS FM06 來源與適用條件
PASS FM07 來源與適用條件
PASS FM08 來源與適用條件
PASS FM09 來源與適用條件
PASS FV
PASS 年金
PASS 股利折現
PASS CAPM
PASS NPV
PASS IRR
PASS WACC
PASS 九頁 HTML
PASS HTML 來源連結
17/17 passed
```
限制：以上為程式數值、結構與連結檢查，非瀏覽器實測或完整語意審查。

## 人工注入錯誤測試（隔離副本，非原始資料失敗）
移除 FM06 常見錯誤欄位後執行前置檢查：
```
PASS 七份來源登錄
PASS FM01 來源與適用條件
PASS FM02 來源與適用條件
PASS FM03 來源與適用條件
FAIL FM06 來源與適用條件
PASS FM07 來源與適用條件
PASS FM08 來源與適用條件
PASS FM09 來源與適用條件
PASS FV
PASS 年金
PASS 股利折現
PASS CAPM
PASS NPV
PASS IRR
PASS WACC
14/15 passed
```
恢復欄位後重跑：
```
PASS 七份來源登錄
PASS FM01 來源與適用條件
PASS FM02 來源與適用條件
PASS FM03 來源與適用條件
PASS FM06 來源與適用條件
PASS FM07 來源與適用條件
PASS FM08 來源與適用條件
PASS FM09 來源與適用條件
PASS FV
PASS 年金
PASS 股利折現
PASS CAPM
PASS NPV
PASS IRR
PASS WACC
15/15 passed
```
退出碼：1 → 0。
