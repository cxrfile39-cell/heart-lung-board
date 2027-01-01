#!/usr/bin/env python3
"""由 content_heart.py、content_lung.py、refs.json、web_refs.json 產生 heart.html、lung.html 與對應的 Markdown。
任何一條內容沒有來源，或來源代號不存在，就停止產生。用法：python3 handbook/build.py"""
import hashlib, html, json, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent

# 章節 → MRI 原理互動教室（mri-board）的章節
MRI = {
    "hr-cmr": [("cardiac", "心臟 MRI"), ("contrast", "影像對比"), ("flow", "血流與血管攝影"), ("artifact", "假影"), ("safety", "MRI 安全")],
    "hr-cmp": [("cardiac", "心臟 MRI"), ("contrast", "影像對比")],
    "hr-aorta": [("flow", "血流與血管攝影")],
    "hr-chd": [("flow", "血流與血管攝影"), ("cardiac", "心臟 MRI")],
    "lr-med": [("fat", "脂肪抑制與 Dixon（chemical shift）"), ("contrast", "影像對比")],
    "lr-eso": [("diffusion", "擴散影像")],
}
def mri(cid):
    if cid == "hr-ct": return '<div class="ex">CT 原理：<a href="https://cxrfile39-cell.github.io/index.html/">心臟 CT 互動學習（pitch、ECG gating、掃描協定）</a></div>'
    if cid == "hr-mass": return '<div class="ex">教學：<a href="../teach/cmr.html#mass">心臟 MRI 教學：腫塊、血栓與假腫塊</a></div>'
    if cid not in MRI: return ""
    t = '教學：<a href="../teach/cmr.html">心臟 MRI 教學</a>。' if cid in ("hr-cmr", "hr-cmp") else ""
    return '<div class="ex">' + t + 'MRI 原理：' + "、".join(f'<a href="https://cxrfile39-cell.github.io/mri-board/#{h}">{n}</a>' for h, n in MRI[cid]) + "</div>"

def rad_merge(CH, key):
    """併入「放射重點筆記補充」章（rad_<頁>.py，由 rad_sync.py 每週產生），放在最後一個放射章節之後。"""
    p = D / f"rad_{key}.py"
    if not p.exists(): return CH
    ns2 = {}; exec(p.read_text("utf-8"), ns2); rc = ns2.get("RAD_CH")
    if not rc or not rc["secs"]: return CH
    idx = max([k for k, c in enumerate(CH) if "放射" in c["name"]], default=len(CH) - 1)
    return CH[:idx + 1] + [rc] + CH[idx + 1:]
AB = re.compile(r"(?:\be\.g|\bi\.e|\bet al|\bvs|\bed|\bNo|\bmax|\bFig)\.$")
BRAND = {"gadoxetate": "Primovist/Eovist", "gadobenate": "MultiHance", "gadobutrol": "Gadovist", "gadoterate": "Dotarem", "gadoteridol": "ProHance", "gadopiclenol": "Elucirem/Vueway",
         "gadoquatrane": "Ambelvist", "gadodiamide": "Omniscan", "gadopentetate dimeglumine": "Magnevist", "gadoversetamide": "OptiMARK"}
BRX = re.compile(r"(?<!\()\b(" + "|".join(sorted(BRAND, key=len, reverse=True)) + r")\b", re.I)
def trade(t):
    """顯影劑一律寫成「商品名 (學名)」；內容檔只寫學名，產生網頁時自動加上。"""
    return BRX.sub(lambda m: f"{BRAND[m[1].lower()]} ({m[1].lower()})", t)
def sents(t):
    """切成句子（避開 e.g.、vs. 等縮寫）。"""
    out, p = [], 0
    for m in re.finditer(r"(?<=[.。])\s+(?=[A-Z0-9“\u4e00-\u9fff])|(?<=。)(?=\S)", t):
        if AB.search(t[:m.start()]): continue
        out.append(t[p:m.start()]); p = m.end()
    return out + [t[p:]]
def pairs(i):
    """[(句子, [來源])]：來源以 | 分句；多句只有一筆來源時，每句都掛該來源。"""
    s, r = sents(i[0]), [x.split() for x in i[1].split("|")]
    if len(r) == 1 and (len(s) == 1 or len(r[0]) == 1): r = r * len(s)
    if len(r) != len(s) or not all(r): sys.exit(f"句數與來源組數不符：{i[0][:60]}（{len(s)} 句、{len(r)} 組）")
    return list(zip(s, r))
R = json.loads((D / "refs.json").read_text("utf-8"))
for k, v in json.loads((D / "web_refs.json").read_text("utf-8")).items():
    R[k] = dict(v, lv="網頁")
for f in ("rad_refs.json", "rad_web_refs.json"):   # 放射重點筆記補充用到、本筆記原本沒有的來源
    if (D / f).exists():
        for k, v in json.loads((D / f).read_text("utf-8")).items():
            R.setdefault(k, dict(v, lv="網頁") if k.startswith("W_") else v)
UPDATED = "2026-12-31"
PAGES = {
 "heart": {"{{TITLE}}": "心臟重點筆記", "{{ORG}}": "heart", "{{PARTS}}": "心臟放射、心臟內科、心臟外科", "{{OTHER}}": "lung.html", "{{OTHERN}}": "肺臟重點筆記", "{{NHI}}": "../nhi.html#heart", "{{NHIN}}": "心臟用藥健保給付規定", "{{HINT}}": "CAD-RADS、LGE、TAVI、HCM", "{{TC}}": "#f3dfe1"},
 "lung": {"{{TITLE}}": "肺臟重點筆記", "{{ORG}}": "lung", "{{PARTS}}": "胸腔放射、胸腔內科、胸腔外科", "{{OTHER}}": "heart.html", "{{OTHERN}}": "心臟重點筆記", "{{NHI}}": "../nhi.html#lung", "{{NHIN}}": "肺臟用藥健保給付規定", "{{HINT}}": "Lung-RADS、UIP、PE、FLOT", "{{TC}}": "#dae6f4"},
}
USED = set()
def make(key0, P):
    ns = {}
    exec((D / f"content_{key0}.py").read_text("utf-8"), ns)
    CH = rad_merge(ns["CH"], key0)
    order, errs, n_items = [], [], 0
    for c in CH:
        for title, items in c["secs"]:
            for i in items:
                n_items += 1
                refs = i["refs"] if isinstance(i, dict) else [r for _, rs in pairs(i) for r in rs]
                label = i["head"][0] if isinstance(i, dict) else i[0][:30]
                if not refs: errs.append(f"沒有來源：{c['name']}／{title}／{label}")
                for r in refs:
                    if r not in R: errs.append(f"來源不存在：{r}（{label}）")
                    elif r not in order: order.append(r)
                if isinstance(i, dict):
                    for row in i["rows"]:
                        if len(row) != len(i["head"]): errs.append(f"表格欄數不符：{label} {row}")
    USED.update(order)
    if errs: sys.exit("\n".join(errs))
    num = {r: k + 1 for k, r in enumerate(order)}
    e = html.escape
    def url(r):
        if r.startswith("W_"): return R[r]["u"]
        return f"https://pubmed.ncbi.nlm.nih.gov/{r}/"

    # ---------- HTML ----------
    def hk(i):
        """勾選紀錄用的代號，取自條目內容：插入新條目不會讓舊勾選錯位；內容改寫後該條會回到未勾選。"""
        t = json.dumps([i["head"], i["rows"]], ensure_ascii=False) if isinstance(i, dict) else i[0]
        return hashlib.sha1(t.encode()).hexdigest()[:10]
    def chips(refs):
        return '<span class="rf">' + "".join(f'<button type="button" class="c" data-r="{num[r]}" aria-label="來源 {num[r]}">{num[r]}</button>' for r in refs) + "</span>"
    nav, body = [], []
    for c in CH:
        subs = "".join(f'<a href="#{c["id"]}-s{k}">{e(x[0])}</a>' for k, x in enumerate(c["secs"], 1))
        nav.append(f'<details data-c="{c["id"]}"><summary><span>{e(c["name"])}</span><i data-p="{c["id"]}"></i></summary>{subs}</details>')
        sn = 0
        b = [f'<section class="ch" id="{c["id"]}"><header><h2>{e(c["name"])}</h2>' + (f'<div class="ex tx">{e(c["note"])}</div>' if c["note"] else "") + mri(c["id"]) + "</header>"]
        k = 0
        for title, items in c["secs"]:
            sn += 1
            b.append(f'<div class="sec" id="{c["id"]}-s{sn}"><h3>{e(title)}</h3><ul>')
            for i in items:
                k += 1; key = f'{c["id"]}-{k}'
                if isinstance(i, dict):
                    h = "".join(f"<th scope=col>{e(x)}</th>" for x in i["head"])
                    rows = "".join("<tr>" + "".join((f"<th scope=row>{e(trade(x))}</th>" if j == 0 else f"<td>{e(trade(x))}</td>") for j, x in enumerate(r)) + "</tr>" for r in i["rows"])
                    inner = f'<div class="tw"><table lang="en"><thead><tr>{h}</tr></thead><tbody>{rows}</tbody></table></div><p class="cap">{e(i["cap"])}{chips(i["refs"])}</p>'
                    cls = "it tb"
                else:
                    inner = "<p>" + " ".join(e(trade(t)) + chips(rs) for t, rs in pairs(i)) + "</p>"; cls = "it"
                b.append(f'<li class="{cls}" id="{key}"><label class="ck"><input type="checkbox" data-k="{hk(i)}" aria-label="標記為已熟悉" title="讀熟了就打勾"></label><div class="tx">{inner}</div></li>')
            b.append("</ul></div>")
        b.append("</section>"); body.append("".join(b))
    rl = []
    for r in order:
        x = R[r]; links = f'<a href="{e(url(r))}" target="_blank" rel="noopener">{"PubMed" if not r.startswith("W_") else "開啟網頁"}</a>'
        if x.get("doi"): links += f' <a href="https://doi.org/{e(x["doi"])}" target="_blank" rel="noopener">DOI</a>'
        if x.get("pmc"): links += f' <a href="https://pmc.ncbi.nlm.nih.gov/articles/{x["pmc"]}/" target="_blank" rel="noopener">免費全文</a>'
        rl.append(f'<li id="r{num[r]}"><b>{e(x["t"])}</b><span>{e(x["s"])}</span><span class="lk">{links}<em>核對依據：{x["lv"]}</em></span></li>')
    page = (D / "template.html").read_text("utf-8")
    for a, v in {**P, "{{NAV}}": "".join(nav), "{{BODY}}": "".join(body), "{{REFS}}": "".join(rl), "{{NI}}": str(n_items), "{{NR}}": str(len(order)), "{{UPD}}": UPDATED}.items():
        page = page.replace(a, v)
    (D / f"{key0}.html").write_text(page, "utf-8")

    # ---------- Markdown ----------
    m = [f"# {P['{{TITLE}}']}", "", f"更新：{UPDATED}　內容 {n_items} 條、來源 {len(order)} 筆。此檔由 `build.py` 產生，請改 `content_{key0}.py`。", "",
         "個人整理，僅供參考；非任何學會或醫院的官方文件，不能取代院內規範或原始文獻。", "", "## 目錄", ""]
    m += [f"- [{c['name']}](#{c['id']})" for c in CH] + ["- [參考文獻](#refs)", ""]
    def mr(refs): return " " + "".join(f"[[{num[r]}]](#r{num[r]})" for r in refs)
    esc = lambda s: s.replace("|", "\\|").replace("<", "&lt;").replace("~", "\\~")
    for c in CH:
        m += [f'<a id="{c["id"]}"></a>', "", f"## {c['name']}", ""] + ([f"*{c['note']}*", ""] if c["note"] else [])
        for title, items in c["secs"]:
            m += [f"### {title}", ""]
            for i in items:
                if isinstance(i, dict):
                    m += ["", "| " + " | ".join(map(esc, i["head"])) + " |", "|" + "---|" * len(i["head"])]
                    m += ["| " + " | ".join(map(esc, r)) + " |" for r in i["rows"]] + ["", (esc(i["cap"]) + mr(i["refs"])).strip(), ""]
                else: m.append("- " + " ".join(esc(t) + mr(rs) for t, rs in pairs(i)))
            m.append("")
    m += ['<a id="refs"></a>', "", "## 參考文獻", ""]
    for r in order:
        x = R[r]; m.append(f'{num[r]}. <a id="r{num[r]}"></a>[{x["t"].replace("[","(").replace("]",")")}](<{url(r)}>). {x["s"]}' + (f" [doi:{x['doi']}](https://doi.org/{x['doi']})" if x.get("doi") else "") + f"（核對依據：{x['lv']}）")
    (D / f"HANDBOOK_{key0}.md").write_text("\n".join(m) + "\n", "utf-8")
    print(f"{key0}：{len(CH)} 章、{n_items} 條、{len(order)} 筆來源")

for k0, p0 in PAGES.items(): make(k0, p0)
unused = [k for k in R if k not in USED]
if unused: sys.exit("未使用的來源：" + " ".join(unused))
