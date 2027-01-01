const MP=(...a)=>`<p class="mp"><b>MRI 原理：</b>${a.map(([c,h,n])=>`<a href="../../mri-board/?from=cmr_${c}#${h}">${n}</a>`).join("")}</p>`;
const PAT={lad:["左前降支梗塞","心內膜下或穿壁，分布在前壁與前中隔，符合 LAD 供應範圍。","isch"],rca:["右冠狀動脈梗塞","心內膜下或穿壁，分布在下壁與下中隔，符合 RCA 供應範圍。","isch"],lcx:["左迴旋支梗塞","心內膜下或穿壁，分布在側壁，符合 LCx 供應範圍。","isch"],mid:["中隔中層線狀","心內膜下保留，不符合冠狀動脈範圍。第一個想到擴張型心肌病變（DCM），心肌炎也可以這樣。 [[38016680 29025554]]","non"],epi:["側壁心外膜下","最像急性心肌炎：374 位病人中，41% 是下壁與側壁的心外膜下顯影。 [[29025554]]","non"],rvip:["右心室附著處斑塊","肥厚型心肌病變（HCM）常見，可以是斑塊狀或集中在右心室附著處。 [[30350182]]","non"],fabry:["基底下側壁、心內膜保留","Fabry disease 的典型位置。看 native T1 是否偏低。 [[37125302]]","non"],amy:["瀰漫性心內膜下，血池變暗","Cardiac amyloidosis：血液與心肌同時 null，這叫異常的釓動力學。 [[34957240]]","non"],sarc:["多處斑塊，含中隔與側壁","Cardiac sarcoidosis：常在基底、中隔與側壁，中層或心外膜下，可以多處。 [[40873372]]","non"],ring:["心外膜下環狀（ring-like）","左心室型的 arrhythmogenic cardiomyopathy 會有這種樣子；心肌炎也會，而且預後較差。 [[34533054 41205829]]","non"],none:["沒有 LGE","不代表正常：瀰漫性纖維化要靠 native T1 與 ECV。 [[28992817]]","non"]};
const PAGE={mod:"cmr",ch:[
{g:"檢查前",id:"ind",t:"什麼時候做心臟 MRI",b:[
`<p>心臟 MRI 一次回答四件事：大小與功能、心肌裡有沒有疤或水腫、有沒有缺血、血流量多少。[[x]]</p>`,
{th:["臨床問題","CMR 能回答什麼"],tr:[
["Troponin 上升，冠狀動脈沒有阻塞（MINOCA）","改變 68% 病人的初步診斷；最後 31% 是心肌炎、22% 是梗塞、10% 是 takotsubo [[36889851]]"],
["心衰竭，或原因不明的 troponin 上升","應考慮加做 mapping [[28992817]]"],
["懷疑 HCM，但超音波看不清楚","直接量最大壁厚，看心尖與前側壁 [[30350182 x]]"],
["缺血性心肌病變，要不要打通血管","LGE 占壁厚多少，判斷存活性（viability） [[28591322]]"],
["胸痛，中高度懷疑冠心病","Stress perfusion；以 FFR 為標準，每位病人的敏感度 0.90、特異度 0.85 [[29196090]]"],
["瓣膜逆流，超音波分級不確定","直接量逆流量與逆流比例 [[30448117 27189033]]"],
["鐵沉積","T2* 定量 [[28992817]]"]]},
{v:`<p>申請單只寫「CMR」時，先問清楚要回答哪個問題。協定是跟著問題走的，掃完才發現少一組序列，病人就要重來。[[x]]</p>`}]},
{id:"prep",t:"安全與準備",b:[
MP(["prep","safety","MRI 安全"]),
`<ul><li><b>植入式電子裝置</b>：確認是否 MR-conditional、植入日期與是否有廢棄導線。植入不到 6 週，一般先不掃。 [[32089132]] 掃描前後都要檢查裝置（interrogation），全程監測心律。 [[32089132 38219955]]</li>
<li><b>非 MR-conditional 裝置</b>：用 1.5T。 [[38219955]]</li>
<li><b>腎功能</b>：eGFR 低於 30 的病人，使用 group II 顯影劑後發生腎因性全身纖維化（nephrogenic systemic fibrosis）的是 0／4,931，上限估計 0.07%。需要的檢查不要因此不打。 [[31816007]]</li>
<li><b>Hematocrit</b>：要算 ECV，最好在掃描前抽血，最晚 24 小時內。 [[28992817]]</li>
<li><b>閉氣練習</b>：吐氣閉氣的位置比較一致；撐不住的人改吸氣閉氣。 [[32089132]]</li></ul>`,
`<h3>血管擴張劑壓力檢查的禁忌 [[32089132]]</h3>`,
{c:"32089132",th:["類別","不要做"],tr:[["傳導","第二度第二型或完全房室傳導阻滯；竇性心搏過緩，心跳低於 40"],["血壓","收縮壓低於 90，或高於 220／120 mmHg"],["氣道","正在發作、需要規律使用吸入劑的支氣管收縮疾病"],["過敏","對 adenosine、dipyridamole 或 regadenoson 過敏"]]},
`<p>檢查前 12–24 小時不要碰咖啡、茶、巧克力與 theophylline。 [[32089132]] 急救車與 aminophylline 要在手邊。 [[32089132]]</p>`,
{f:`<p>Adenosine 標準劑量 140 μg/kg/min，打 2–4 分鐘。2–3 分鐘後心跳沒有增加 10 下，或收縮壓沒有下降超過 10 mmHg，可依院內規範加到 210。Regadenoson 是 0.4 mg 單次注射，只需要一條靜脈管路。 [[32089132]]</p>`},
{v:`<p>廢棄導線或心外膜導線：656 位病人做了 929 次掃描，沒有與掃描相關的重大心臟事件，但可能有漏報。 [[38918179]] 這類病人仍要個別評估並取得同意。 [[32089132]]</p>`}]},
{id:"plane",t:"切面怎麼排",b:[
`<ol><li>Axial localizer 上，通過二尖瓣中心與心尖，切出<b>兩腔（2-chamber）</b>。 [[32089132]]</li>
<li>在兩腔上，通過二尖瓣中心與心尖，切出<b>四腔（4-chamber）</b>。 [[32089132]]</li>
<li>用兩腔與四腔，垂直左心室長軸，排<b>短軸（short axis）</b>，從二尖瓣蓋到心尖。 [[32089132]]</li>
<li>在基底短軸上，通過主動脈瓣與二尖瓣中心，切出<b>三腔（3-chamber）</b>。 [[32089132]]</li></ol>`,
{c:"32089132",th:["參數","Short-axis cine 的建議"],tr:[["切厚","6–8 mm，加上間隔總共 10 mm"],["時間解析度","每個時相不超過 45 ms"],["序列","1.5T 用 bSSFP；3T 假影太多時改 spoiled gradient echo"]]},
`<p>最基底那一張最容易漏。第一張要放在房室瓣的位置，寧可多一張，也不要讓基底缺一塊，EF 會跟著錯。[[x]]</p>`,
{f:`<p>懷疑 arrhythmogenic cardiomyopathy 時，另加一組涵蓋右心室與出口的 axial cine，切厚 5–6 mm，再加右心室長軸。 [[32089132]] 右心室量測時，軸狀切面最容易辨認三尖瓣位置，短軸則對下壁最清楚。 [[32160925]]</p>`}]},
{id:"prot",t:"協定：基本款與加點",b:[
MP(["prot","cardiac","心臟 MRI"],["prot","contrast","TR、TE、TI 與影像對比"]),
{th:["順序","序列","回答什麼"],tr:[
["1","定位與 long- and short-axis cine [[32089132]]","大小、功能、室壁運動 [[32089132]]"],
["2","T2WI 或 T2 mapping，pre-contrast [[32089132]]","水腫 [[32160925]]"],
["3","Native T1 mapping，pre-contrast [[28992817]]","瀰漫性病變、鐵、脂肪、類澱粉 [[28992817]]"],
["4","First-pass perfusion，需要時 [[32089132]]","缺血、腫塊血流 [[32160925 34909128]]"],
["5","Early gadolinium enhancement（EGE），打藥後 1–3 分鐘 [[32089132]]","微血管阻塞、血栓 [[32089132 39801632]]"],
["6","Late gadolinium enhancement（LGE），打藥後至少 10 分鐘 [[32089132]]","疤痕、纖維化、浸潤 [[32160925]]"],
["7","Post-contrast T1 mapping，10–30 分鐘 [[28992817]]","ECV [[28992817]]"]]},
`<ul><li>LGE 的顯影劑劑量 0.1–0.2 mmol/kg；perfusion 每次 0.05–0.1 mmol/kg，每秒 3–7 mL。 [[32089132]]</li><li>血流（phase contrast）可以插在打藥後的等待時間做。[[x]]</li></ul>`,
`<h3>依問題加點 [[32089132]]</h3>`,
{c:"32089132",th:["懷疑","除了 cine 與 LGE，還要加"],tr:[["心肌炎","T2WI 或 T2 mapping，加 T1 mapping"],["HCM","三腔 cine 看收縮期前移（systolic anterior motion），出口血流速"],["鐵沉積","T2*，打藥前做"],["縮窄性心包膜炎","深呼吸時的 real-time cine"],["缺血","Stress perfusion"],["Sarcoidosis","T2 mapping 與 T1 mapping"]]},
{f:`<p>Mapping 的切面也要選。類澱粉加四腔，看心底到心尖的變化；Fabry 加三腔，看基底下側壁。 [[28992817]]</p>`},
{v:`<p>病人閉氣撐不久時，先做最能改變處置的序列。一般順序是四腔與短軸 cine、LGE，再來才是 mapping 與血流。[[x]]</p>`}]},
{id:"art",t:"先檢查影像品質",b:[
MP(["art","artifact","假影與改善方法"],["art","cardiac","心臟 MRI"]),
{th:["問題","怎麼發現","怎麼辦"],tr:[
["bSSFP 黑色條紋（banding）","心臟旁或心肌上的暗帶，3T 更明顯","重新 shim、縮短 TR、調頻率；不行就改 gradient echo [[32089132]]"],
["心律不整","收縮末期糊掉；收縮末期容積會高估、EF 低估 [[32160925]]","Real-time cine；在報告註明 [[32160925 39745866]]"],
["閉氣不好","鬼影沿相位方向出現 [[23697969]]","單張快照（single-shot）LGE，或導航自由呼吸 [[32089132]]"],
["TI 太短","正常心肌中央灰、邊緣黑，像蝕刻；疤痕會被低估 [[32160925]]","把 TI 加長，或用 PSIR [[32160925]]"],
["裝置造成的假亮區","LGE 出現很亮、不合解剖的區域，靠近電池側","改用 wideband LGE；cine 改 gradient echo [[39745866 38219955]]"],
["Perfusion dark rim","心內膜下一圈細黑線，很早出現又很快消失","見〈stress perfusion〉 [[32160925]]"]]},
{lab:"ti"},
{v:`<p>LGE 有疑問時，用兩個方法確認：換一個垂直切面，或同一切面把讀出方向對調。真的疤痕兩張都在。 [[32160925]]</p>`}]},
{g:"判讀",id:"flow",t:"判讀順序",b:[
`<ol><li><b>臨床</b>：症狀、心電圖、troponin、冠狀動脈結果、家族史。[[x]]</li><li><b>Cine</b>：先整體看動態，再量數字。[[x]]</li><li><b>壁厚與室壁運動</b>：對照 17 節。[[x]]</li><li><b>T2 與 mapping</b>：有沒有水腫，是局部還是瀰漫。[[x]]</li><li><b>Perfusion</b>：和 LGE 並排看。 [[32160925]]</li><li><b>LGE</b>：在哪一層、哪一節、合不合血管範圍。[[x]]</li><li><b>瓣膜、心包膜、主動脈、心臟以外</b>：肺、縱膈、肝。[[x]]</li><li><b>結論</b>：一句話回答臨床問題。[[x]]</li></ol>`,
{f:`<p>同一個位置的 cine、T2WI、LGE 連動並排，是最省時間的看法。軟體應能同時顯示長短軸，並和前次同一位置比較。 [[32160925]]</p>`}]},
{id:"func",t:"大小與功能：怎麼圈才對",b:[
`<ul><li><b>舒張末期（end-diastole）</b>選左心室血池最大的時相，<b>收縮末期（end-systole）</b>選最小的；整組短軸用同一個時相。 [[32160925]]</li>
<li><b>基底</b>：收縮時二尖瓣往心尖下降，基底那一兩張在收縮期可能只剩左心房，不能算進心室。 [[32160925]]</li>
<li><b>乳突肌（papillary muscle）</b>：算進心肌或血池都可以，但參考值要用同一種圈法。 [[32160925]]</li>
<li><b>對帳</b>：沒有分流與逆流時，左右心室的每搏輸出量（stroke volume）應該幾乎相同。差很多就回去檢查圈選。 [[32160925]]</li></ul>`,
`<h3>成人參考範圍 [[39914499]]</h3>`,
{c:"39914499",th:["指標","男性","女性"],tr:[["LVEDV／BSA（mL/m²）","49–102","46–90"],["LVESV／BSA（mL/m²）","11–44","11–36"],["LVEF（%）","51–77","54–79"],["LV mass／BSA（g/m²）","39–72","33–56"],["RVEDV／BSA（mL/m²）","47–116","44–99"],["RVEF（%）","44–72","47–75"]]},
`<p class="sm">bSSFP cine，乳突肌算在血池。SCMR 2025 年更新的合併範圍。年齡與族群另有分表，請看原文，全文免費。 [[39914499]]</p>`,
{f:`<p>最大壁厚要垂直心壁量。心尖在短軸上是斜切，會量得太厚，要改用長軸。 [[32160925]]</p>`},
{v:`<p>追蹤 EF 時，先確認兩次的圈法、基底處理與乳突肌算法相同，再說「下降」。自動圈選一定要逐張看過。 [[32160925 x]]</p>`}]},
{id:"seg",t:"17 節與血管範圍",b:[
`<p>基底 6 節、中段 6 節、心尖 4 節，再加上心尖頂。[[W_seg]] 短軸上，中隔在左、側壁在右。[[x]]</p>`,
{lab:"seg"},
`<p>血管範圍是平均值，不是定律。一份 252 人的研究把核醫灌流缺損和 CT 冠狀動脈疊在一起，整體有 25% 的異常節段要改歸別條血管；第 12 節高達 70%、第 16 節 67%，多數改成 LAD。 [[26992419]]</p>`,
{v:`<p>報告寫「第 11、12 節」加上「側壁」，血管用「符合 LCx 範圍」，不要直接寫「LCx 病變」。[[x]]</p>`}]},
{id:"lge",t:"LGE：先看在哪一層",b:[
`<p>第一個問題永遠是：<b>心內膜下有沒有被侵犯？</b>缺血性疤痕從心內膜下開始，而且符合一條冠狀動脈的範圍。非缺血性通常避開心內膜下，在中層或心外膜下。 [[32160925]]</p>`,
{lab:"lge"},
{th:["位置","想到什麼"],tr:[
["心內膜下或穿壁，符合血管","梗塞 [[32160925]]"],
["中隔中層","DCM；心肌炎 [[38016680 29025554]]"],
["下側壁心外膜下","心肌炎 [[29025554]]；sarcoidosis [[40873372]]"],
["右心室附著處","HCM [[30350182]]"],
["基底下側壁，心內膜保留","Fabry disease [[37125302]]"],
["瀰漫性心內膜下，血池變暗","Amyloidosis [[34957240]]"]]},
{f:`<ul><li>整圈心內膜下都亮，要當成非冠狀動脈型來想，例如類澱粉。 [[32160925 34957240]]</li><li>血池太亮會蓋住薄薄的心內膜下疤痕，dark-blood LGE 可以分開。 [[34289866]]</li><li>長 TI（1.5T 約 550 ms，3T 約 850 ms）用來分辨血栓或無再流區和存活心肌。 [[32089132]]</li></ul>`},
{v:`<p>LGE 的量和預後有關，而且不太分疾病：95 篇研究合併後，每增加 1% 心肌，危險性心室心律不整的風險比是 1.04。 [[39515615]] 用哪種方法定量沒有共識，梗塞可以從 5 個標準差開始。 [[32160925]]</p>`}]},
{id:"map",t:"T1、T2、ECV 與 T2*",b:[
MP(["map","relax","T1 與 T2 弛緩"],["map","echo","T2* 與 spin echo"]),
`<p>Mapping 直接給數字，可以看到 LGE 看不到的瀰漫性病變，因為 LGE 需要正常心肌來對照。 [[28992817 34957240]]</p>`,
{lab:"map"},
{c:"28992817",th:["指標","下降","上升"],tr:[["Native T1","鐵、脂肪、Fabry、出血","水腫、壞死、類澱粉（明顯）；瀰漫性纖維化（輕度）"],["ECV","運動員心臟","類澱粉、壞死、疤痕（明顯）；瀰漫性纖維化（輕度）"],["T2","鐵、出血","水腫、急性發炎"],["T2*","鐵、出血","—"]]},
`<h3>T2* 分級，只用 1.5T [[28992817]]</h3>`,
{c:"28992817",th:["T2*","心臟鐵沉積風險"],tr:[["＞20 ms","低"],["10–20 ms","中"],["＜10 ms","高"]]},
`<ul><li>ROI 放在中段短軸的中隔，避開血池；不要小於 20 個像素。 [[28992817]]</li><li>正常值要用自己醫院、同一台機器、同一個序列的。沒有本地參考值，native T1 與 T2 不要寫進臨床報告。 [[28992817]]</li></ul>`,
{f:`<p>ECV 比 native T1 不受磁場強度與序列影響，可以引用同機型、同序列的文獻值。 [[28992817]]</p><p>T2* 的 ROI 畫在中隔全層。嚴重鐵沉積時，後段回波掉到雜訊以下，曲線變平，T2* 會算錯，要把後段刪掉再擬合。 [[32160925]]</p>`},
{v:`<p>報告寫三樣：絕對值、正常範圍，以及偏離幾個標準差。再用一句話說是輕度、中度或重度。 [[28992817]]</p>`}]},
{id:"perf",t:"Stress perfusion：真的缺血還是假影",b:[
`<p>Perfusion 和 LGE 並排看。stress phase 有缺損、LGE 沒有疤，就是可逆的缺血。疤痕要看 LGE，不要用 perfusion 判斷。 [[32160925]]</p>`,
{lab:"perf"},
{c:"32160925",th:["比較項目","真的缺損","黑邊假影（dark rim）"],tr:[["出現時間","顯影劑到達心肌時","顯影劑到達左心室血池時，更早"],["持續","超過心肌最亮的時候，好幾下心跳","很短，心肌最亮之前就消失"],["寬度","超過兩個像素","約一個像素"],["方向","跟著血管範圍","多在相位方向"],["訊號","上升得慢","比打藥前還暗"]]},
{f:`<ul><li>先確認藥有效：心跳、血壓與症狀；脾臟變暗（splenic switch-off）也可以參考。 [[32160925]]</li><li>整圈心內膜下缺損、不分血管，合併左心室肥厚，傾向微血管疾病。和多條血管病變有時分不開。 [[32160925]]</li></ul>`},
{v:`<p>MR-INFORM 試驗：中高風險的胸痛病人，用壓力 CMR 引導和用心導管加 FFR 引導，一年事件率相當（3.6% 與 3.7%），而 CMR 組較少做血管重建（36% 對 45%）。 [[34649703]] 陰性結果的心肌梗塞與心臟死亡陰性預測值是 98.1%，平均追蹤 25 個月。 [[34649703]]</p>`}]},
{id:"pc",t:"血流與瓣膜逆流",b:[
MP(["pc","flow","血流與血管攝影"]),
`<p>切面要在血管正中央、垂直血流。速度上限（velocity encoding，VENC）設在「不會翻轉的最低值」。 [[32089132]]</p>`,
{lab:"flow"},
`<h3>二尖瓣逆流：用減的 [[32160925]]</h3><p>左心室每搏輸出量，減去主動脈的前向血流，就是二尖瓣逆流量。 [[32160925]]</p>`,
{lab:"vol"},
{th:["逆流","CMR 的分界","來源研究"],tr:[
["二尖瓣","逆流量 ＞55 mL 的人，5 年內免於手術的只有 21%；≤55 mL 是 91%。逆流比例以 40% 分界，結果類似 [[27189033]]","109 位無症狀病人 [[27189033]]"],
["主動脈","逆流比例：輕度 ＜21%、中度 22–41%、重度 ＞42% [[32306157]]","73 位病人，以超音波為準 [[32306157]]"],
["主動脈","降主動脈全舒張期逆流：超音波判定重度的人，34.1% 沒有 [[30448117]]","232 位病人 [[30448117]]"]]},
{f:`<ul><li>主動脈很寬時，逆流量可能不準；改用主動脈前向血流減肺動脈淨血流。 [[32160925]]</li><li>血管直徑至少要有 8 個像素，一個心動週期至少 11–16 個時相。 [[32160925]]</li><li>Qp／Qs 用肺動脈與主動脈的每搏血流相除。 [[32160925]]</li></ul>`},
{v:`<p>換一種算法，分級就可能改變。29 位開刀的重度二尖瓣逆流病人，用標準減法有 76% 的逆流比例達到 50%，用左右心室相減只有 32%。報告要寫用哪一種方法。 [[26001380]]</p>`}]},
{g:"疾病",id:"cad",t:"梗塞與存活性",b:[
`<p>問兩件事：疤痕占壁厚多少，以及是新的還是舊的。[[x]]</p>`,
{th:["徵象","意義"],tr:[
["LGE 占該節 ＜50%","視為存活，打通血管後可能恢復 [[28591322]]"],
["LGE 占該節 ≥50%","視為不存活 [[28591322]]"],
["疤痕中央有黑區","微血管阻塞（microvascular obstruction，MVO）；急性、嚴重、預後較差 [[28591322]]"],
["同一範圍 T2WI 亮","水腫，支持急性 [[32160925]]"],
["心壁變薄，沒有水腫","支持陳舊 [[x]]"]]},
`<p>算梗塞大小時，中央的黑區也要算進去。 [[32160925]]</p><p>左心室血栓（LV thrombus）：CMR 比超音波敏感。 [[36106537]] 在長 TI 影像上，血栓是黑的。 [[32089132]]</p>`,
{f:`<p>不會動的心肌不一定死了。頓抑（stunned）與冬眠（hibernating）心肌都是還活著，只是不收縮。 [[28591322]]</p>`},
{v:`<p>MINOCA 的 CMR 越早做越好，因為水腫會消退，晚做只剩「正常」或一小塊說不清的疤。[[x]]</p>`}]},
{id:"myo",t:"心肌炎",b:[
`<p>2018 年更新的 Lake Louise criteria：<b>一個 T2 指標加一個 T1 指標</b>。兩個都有，證據最強；只有一個，在合適的臨床情境下仍可支持。 [[30545455]]</p>`,
{c:"30545455",th:["類別","任一項陽性即可"],tr:[["T2 指標：水腫","T2 值上升（整體或局部），或 T2WI 訊號變亮"],["T1 指標：心肌損傷","Native T1 上升、ECV 上升，或非缺血型 LGE"]]},
{c:"40462222",th:["單一指標","敏感度","特異度"],tr:[["Native T1","83%","86%"],["T2 mapping","81%","86%"],["ECV","71%","81%"]]},
{f:`<p>LGE 位置和預後有關。下壁與側壁心外膜下最常見（41%）；前中隔中層占 36%，預後較差，勝算比 2.73。 [[29025554]]</p>`},
{v:`<p>病情穩定、符合新版標準的病人，預後主要看傳統的 T2-STIR 水腫加 LGE。需要靠 mapping 才符合標準的人，中位追蹤 57 個月沒有人發生心臟事件。 [[41205829]]</p><p>完全正常的 CMR，每年主要事件率約 0.8%。 [[29025553]]</p>`}]},
{id:"hcm",t:"肥厚型心肌病變（HCM）",b:[
`<p>成人：任何一節壁厚 ≥15 mm，而且不能用高血壓或瓣膜狹窄解釋。 [[30350182]]</p>`,
`<ul><li><b>型態</b>：不對稱中隔最多；心尖型占 5–25%，左心室腔像黑桃（spade-like）。 [[30350182]]</li><li><b>LGE</b>：斑塊狀，或在右心室附著處，不符合冠狀動脈。 [[30350182]]</li><li><b>心尖瘤（apical aneurysm）</b>：中段肥厚的病人要特別找，瘤壁會有 LGE。 [[30350182]]</li><li><b>出口阻塞</b>：三腔看二尖瓣前葉收縮期前移與亂流。 [[32089132]]</li></ul>`,
{th:["壁厚 13–15 mm 的灰色地帶","偏 HCM","偏運動員心臟"],tr:[["Strain","可輕度下降 [[34066957]]","正常 [[34066957]]"],["ECV","較高 [[34066957]]","較低 [[34066957 28992817]]"],["家族史或致病基因","有 [[30350182]]","沒有 [[x]]"]]},
{f:`<p>心肌隱窩（crypt）是垂直心內膜的 V 形縫，深度超過一半，收縮時關閉，多在基底下壁與下中隔。有家族史時要留意，但健康人也會有。 [[30350182]]</p>`},
{v:`<p>LGE 占左心室重量 ≥10%（6 個標準差法）是預測猝死的最佳切點，敏感度 0.73、特異度 0.67。用來輔助，不能單獨決定裝不裝去顫器。 [[37632503]]</p>`}]},
{id:"dcm",t:"擴張型與心律不整性心肌病變",b:[
`<p><b>DCM</b>：60–90% 沒有 LGE；有的話，最常是中層，占 10–35%。 [[38016680]] 有 LGE 的人，心律不整事件的風險比 5.12，全因死亡 2.14。 [[38058605]]</p>`,
`<p><b>右心室型心律不整性心肌病變（arrhythmogenic right ventricular cardiomyopathy，ARVC）</b>的主要影像條件，兩項都要有： [[25191878]]</p>`,
{c:"25191878",th:["條件","內容"],tr:[["局部室壁運動","右心室局部不動、反向運動，或收縮不同步"],["加上其中一項","RVEDV／BSA 男性 ≥110、女性 ≥100 mL/m²；或 RVEF ≤40%"]]},
`<p>異常要在三尖瓣下方找。調節束（moderator band）附近到心尖的右心室，正常人收縮就很不一致。 [[25191878]]</p>`,
{f:`<p>不要誤判成 ARVC 的正常變異：漏斗胸、調節束附著處的外側膨出，以及左右心尖分開的蝴蝶狀心尖（butterfly apex）。 [[25191878]]</p>`},
{v:`<p>這個病也會侵犯左心室，甚至以左心室為主。2020 年 Padua criteria 與 2024 年歐洲工作小組的版本，都把 CMR 的疤痕納入標準。 [[32561223 37844667]] 左心室典型是心外膜下、可以成環狀的 LGE。 [[34533054]]</p>`}]},
{id:"infil",t:"浸潤與代謝：類澱粉、Fabry、sarcoid、鐵",b:[
{th:["疾病","形態","LGE","Mapping"],tr:[
["Amyloidosis","壁厚 ＞12 mm，心尖 strain 保留 [[34957240]]","瀰漫性心內膜下或穿壁；血池暗 [[34957240]]","Native T1 與 ECV 明顯上升 [[34957240]]"],
["Fabry disease","早期沒有肥厚，之後向心性變厚 [[37125302 x]]","基底下側壁，心內膜保留 [[37125302]]","Native T1 <b>下降</b>；晚期會假性正常 [[37125302]]"],
["Sarcoidosis","局部變薄或變厚 [[x]]","多處，基底、側壁與中隔 [[40873372]]","活動期 T2 上升 [[40873372]]"],
["鐵沉積","早期正常 [[x]]","通常不用打藥 [[32089132 x]]","T2* ＜20 ms，T1 也下降 [[28992817]]"]]},
`<p>血池和心肌怎麼調 TI 都同時變黑，先想類澱粉，再懷疑技術。 [[34957240 x]]</p>`,
{f:`<p>只靠 CMR 不容易分辨 AL 與 ATTR。[[x]] 骨掃描示蹤劑（99mTc bone-avid tracer）對 ATTR 有幫助，但要先驗血清與尿液，排除單株蛋白。 [[36537896]]</p>`},
{v:`<p>懷疑 cardiac sarcoidosis 時，CMR 高風險型態的病人，5 年心室心律不整事件是 24.0%，低風險型態只有 0.7%。 [[40400457]] CMR 看疤，FDG PET 看發炎，兩個互補。 [[40873372]]</p>`}]},
{id:"peri",t:"心包膜",b:[
{th:["問題","看什麼"],tr:[["急性發炎","T2-STIR 亮，加上心包膜 LGE [[39111992]]"],["變厚","＞3 mm [[39111992]]"],["縮窄（constriction）","深吸氣時，中隔在舒張早期往左推 [[16228208]]"],["鈣化","CT 比 MRI 清楚 [[30927107]]"]]},
`<p>Real-time cine 要請病人深呼吸。縮窄性心包膜炎 18 人，全部都有中隔變平或反折；限制型心肌病變 15 人，沒有人有。 [[16228208]]</p>`,
{f:`<p>心包膜不厚，不能排除縮窄：手術證實的病人中，有 18% 厚度正常。 [[39111992]]</p>`},
{v:`<p>縮窄合併明顯的心包膜 LGE，代表還在發炎，可能是可逆的。先通知臨床評估消炎治療，不要直接寫「建議手術」。 [[39111992 x]]</p><p>追蹤時，T2 先恢復，LGE 最後才消失。 [[39111992]]</p>`}]},
{id:"mass",t:"腫塊、血栓與假腫塊",b:[
`<p>先排除假腫塊，再排除血栓，最後才討論腫瘤。[[x]]</p>`,
{c:"34909128",th:["病灶","典型位置","T1WI／T2WI","顯影"],tr:[
["血栓","貼著心壁或腔內","隨時間改變；慢性都偏低","EGE 與 perfusion 都沒有"],
["Myxoma","左心房，附著在心房中隔","T2WI 高，不均勻","不均勻"],
["Papillary fibroelastoma","主動脈瓣與二尖瓣","和心肌相近","很小，常看不清楚"],
["Lipoma","心房中隔、心外膜","T1WI、T2WI 都高，fat suppression 後變暗","沒有"],
["Fibroma","心室壁內","T2WI 低","Perfusion 輕微"],
["Angiosarcoma","右心房，靠近房室溝","不均勻","強而不均勻"]]},
`<p>懷疑惡性的徵象：大於 5 cm、多葉、基底寬、邊緣不規則或浸潤。 [[39801632]]</p>`,
{c:"34909128",th:["假腫塊","位置"],tr:[["界嵴（crista terminalis）","右心房後外側壁"],["Coumadin ridge","左心耳與左上肺靜脈之間"],["心房中隔脂肪肥厚（lipomatous hypertrophy）","啞鈴狀，避開卵圓窩"]]},
{f:`<p>腫塊的協定：T1WI 與 T2WI 各做有無 fat suppression、first-pass perfusion、EGE、LGE。EGE 在打藥後 1–3 分鐘，TI 設在 500–550 ms（1.5T）或 850–900 ms（3T），讓血栓變黑。 [[39801632]]</p>`}]},
{g:"報告與練習",id:"mimic",t:"常見陷阱",b:[
{th:["看到","可能是","怎麼確認"],tr:[
["基底中隔一條細亮線","穿隔血管或右心室側的血液","換垂直切面 [[32160925 x]]"],
["PSIR 以外的影像，暗處反而亮","TI 太短，負訊號翻成正的","看 PSIR [[32160925]]"],
["心內膜下亮，但邊緣模糊","緩慢血流（T2-STIR）或血池","看 cine 與 dark-blood [[32160925 34289866]]"],
["心尖壁很厚","短軸斜切","改看長軸 [[32160925]]"],
["EF 突然掉很多","基底少算一張，或心律不整","核對左右心室每搏輸出量 [[32160925 x]]"],
["肋膜積液旁的亮影疊在心臟上","長 T1 液體的鬼影","對調相位方向 [[32160925 x]]"],
["心肌小樑很多","Hypertrabeculation 是一種表現，不是診斷；健康人也會有","看功能、LGE 與家族史 [[34265334 x]]"]]}]},
{id:"rep",t:"報告範本",b:[
`<div class="rep" lang="en">Example (fictional values; replace with your local reference ranges) [[x]]

CLINICAL: Chest pain, elevated troponin, non-obstructed coronary arteries.

TECHNIQUE: 1.5T. Cine, T2-STIR, native T1 and T2 mapping, and LGE (PSIR, 12 min after 0.15 mmol/kg of gadolinium contrast). Good image quality.

FINDINGS:
LV: EDV 84 mL/m², ESV 36 mL/m², EF 57%, mass 58 g/m². Maximal wall thickness 10 mm. Mild hypokinesis of the mid inferolateral wall.
RV: EDV 80 mL/m², EF 55%.
T2: Increased signal in the basal to mid inferolateral wall. T2 58 ms (local normal 45–53).
Native T1: 1,090 ms in the same region (local normal 950–1,050).
LGE: Subepicardial, basal to mid inferolateral wall (segments 5 and 11), sparing the subendocardium. No microvascular obstruction.
Valves and pericardium: No significant regurgitation. Trace pericardial effusion. No pericardial enhancement.
Thrombus: None.
Extracardiac: No significant finding.

IMPRESSION:
1. Acute myocarditis (both T2-based and T1-based criteria are met).
2. Preserved LVEF (57%). No evidence of myocardial infarction.</div>`,
{v:`<p>Impression 第一行寫診斷，第二行寫會改變處置的數字：EF、LGE 有沒有、量多少、有沒有血栓。[[x]]</p>`}]},
{id:"quiz",t:"案例練習",b:[`<p>影像是電腦模擬的示意圖，都是中段短軸，中隔在左、側壁在右。<span id="score"></span></p>`,{quiz:[
{h:"24 歲，感冒後胸痛",s:"Troponin 上升，冠狀動脈正常。最可能？",im:[{fn:"lge",c:"LGE",pat:"epi",seed:4},{fn:"t2",c:"T2WI",pat:"epi",edema:true,seed:4}],o:["急性梗塞","急性心肌炎","HCM","類澱粉"],a:1,x:"側壁心外膜下 LGE，避開心內膜下，同一處有水腫。T1 與 T2 指標都符合。 [[30545455 29025554]]"},
{h:"63 歲，前壁心肌梗塞後第 4 天",s:"亮區中間有一塊黑。這是什麼？",im:[{fn:"lge",c:"LGE",pat:"lad",tm:.95,mvo:true,seed:7}],o:["存活心肌","微血管阻塞，要算進梗塞大小","TI 設錯","血栓"],a:1,x:"急性梗塞核心的無再流區，代表嚴重損傷、預後較差。量梗塞時要包含進去。 [[28591322 32160925]]"},
{h:"70 歲，心衰竭、壁厚 16 mm",s:"技術員說 TI 怎麼調都怪，血池一直是黑的。",im:[{fn:"cine",c:"Cine",wall:30,rad:34,seed:9},{fn:"lge",c:"LGE",pat:"amy",wall:30,rad:34,seed:9}],o:["重打一次顯影劑","Cardiac amyloidosis，量 native T1 與 ECV","HCM","縮窄性心包膜炎"],a:1,x:"瀰漫性心內膜下顯影加上血池變暗，是類澱粉的典型。下一步用 mapping 支持，並請臨床驗單株蛋白。 [[34957240 36537896]]"},
{h:"45 歲男性，壁厚 15 mm，蛋白尿",s:"Native T1 比本地正常值低 3 個標準差，T2* 32 ms。",im:[{fn:"lge",c:"LGE",pat:"fabry",wall:27,rad:36,seed:12},{fn:"map",c:"Native T1 map（藍＝低）",dv:-.3,wall:27,rad:36,seed:12}],o:["鐵沉積","Fabry disease","心肌炎","高血壓性心臟病"],a:1,x:"肥厚但 T1 下降，T2* 正常排除鐵沉積；LGE 在基底下側壁、心內膜保留。 [[37125302 28992817]]"},
{h:"58 歲，stress perfusion",s:"左為 stress phase，右為 LGE。怎麼解讀？",im:[{fn:"perf",c:"Stress phase，心肌剛亮",kind:"ischemia",phase:"stress",t:21,seed:6},{fn:"lge",c:"LGE",pat:"none",seed:6}],o:["RCA 範圍可逆性缺血","RCA 陳舊性梗塞","黑邊假影","正常"],a:0,x:"下壁心內膜下缺損，寬、持續到心肌變亮，LGE 沒有疤痕，所以是可逆的。 [[32160925]]"},
{h:"同樣是 stress perfusion",s:"黑線只有一個像素寬，血池最亮時出現，幾下心跳後就不見了，rest phase 也有。",im:[{fn:"perf",c:"血池剛亮",kind:"rim",phase:"stress",t:13,seed:6},{fn:"perf",c:"幾下心跳後",kind:"rim",phase:"stress",t:24,seed:6}],o:["三條血管病變","黑邊假影（dark rim）","微血管阻塞","心內膜下梗塞"],a:1,x:"太早、太細、太短，而且在相位方向的兩側。真的缺損會持續到心肌最亮之後。 [[32160925]]"},
{h:"52 歲，二尖瓣逆流",s:"LVSV 120 mL，主動脈前向血流 58 mL。逆流量與比例？",o:["58 mL，48%","62 mL，52%","62 mL，48%","178 mL，67%"],a:1,x:"120 − 58 = 62 mL；62 ÷ 120 = 52%。超過 55 mL 與 40%，屬於後來多半需要手術的一群。 [[32160925 27189033]]"},
{h:"35 歲，DCM，EF 30%",s:"這個 LGE 分布代表什麼？",im:[{fn:"lge",c:"LGE",pat:"mid",rad:54,wall:14,seed:15}],o:["LAD 梗塞","中隔中層纖維化，預後較差","正常的右心室附著處","類澱粉"],a:1,x:"心室擴大，中隔中層線狀顯影，心內膜下保留。DCM 有 LGE 的人，心律不整與死亡風險都較高。 [[38016680 38058605]]"}]}]}
],
labs:{
ti:{t:"調 TI：讓正常心肌變黑",d:"拉動 TI，比較一般影像與 PSIR。側壁有一塊疤，左心室裡有一個血栓。",view:`<div class="im"><figure><canvas data-c="m"></canvas><figcaption>一般影像（magnitude）</figcaption></figure><figure><canvas data-c="p"></canvas><figcaption>PSIR</figcaption></figure></div><div data-c="g"></div><div class="cap">灰＝正常心肌，紅＝疤痕，藍＝血液，紫＝血栓。直線是目前的 TI。</div>`,ct:u=>u.rng("ti","Inversion time（TI）",150,620,10,220),pre:[["太短",{ti:220}],["剛好",{ti:330}],["長 TI，找血栓",{ti:560}]],fmt:{ti:v=>v+" ms"},refs:["32160925","32089132"],
 run(el,s){const o={pat:"lcx",tm:.6,clot:true,ti:s.ti,seed:3};SIM.lge(el.querySelector("[data-c=m]"),o);SIM.lge(el.querySelector("[data-c=p]"),{...o,psir:true});el.querySelector("[data-c=g]").innerHTML=SIM.irSVG(s.ti,["m","s","b","c"]);
 return{out:(s.ti<290?"<b class='big bad'>TI 太短</b>正常心肌還是負的，一般影像把它翻成亮的，疤痕反而不明顯。PSIR 保留正負號，仍然看得出來。":s.ti<=370?"<b class='big ok'>正常心肌變黑</b>疤痕最明顯。寧可稍長，也不要太短。":s.ti<520?"正常心肌變灰，疤痕對比下降。":"<b class='big'>長 TI：血栓變黑</b>其他組織都灰白，只剩血栓是黑的。")+" [[32160925 32089132]] 圖中的 T1 是教學設定值。[[x]]"}}},
seg:{t:"牛眼圖：點選血管",d:"最外圈是基底，中心是心尖頂。",view:`<div data-c="b"></div>`,ct:u=>u.sel("v","血管",[["lad","左前降支（LAD）"],["rca","右冠狀動脈（RCA）"],["lcx","左迴旋支（LCx）"]],"lad"),refs:["35187130","26992419"],
 run(el,s){const S={lad:[1,2,7,8,13,14,17],rca:[3,4,9,10,15],lcx:[5,6,11,12,16]}[s.v];el.querySelector("[data-c=b]").innerHTML=SIM.bull(S);return{out:`<b class="big">第 ${S.join("、")} 節</b>${{lad:"前壁、前中隔與心尖頂。",rca:"下壁與下中隔，以及心尖下壁。",lcx:"側壁。這一區個人差異最大，第 12 與 16 節常由 LAD 供應。"}[s.v]} [[35187130${s.v==="lcx"?" 26992419 25201553":""}]]`}}},
lge:{t:"LGE 分布",d:"選一種分布，先自己說出診斷，再看下面。",view:`<div class="im"><figure><canvas data-c="l"></canvas><figcaption>LGE</figcaption></figure><figure><canvas data-c="t"></canvas><figcaption>T2WI</figcaption></figure></div>`,ct:u=>u.sel("pat","分布",[["lad","LAD 梗塞"],["rca","RCA 梗塞"],["lcx","LCx 梗塞"],["mid","中隔中層"],["epi","側壁心外膜下"],["rvip","右心室附著處"],["fabry","基底下側壁"],["amy","瀰漫性心內膜下"],["sarc","多處斑塊"],["ring","心外膜下環狀"],["none","沒有"]],"rca")+u.rng("tm","疤痕占壁厚（只影響梗塞）",.2,1,.05,.4)+u.chk("mvo","中央微血管阻塞（急性大範圍梗塞）",false)+u.chk("edema","水腫（急性）",false),fmt:{tm:v=>Math.round(v*100)+"%"},refs:["32160925","38016680","29025554","30350182","37125302","34957240","40873372","34533054","41205829"],
 run(el,s){const o={...s,seed:11,...({rvip:{asym:16},amy:{wall:29,rad:35},fabry:{wall:27,rad:36},mid:{rad:52,wall:15}}[s.pat]||{})};SIM.lge(el.querySelector("[data-c=l]"),o);SIM.t2(el.querySelector("[data-c=t]"),o);const p=PAT[s.pat],i=p[2]==="isch";
 return{out:`<b class="big ${i?"bad":""}">${p[0]}</b>${p[1]}${i?` 疤痕占 ${Math.round(s.tm*100)}%，${s.tm>=.5?"視為不存活":"視為存活"}。 [[32160925 28591322]]`:""}${i&&s.mvo&&s.tm>=.5?" 中央黑區是微血管阻塞，算梗塞大小時要包含。 [[32160925]]":""}${s.edema&&s.pat!=="none"?" 有水腫，支持急性。 [[32160925]]":""}`}}},
map:{t:"Mapping 組合",d:"用偏離本地正常值幾個標準差來想，不要背絕對值。",view:`<div class="im"><figure><canvas data-c="a"></canvas><figcaption>Native T1 map</figcaption></figure><figure><canvas data-c="b"></canvas><figcaption>T2 map</figcaption></figure></div><div class="cap">藍＝低，綠＝正常，黃紅＝高。</div>`,pre:[["Amyloid",{t1:5,ecv:"vh",t2:1,ts:35}],["Fabry",{t1:-3,ecv:"n",t2:0,ts:35}],["鐵",{t1:-4,ecv:"n",t2:-3,ts:9}],["急性發炎",{t1:3.5,ecv:"h",t2:4,ts:35}],["瀰漫性纖維化",{t1:2.5,ecv:"h",t2:0,ts:35}]],
 ct:u=>u.rng("t1","Native T1（標準差）",-5,6,.5,5)+u.rng("t2","T2（標準差）",-4,6,.5,1)+u.sel("ecv","ECV",[["n","正常"],["h","輕中度上升"],["vh","明顯上升"]],"vh")+u.rng("ts","T2*（1.5T）",4,40,1,35),fmt:{t1:v=>(v>0?"+":"")+v,t2:v=>(v>0?"+":"")+v,ts:v=>v+" ms"},refs:["28992817","37125302","34957240"],
 run(el,s){const th=s.ecv==="vh"?{wall:28,rad:36}:{};SIM.map(el.querySelector("[data-c=a]"),{dv:s.t1*.085,seed:6,...th});SIM.map(el.querySelector("[data-c=b]"),{dv:s.t2*.085,seed:7,...th});
 let h,x;if(s.ts<20){h=`鐵沉積，${s.ts<10?"高":"中度"}風險`;x="T2* 低於 20 ms。這時 T1 與 T2 也會一起下降。 [[28992817]]"}else if(s.t1<=-2){h="T1 下降，T2* 正常";x="先想 Fabry disease，其次是脂肪或出血。看基底下側壁有沒有 LGE。 [[28992817 37125302]]"}else if(s.t1>=3&&s.ecv==="vh"&&s.t2<2){h="支持 amyloidosis";x="T1 與 ECV 都明顯上升，T2 沒有跟著大幅上升。對照 LGE 與壁厚。 [[28992817 34957240]]"}else if(s.t2>=2&&(s.t1>=2||s.ecv!=="n")){h="水腫加心肌損傷";x="T2 與 T1 指標都陽性，支持急性發炎或急性梗塞，用 LGE 的位置分辨。 [[30545455 28992817]]"}else if(s.t2>=2){h="只有 T2 上升";x="單一指標，證據較弱，要配合臨床。 [[30545455]]"}else if(s.t1>=2||s.ecv!=="n"){h="纖維化或其他非特異變化";x="T2 正常，傾向慢性。瀰漫性纖維化通常只有輕度上升。 [[28992817]]"}else{h="沒有明顯異常";x="仍要看 LGE，局部病灶可能不在這張切面上。[[x]]"}
 return{out:`<b class="big">${h}</b>${x}`}}},
perf:{t:"First-pass perfusion",d:"拉動時間，看缺損什麼時候出現、什麼時候消失。",view:`<div class="im i3"><figure><canvas data-c="s"></canvas><figcaption>Stress phase</figcaption></figure><figure><canvas data-c="r"></canvas><figcaption>Rest phase</figcaption></figure><figure><canvas data-c="l"></canvas><figcaption>LGE</figcaption></figure></div>`,ct:u=>u.sel("kind","情況",[["ischemia","RCA 可逆性缺血"],["infarct","RCA 陳舊性梗塞"],["rim","黑邊假影（dark rim）"],["micro","微血管疾病"],["none","正常"]],"ischemia")+u.rng("t","注射後心跳數",0,44,1,20),pre:[["血池最亮",{t:13}],["心肌最亮",{t:21}],["晚期",{t:38}]],fmt:{t:v=>v+" 下"},refs:["32160925"],
 run(el,s){const o={kind:s.kind,t:s.t,seed:6};SIM.perf(el.querySelector("[data-c=s]"),{...o,phase:"stress"});SIM.perf(el.querySelector("[data-c=r]"),{...o,phase:"rest"});SIM.lge(el.querySelector("[data-c=l]"),{pat:s.kind==="infarct"?"rca":"none",tm:.55,seed:6});
 const m={ischemia:["可逆性缺血","Stress phase 有、rest phase 沒有，LGE 也沒有疤。範圍符合 RCA，從心內膜下開始。"],infarct:["固定缺損","兩期都有，而且 LGE 有疤。判斷疤痕以 LGE 為準。"],rim:["黑邊假影","血池剛亮就出現，心肌變亮前消失，只有一個像素寬，在相位方向的兩側。"],micro:["微血管疾病的樣子","整圈心內膜下、跨越所有血管範圍，stress phase 才有。要和多條血管病變區分。"],none:["正常","心肌均勻變亮。"]}[s.kind];
 return{out:`<b class="big ${s.kind==="ischemia"||s.kind==="infarct"?"bad":""}">${m[0]}</b>${s.t<9?"顯影劑還在右心，往後拉。":m[1]} [[32160925]]`}}},
flow:{t:"相位對比：VENC 與主動脈逆流",d:"把 VENC 降到低於最高流速，看會發生什麼事。",view:`<canvas data-c="f"></canvas><div data-c="g"></div><div class="cap">虛線是真正的流速，圓點是量到的。上方影像為收縮期。</div>`,ct:u=>u.rng("venc","VENC",80,400,10,150)+u.rng("pk","最高流速",80,350,10,180)+u.rng("rf","逆流比例",0,60,5,0),fmt:{venc:v=>v+" cm/s",pk:v=>v+" cm/s",rf:v=>v+"%"},refs:["32089132","32160925","32306157"],
 run(el,s){SIM.flow(el.querySelector("[data-c=f]"),{venc:s.venc,v:s.pk});const r=s.rf/100;el.querySelector("[data-c=g]").innerHTML=SIM.flowSVG(s.pk,r*.62,s.venc);const al=s.pk>s.venc,hi=s.venc>s.pk*1.7;
 return{out:`<b class="big ${al?"bad":hi?"":"ok"}">${al?"流速翻轉（aliasing）":hi?"VENC 太高，雜訊變多":"VENC 合適"}</b>${al?"血管中央的顏色突然相反，量到的流量會太低。把 VENC 調高重做。":hi?"不會翻轉，但小流速被雜訊蓋過。":"略高於最高流速。"} [[32089132 32160925]]${s.rf?` 逆流比例 ${s.rf}%：依一篇 73 人的研究，屬於${s.rf<=21?"輕度":s.rf<=41?"中度":"重度"}。 [[32306157]]`:""}`}}},
vol:{t:"二尖瓣逆流計算",d:"三個數字就能算出來。",view:`<div data-c="v" class="calc"></div>`,ct:u=>u.rng("ed","LVEDV",80,320,5,210)+u.rng("es","LVESV",20,200,5,80)+u.rng("ao","主動脈前向血流",30,130,1,70)+u.rng("hr","心跳",40,120,1,70),fmt:{ed:v=>v+" mL",es:v=>v+" mL",ao:v=>v+" mL",hr:v=>v+" 下／分"},refs:["32160925","27189033"],
 run(el,s){const sv=s.ed-s.es,rv=sv-s.ao,ok=sv>0&&rv>=-10,rf=rv/sv*100,r=Math.max(0,rv);el.querySelector("[data-c=v]").innerHTML=`<table><tbody><tr><td>LVSV</td><td>${s.ed} − ${s.es} = ${sv} mL</td></tr><tr><td>LVEF</td><td>${sv>0?Math.round(sv/s.ed*100)+"%":"—"}</td></tr><tr><td>逆流量</td><td>${sv} − ${s.ao} = ${rv} mL</td></tr><tr><td>逆流比例</td><td>${ok?Math.round(Math.max(0,rf))+"%":"—"}</td></tr><tr><td>前向心輸出量</td><td>${(s.ao*s.hr/1000).toFixed(1)} L/min</td></tr></tbody></table>`;
 return{out:!ok?"<b class='big bad'>數字不合理</b>主動脈血流比左心室每搏輸出量還多，回去檢查圈選、切面與基底。[[x]]":r>55||rf>40?`<b class="big bad">逆流量 ${r} mL，比例 ${Math.round(rf)}%</b>超過 55 mL 或 40%。在一篇無症狀病人的研究中，逆流量超過 55 mL 的人，5 年內免於手術的只有 21%。 [[27189033]]`:`<b class="big">逆流量 ${r} mL，比例 ${Math.round(Math.max(0,rf))}%</b>${r<15?"差距很小。正常人也有約 12 mL 的差，不要過度解讀。 [[26001380]]":"沒有超過 55 mL 與 40%。 [[27189033]]"}`}}}
}};
