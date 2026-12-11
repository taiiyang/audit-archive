# TTFOR-20261212-collection-02 · 美參議院通過支出法案、避免政府停擺 · 實值鏈式

> 自證一致級（待簽），簽名未落地前，不稱不可偽造級。

> TXT 為驗鏈母本，PDF 僅為呈現層，不參與鏈計算。TXT 與 PDF 不一致時，以 TXT 為準。

## 基本信息

- 包：`TTFOR-20261212-collection-02/`
- 建包：丙午年冬月初四，2026-12-12，廣州海珠
- 口徑：北京時間；F0 只寫可核事實，F1 只寫一層變化
- 狀態：已定稿，待篩
- 篩選日：2026-12-13 明早，或今日，待篩
- 用途：冬月初五合集備選，文件 2
- 來源：Reuters、AP、Forbes、GovExec、WAVY/The Hill，2026-12-11，美參議院通過支出法案、避免政府停擺

## 文件

- [TTFOR-20261212-collection-02.txt](./TTFOR-20261212-collection-02.txt)，母本，TXT 為驗鏈母本
- [TTFOR-20261212-collection-02.pdf](./TTFOR-20261212-collection-02.pdf)，呈現層，不參與鏈計算，PDF 與 TXT 不一致時，以 TXT 為準

## 哈希

- 終鏈，以 TXT 內 `=== 鏈表 ===` 為準：
  `3f2d2df6539325f92fc862c588f06cc340ecc50537e0e23541a11dff17a2e5eb0e0fecb13c73eb5b848ac72867512da8bda680654b488dd0cd2e359de2cd9999`
- 文件級 SHA-512，以 TXT 文件為準：
  `a47376e3169a791c7e8c21d4ea875e4a4decc71d4555f0fc1d11a80880e5076cd61e0bd2d69303d700ccf4d81e6d95eb35b93b7429853becce25b934442bb13b`
- 字節：7785

## 規則

- 7 段，段 0 命題+口徑，段 1-[N]，段 5 結論，段 6 規則，驗鏈在鏈外
- 雙哈希：SHA-512(SHA-512(域標籤+段全文))
- 鏈：第一鏈 = 段 0 雙哈希，後續鏈 = SHA-512(前鏈 + 本段雙哈希)
- 域標籤：`TTFOR-20261212-collection-02-SEGn`
- Merkle 填充：七葉補一葉，不複製末葉
- 雙簽：ML-DSA-65 + SLH-DSA-128s，簽名對象 = 載荷雙哈希 + Merkle 根 + 終鏈
- 簽名未落地前，不稱不可偽造級
