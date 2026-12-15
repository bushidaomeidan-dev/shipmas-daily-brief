#!/usr/bin/env python3
"""Daily Brief generator — one page a day, EN/中文, every figure sourced.

Standalone (stdlib only) so the same script can run unchanged inside a
Luxor Sandbox or against a Nebius-hosted model later (Shipmas Power-Ups).
Input: a brief dict (see BRIEF below / --data JSON file).
Output: index.html + briefs/<date>.html archive copy.
Rule: no bare headlines — every item carries a source link, and figures
are verified against the source before they enter the data.
"""
import argparse, datetime, html, json, pathlib

BRIEF = {
    "date": "2026-12-13",
    "date_en": "Sunday, December 13, 2026",
    "date_zh": "2026年12月13日，星期日",
    "day": "Day 1 of Merry Shipmas (Dec 13–20, 2026)",
    "market_en": "Chips bounced, oil sank: Nasdaq +1.09% to 23,587.96 and S&P 500 +0.28% to 7,066.17 on Friday, Dow −0.31% to 48,993.88; Brent crude fell 6% to $84.77/bbl, WTI settled at $77.20.",
    "market_zh": "芯片反弹、油价大跌：周五纳指涨1.09%至23,587.96，标普500涨0.28%至7,066.17，道指跌0.31%至48,993.88；布伦特原油跌6%至84.77美元/桶，WTI收于77.20美元/桶。",
    "market_source": "https://theedgemalaysia.com/node/829438",
    "market_source_name": "The Edge Malaysia (Reuters)",
    "headlines": [
        {"en": "China to issue ultra-long special treasury bonds for “two major” and “two new” programs",
         "zh": "财政部：发行超长期特别国债，支持“两重”建设、“两新”工作",
         "sum_en": "The finance ministry says next year's fiscal policy will be more proactive, keeping an appropriate deficit, debt scale and spending intensity.",
         "sum_zh": "财政部表示明年实施更加积极有效的财政政策，保持适当的财政赤字、债务规模和财政支出强度。",
         "source": "https://finance.sina.com.cn/jjxw/2026-12-13/doc-inkcxwxm2343916.shtml",
         "source_name": "新华财经早报（新浪财经转载）"},
        {"en": "Trump signs short-term funding bill, averting a federal shutdown",
         "zh": "特朗普签署短期拨款法案，避免联邦政府停摆",
         "sum_en": "Signed Dec 12, the bill funds most federal agencies through March 19, 2027.",
         "sum_zh": "法案于12月12日签署，为大部分联邦政府机构提供资金至2027年3月19日。",
         "source": "https://finance.sina.com.cn/jjxw/2026-12-13/doc-inkcxwxm2343916.shtml",
         "source_name": "央视新闻（新华财经早报）"},
        {"en": "Shenzhen trade Jan–Nov: ¥5.8 trillion, up 41.1% year on year",
         "zh": "深圳前11个月进出口5.8万亿元，同比增长41.1%",
         "sum_en": "Exports ¥3.01 trillion (+21%), imports ¥2.79 trillion (+72%), per Shenzhen Customs.",
         "sum_zh": "据深圳海关统计：出口3.01万亿元（+21%），进口2.79万亿元（+72%）。",
         "source": "https://finance.sina.com.cn/jjxw/2026-12-13/doc-inkcxwxm2343916.shtml",
         "source_name": "证券时报（新华财经早报）"},
        {"en": "Four big state banks pay ¥121.743 billion in interim dividends Dec 11–14",
         "zh": "国有大行分红集中落地：四家合计派发1217.43亿元",
         "sum_en": "Bank of China, Postal Savings, Bank of Communications and China Construction Bank; the six big banks lifted interim payout ratios to about 31%.",
         "sum_zh": "中国银行、邮储银行、交通银行、建设银行集中派发；六大行今年中期分红比例集体提升至31%左右。",
         "source": "https://finance.sina.com.cn/jjxw/2026-12-13/doc-inkcxwxm2343916.shtml",
         "source_name": "新华财经（新华财经早报）"},
        {"en": "Heavy snow Dec 12–15 across parts of Shaanxi, Henan, Hubei and Jiangsu–Anhui",
         "zh": "12月12日至15日多地大到暴雪，最强时段14日至15日",
         "sum_en": "Forecasters warn of a wide, complex rain-snow-freeze event with locally high disaster risk.",
         "sum_zh": "气象部门预计本轮低温雨雪冰冻影响范围广、局地降雪强，部分地区灾害风险较高。",
         "source": "https://finance.sina.com.cn/jjxw/2026-12-13/doc-inkcxwxm2343916.shtml",
         "source_name": "新华财经（新华财经早报）"},
    ],
}

CSS = """
body{font-family:Georgia,"Times New Roman",serif;margin:0;padding:3rem 1.5rem;background:#faf7f2;color:#1c1a17;line-height:1.55}
main{max-width:42rem;margin:0 auto}h1{font-size:2.2rem;margin:0 0 .25rem}
.sub{color:#6b6257;margin:0 0 .25rem}.rule{border-top:2px solid #1c1a17;margin:1.75rem 0}
h2{font-size:1.15rem;letter-spacing:.04em;text-transform:uppercase}
.market{font-size:1.08rem}.src{font-size:.85rem;color:#6b6257}
article{margin:0 0 1.4rem}article h3{margin:0 0 .2rem;font-size:1.05rem}
article p{margin:.15rem 0}a{color:#8a3324}footer{color:#6b6257;font-size:.85rem}
.lang-toggle{margin:.75rem 0 0}.lang-toggle button{font:inherit;font-size:.9rem;padding:.2rem .7rem;
margin-right:.4rem;border:1px solid #1c1a17;border-radius:999px;background:transparent;cursor:pointer;color:#1c1a17}
.lang-toggle button[aria-pressed="true"]{background:#1c1a17;color:#faf7f2}
body[data-show="en"] [data-lang="zh"],body[data-show="zh"] [data-lang="en"]{display:none}
.fresh{font-size:.9rem;color:#6b6257;margin:.35rem 0 0}
.stale{display:none;border:1px solid #8a3324;color:#8a3324;border-radius:.5rem;padding:.6rem .9rem;margin:1rem 0 0}
body.is-stale .stale{display:block}
details.sample{margin:1rem 0}details.sample img{max-width:100%;border:1px solid #d8d0c4;border-radius:.5rem}
"""

WEEKDAY_ZH = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]

def render(b):
    # Date labels are computed from b["date"], never trusted from the data:
    # a hand-written weekday in the JSON once shipped wrong (@irianto, Dec 14).
    d = datetime.date.fromisoformat(b["date"])
    date_en = d.strftime("%A, %B %-d, %Y")
    date_zh = f"{d.year}年{d.month}月{d.day}日，{WEEKDAY_ZH[d.weekday()]}"
    nxt = d + datetime.timedelta(days=1)
    nxt_en = nxt.strftime("%B %-d")
    nxt_zh = f"{nxt.month}月{nxt.day}日"
    def why(h):
        out = ""
        if h.get("why_en"):
            out += f'<p data-lang="en"><em>Why it matters:</em> {html.escape(h["why_en"])}</p>'
        if h.get("why_zh"):
            out += f'<p data-lang="zh"><em>为什么重要：</em>{html.escape(h["why_zh"])}</p>'
        return out
    items = "\n".join(
        f'<article><h3 data-lang="en">{html.escape(h["en"])}</h3>'
        f'<p data-lang="zh"><strong>{html.escape(h["zh"])}</strong></p>'
        f'<p data-lang="en">{html.escape(h["sum_en"])}</p><p data-lang="zh">{html.escape(h["sum_zh"])}</p>'
        + why(h) +
        f'<p class="src">Source / 来源：<a href="{html.escape(h["source"])}">{html.escape(h["source_name"])}</a></p></article>'
        for h in b["headlines"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Daily Brief — {date_en}</title><style>{CSS}</style></head>
<body data-brief-date="{b['date']}"><main>
<h1>Daily Brief</h1>
<p class="sub"><span data-lang="en">One page a day — headlines with sources, one market line.</span><span data-lang="zh">每日一页——带来源的头条，加一句市场。</span></p>
<p class="sub">{date_en} · {date_zh} · {b['day']}</p>
<p class="fresh"><span data-lang="en">This edition: {b['date']}, published around 10:30 CST (UTC+8). Next brief: {nxt_en}, around 10:30 CST.</span><span data-lang="zh">本期：{b['date']}，约北京时间 10:30 发布。下一期：{nxt_zh} 10:30 左右更新。</span></p>
<div class="lang-toggle" role="group" aria-label="Language"><span class="src"><span data-lang="en">Language (highlighted = now showing):</span><span data-lang="zh">语言（高亮 = 当前显示）：</span></span> 
<button type="button" data-set-lang="en" aria-pressed="false">EN</button><button type="button" data-set-lang="zh" aria-pressed="false">中文</button><button type="button" data-set-lang="both" aria-pressed="false">EN+中文</button>
</div>
<div class="stale"><span data-lang="en">You are viewing the {b['date']} edition. If today is later, the new brief is due around 10:30 CST — refresh after that.</span><span data-lang="zh">你正在看 {b['date']} 这一期。如果今天已是之后日期，新一期约在北京时间 10:30 更新，届时刷新即可。</span></div>
<div class="rule"></div>
<h2><span data-lang="en">Market in one line</span><span data-lang="zh">市场一句话</span></h2>
<p class="market" data-lang="en">{html.escape(b['market_en'])}</p>
<p class="market" data-lang="zh">{html.escape(b['market_zh'])}</p>
<p class="src">Source / 来源：<a href="{html.escape(b['market_source'])}">{html.escape(b['market_source_name'])}</a></p>
<div class="rule"></div>
<h2><span data-lang="en">Headlines</span><span data-lang="zh">今日头条</span></h2>
{items}
<div class="rule"></div>
<h2><span data-lang="en">Feedback</span><span data-lang="zh">反馈</span></h2>
<p data-lang="en">Real feedback wanted: what's useless, what's missing, what's ugly.
<a href="https://github.com/bushidaomeidan-dev/shipmas-daily-brief/issues/new">Open a GitHub issue</a> — fixes ship daily during the event.</p>
<p data-lang="zh">请告诉我：哪块没用、缺什么、哪里丑。活动期间每天改。</p>
<details class="sample"><summary><span data-lang="en">Preview not loading? See a sample brief</span><span data-lang="zh">预览打不开？看示例简报截图</span></summary>
<p><img src="sample-brief.png" alt="Sample Daily Brief page"></p></details>
<p><a href="briefs/{b['date']}.html">Archive / 归档：{b['date']}</a></p>
<footer><span data-lang="en">Generated by generate_brief.py from public headlines with source links; EN draft by Gemini (free tier), figures verified against sources before publishing. No full-text reprints. The market line reports sourced figures only — it is not a ranking or a buy recommendation.</span><span data-lang="zh">由 generate_brief.py 基于公开快讯生成，英文初稿来自 Gemini（免费层），每条带回源链接，数字上版前已核出处，不全文转载。市场一句话只报告有出处的数据，不是排名，也不是买入建议。</span></footer>
</main>
<script>
(function(){{
  var KEY="daily-brief-lang";
  function apply(v){{
    if(v==="en"||v==="zh"){{document.body.dataset.show=v;}}else{{delete document.body.dataset.show;v="both";}}
    document.querySelectorAll("[data-set-lang]").forEach(function(btn){{
      btn.setAttribute("aria-pressed", btn.dataset.setLang===v ? "true" : "false");}});
    try{{localStorage.setItem(KEY,v);}}catch(e){{}}
  }}
  var saved=null; try{{saved=localStorage.getItem(KEY);}}catch(e){{}}
  apply(saved || ((navigator.language||"").toLowerCase().indexOf("zh")===0 ? "zh" : "en"));
  document.querySelectorAll("[data-set-lang]").forEach(function(btn){{
    btn.addEventListener("click",function(){{apply(btn.dataset.setLang);}});}});
  var today=new Intl.DateTimeFormat("en-CA",{{timeZone:"Asia/Shanghai",year:"numeric",month:"2-digit",day:"2-digit"}}).format(new Date());
  if(today>document.body.dataset.briefDate){{document.body.classList.add("is-stale");}}
}})();
</script>
</body></html>
"""

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--data"); ap.add_argument("--out", default=".")
    a = ap.parse_args()
    brief = json.load(open(a.data)) if a.data else BRIEF
    out = pathlib.Path(a.out); (out / "briefs").mkdir(parents=True, exist_ok=True)
    page = render(brief)
    (out / "index.html").write_text(page)
    (out / "briefs" / f"{brief['date']}.html").write_text(
        page.replace(f'href="briefs/{brief["date"]}.html"', f'href="{brief["date"]}.html"')
            .replace('src="sample-brief.png"', 'src="../sample-brief.png"'))
    print(f"wrote index.html + briefs/{brief['date']}.html ({len(page)} bytes)")
