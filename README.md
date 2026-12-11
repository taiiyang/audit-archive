# 審計存證 · audit-archive

> 完整終鏈與時間戳見 Releases：https://github.com/taiiyang/audit-archive/releases

自證一致級（待簽），簽名未落地前，不稱不可偽造級。

TXT 為驗鏈母本，PDF 僅為呈現層，不參與鏈計算。TXT 與 PDF 不一致時，以 TXT 為準。

## 目錄

| 日期 | 主題 | 文件夾 | 載荷字節數 | 終鏈 |
| --- | --- | --- | --- | --- |
| 2026-12-10 | 北上廣深真異動資訊 | 2026-12-10-beishang/ | 7229 | 856e9e11acc04a4a25c486931a28441ff195c40a4b19ab7dbc5de2afa47b1f96986db66f07f59bd125ed92a14d0b8a746cd2bbb4f3f949b353d58ae1ac8097a5 |
| 模板 | 審計存證定稿模板 | template/ | 6156 | 6ff70c63373d1c03a13c7649254d3fe661530fd617c667f26fa36b5bd0e870953398e841913b0634e7fff294af22dce7e4c657b23af44f8c86a9ad69bb11f15b |
| 2026-12-11 | 結論那四票 | 結論那四票/ | 1381 | 159bb06440cb01a9fa463c422665c8d71ab6de16d30538dcdb0087d6ce778e030aafea0ce13b4288ec71264e6befeb49636c3a52f01d1bd185401e5b73b760a2 |
| 2026-12-11 | 忌口清單 | 忌口清單/ | 696 | 7df969c84bd1ed200efbb0b9c90a56c16128b58e343c2be1510ec277ee11845c997ff51f99938f56ee151f8a48c69cd2b19b6bb9fa82387fee0 |
| 2026-12-11 | 威尼斯雙年展英國館 | venice-20261211/ | 7811 | 802220fe41ee3e3ca97edaa5b7b6d145b0cb73ca52d7f478752388ea80a18edcc137726392b9415af181e871eb2dc3dfe4279f6cdec5eded8afc58b866a4a1d4 |
| 2026-12-11 | 倫敦老大師週 · 口味與行情 | london-20261211/ | 6584 | 822e1f5e19f40b035beab892942dc78235ebb7410c1f47dd5b9dc0d75fae9d62024db08fd259bbf7b65f48df0dd31676a401d14301e94c508eca5502dcaaac35 |
| 2026-12-11 | 廣東前11個月外貿 · 實值鏈式 | guangdong-20261211/ | 6245 | 6ab633548f8701304874c99fa64fe36fd98604738bf93c38842e79f393e9c1e9626cd45c73e4c3cefca219374c35f786dd3b4f343f54df25d9a972be23fe2a7f |
| 2026-12-11 | 只收 4 條真信號 · 其餘當噪音 | signal-20261211/ | 3349 | 42767bf2d3400ecd8526ca800a5a5ed16633c2bc8174a32f1decec53e53bea4bc3daab156e64bb2aa0d63a2b26d3e1291c10c69a8aff90aa52ca65aa0a6a274e |
| 2026-12-11 | 廣東入境旅遊 2025 · 實值鏈式 | guangdong-inbound-2025/ | 6031 | 4f68c5629796de97e8707497621c7defd2f061d2bf5c380666606802b0a8607f2cf4bd59e5e23c6a4509fb35c6c393fc669de638da51b4ba3a04a59f7ece99c9 |
| 2026-12-11 | 黃金「無法被黑」 · 實值鏈式 | gold-cyber-2026/ | 6517 | eb47dd4da05e16d182945aeb6b4a18dbbb3b9146dff08bb4a23f49545997e5e7a2f7d7956349f09e38c89bcfde791f9d68c06aeb00180549396d4373fea40e7b |

## 廣東入境旅遊 2025 · 補充

資料夾：`guangdong-inbound-2025/`

載荷：`guangdong-inbound-2025.txt`（UTF-8 無 BOM，LF）
載荷字節數：6031（僅段 0-6，不含鏈表，不含切點行）

載荷雙哈希 SHA-512x2：
144eee604e2b7246fab125be46edf07805d95f42c2d2654f03b69acbc4ee01008f2e272485ff5387b20958da251f9a027d9326f7417129bcbfba05c932efe420

Merkle 根：
261327b34994cee13004dfee10cbcf6b85e9442eb65a27c9e457aa56a83505ea2b89cca43b8db7bf311d58fb557c5de11c6f25f8084a81516d752f9d333dae99

終鏈：
4f68c5629796de97e8707497621c7defd2f061d2bf5c380666606802b0a8607f2cf4bd59e5e23c6a4509fb35c6c393fc669de638da51b4ba3a04a59f7ece99c9

簽名對象 SHA-512：
af7f8c161c7cdbd3b1f198fe1810730258071d34e7e90d3679ba3fd1bc43f0db496e234f06647e0e2e071e87dac49e842c7a85c158cfb06ede8bf94482042d15

README SHA-512：
baccd535ad1e259c5f6a29cac93d8c321b1c259a1bd9dde31d3914ea85d8e669800036558460224f6050be8b6d674bf89de871f62f1a4967cd75cc326f28ff22

Release：`v2026-12-11-gd-inbound-6031`

一句話：「量質齊升」在數字上是「量增 38.2%、質增 11.9%」；而量的七成，來自香港。

## 黃金「無法被黑」 · 補充

資料夾：`gold-cyber-2026/`

載荷：`gold-cyber-2026.txt`（UTF-8 無 BOM，LF）
載荷字節數：6517（僅段 0-6，不含鏈表，不含切點行）

載荷雙哈希 SHA-512x2：
f6e0f875798c426f7c437876f2e363d27c63d6f48add4b848b1d44b33c38115abd03e2669cfacaa294530d216aa73325b2a6d29cd4dd363eb20738e02d5d3f06

Merkle 根：
70969f9ba60e7b5ebe613562aff8315f8d663f85e9e594e4f0042ffe809555c63ea8ace428b98b89aec99f35ae2a584775ba62161b2a8e5409d0d504be6ec54f

終鏈：
eb47dd4da05e16d182945aeb6b4a18dbbb3b9146dff08bb4a23f49545997e5e7a2f7d7956349f09e38c89bcfde791f9d68c06aeb00180549396d4373fea40e7b

簽名對象 SHA-512：
efede97cafa6af719c1ac35c03804f051e919a88646bcabdf4e9e9e318f853fcc208a2f73ab8038a8872796a3d5eb98f045584c11604b49e9c74ce38432f81b9

README SHA-512：
fe1ef4d94407148d89ce8e8c964dd068bb2d14986d658c7dce7068154340290f87149b1cbd922056210b1292eb32eeefeb7f62f94be3537f7afc3aa338a37630

Release：`v2026-12-11-gold-cyber-6517`

一句話：這篇文章用一條自己否定的規則，算出一個 18%，再用「無法被黑」把金屬和帳本混為一談。

## 規則

- 7 段，段 0 命題+口徑，段 1-[N]，段 5 結論，段 6 規則，驗鏈在鏈外
- 域標籤：[DOMAIN]-SEGn，載荷域標籤：[DOMAIN]-FILE
- 雙哈希：SHA-512(SHA-512(域標籤+段全文))
- 鏈：第一鏈 = 段 0 雙哈希，後續鏈 = SHA-512(前鏈 + 本段雙哈希)
- Merkle 填充：七葉補一葉，補葉 = SHA-512(0x00 + 索引 6 之葉)，不複製末葉
- 雙簽：ML-DSA-65 + SLH-DSA-128s，簽名對象 = 載荷雙哈希 + Merkle 根 + 終鏈，三者串接後 SHA-512 再簽
- 時間錨：可信時間戳、兩套公鑰、簽署者身分，四項待填
