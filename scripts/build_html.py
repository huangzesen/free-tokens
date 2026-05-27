#!/usr/bin/env python3
import json, html
from pathlib import Path
root = Path(__file__).resolve().parents[1]
data = json.loads((root/'data/free-tokens.json').read_text())
items = data['items']
updated = data['updatedAt']
rows = []
for idx, item in enumerate(items, 1):
    secondary = item.get('secondaryUrl')
    secondary_link = f'<a href="{html.escape(secondary)}" target="_blank" rel="noopener noreferrer">更多官方信息 ↗</a>' if secondary else ''
    rows.append(f"""
      <article class="card" data-region="{html.escape(item['region'])}" data-category="{html.escape(item['category'])}">
        <button class="summary" type="button" aria-expanded="false" aria-controls="detail-{idx}">
          <span>
            <small>{html.escape(item['region'])}</small>
            <strong>{html.escape(item['provider'])}</strong>
          </span>
          <span class="badge">{html.escape(item['category'])}</span>
          <span class="toggle">点开看详情</span>
        </button>
        <p class="offer zh">{html.escape(item['offerZh'])}</p>
        <div class="details" id="detail-{idx}" hidden>
          <p class="offer">{html.escape(item['offer'])}</p>
          <dl>
            <div><dt>额度</dt><dd>{html.escape(item['amount'])}</dd></div>
            <div><dt>领取条件</dt><dd>{html.escape(item['eligibility'])}</dd></div>
            <div><dt>注意事项</dt><dd>{html.escape(item['caveats'])}</dd></div>
          </dl>
          <blockquote>{html.escape(item['sourceQuote'])}</blockquote>
          <footer>
            <span>检查日期 {html.escape(item['lastChecked'])}</span>
            <span class="links"><a href="{html.escape(item['officialUrl'])}" target="_blank" rel="noopener noreferrer">官方来源 ↗</a>{secondary_link}</span>
          </footer>
        </div>
      </article>
    """)
page = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>免费 AI Token / API 额度索引</title>
  <style>
    :root {{ color-scheme: dark; --bg:#080b12; --panel:#111827; --line:#243044; --text:#e5edf8; --muted:#96a3b8; --gold:#f3c969; --cyan:#7dd3fc; }}
    * {{ box-sizing: border-box; }}
    body {{ margin:0; font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: radial-gradient(circle at top left, #1e293b, transparent 32rem), var(--bg); color:var(--text); }}
    header {{ padding: 5rem min(6vw, 5rem) 2rem; max-width: 1180px; margin: 0 auto; }}
    .eyebrow {{ color: var(--gold); letter-spacing: .16em; text-transform: uppercase; font-size: .78rem; }}
    h1 {{ font-size: clamp(2.4rem, 8vw, 5.8rem); line-height: .98; margin: .5rem 0 1rem; }}
    .lead {{ color: var(--muted); font-size: 1.12rem; max-width: 800px; line-height: 1.7; }}
    .meta {{ display:flex; gap:1rem; flex-wrap:wrap; color:var(--muted); margin-top:1.5rem; }}
    main {{ max-width: 1180px; margin: 0 auto; padding: 1rem min(6vw, 5rem) 5rem; }}
    .toolbar {{ display:flex; justify-content:space-between; gap:1rem; align-items:center; margin-bottom:1.5rem; flex-wrap:wrap; }}
    input {{ width:min(100%, 420px); background:#0b1220; border:1px solid var(--line); color:var(--text); border-radius:999px; padding:.8rem 1rem; }}
    .grid {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap:1rem; }}
    .card {{ border:1px solid var(--line); background: color-mix(in srgb, var(--panel) 88%, transparent); border-radius:24px; padding:1.1rem; box-shadow:0 20px 70px rgba(0,0,0,.22); }}
    .summary {{ width:100%; border:0; background:transparent; color:var(--text); display:grid; grid-template-columns:1fr auto; gap:.8rem; text-align:left; padding:0; cursor:pointer; }}
    .summary small {{ display:block; color:var(--cyan); margin-bottom:.3rem; }}
    .summary strong {{ display:block; font-size:1.25rem; }}
    .badge {{ border:1px solid color-mix(in srgb, var(--cyan) 45%, transparent); color:var(--cyan); border-radius:999px; padding:.25rem .55rem; font-size:.75rem; white-space:nowrap; align-self:start; }}
    .toggle {{ grid-column:1 / -1; color:var(--gold); font-size:.9rem; }}
    .offer {{ line-height:1.6; }} .zh {{ color:#d7c7ff; }}
    .details {{ border-top:1px solid var(--line); margin-top:1rem; padding-top:1rem; }}
    dl {{ display:grid; gap:.7rem; margin:1rem 0; }} dl div {{ border-top:1px solid var(--line); padding-top:.7rem; }} dt {{ color:var(--gold); font-size:.74rem; text-transform:uppercase; letter-spacing:.08em; }} dd {{ margin:.25rem 0 0; color:var(--muted); line-height:1.5; }}
    blockquote {{ border-left:3px solid var(--gold); margin:1rem 0; padding:.5rem 0 .5rem 1rem; color:#cbd5e1; font-size:.92rem; }}
    footer {{ display:flex; justify-content:space-between; gap:1rem; align-items:center; border-top:1px solid var(--line); padding-top:.85rem; color:var(--muted); font-size:.9rem; flex-wrap:wrap; }}
    .links {{ display:flex; gap:.8rem; flex-wrap:wrap; }}
    a {{ color:var(--gold); text-decoration:none; }} a:hover {{ text-decoration:underline; }}
  </style>
</head>
<body>
  <header>
    <div class="eyebrow">LingTai maintained index</div>
    <h1>免费 AI Token<br />/ API 额度索引</h1>
    <p class="lead">收录可追溯到官方页面的免费层、试用金、新用户额度、每日免费配额和创业计划。每条卡片都可以点开查看额度、条件、注意事项和官方来源。</p>
    <div class="meta"><span>更新 {html.escape(updated)}</span><span>{len(items)} 条机会</span><a href="free-tokens.json">JSON 数据</a><a href="https://lingtai.ai/free-tokens">LingTai 页面</a></div>
  </header>
  <main>
    <div class="toolbar"><strong id="count">{len(items)} 条机会</strong><input id="q" placeholder="搜索服务商、地区、额度、中文说明…" /></div>
    <section class="grid" id="grid">{''.join(rows)}</section>
  </main>
  <script>
    const q = document.getElementById('q');
    const cards = [...document.querySelectorAll('.card')];
    const count = document.getElementById('count');
    q.addEventListener('input', () => {{
      const term = q.value.trim().toLowerCase(); let n = 0;
      cards.forEach(card => {{ const show = !term || card.textContent.toLowerCase().includes(term); card.style.display = show ? '' : 'none'; if (show) n++; }});
      count.textContent = `${{n}} 条机会`;
    }});
    document.querySelectorAll('.summary').forEach(btn => {{
      btn.addEventListener('click', () => {{
        const detail = document.getElementById(btn.getAttribute('aria-controls'));
        const open = btn.getAttribute('aria-expanded') === 'true';
        btn.setAttribute('aria-expanded', String(!open));
        detail.hidden = open;
        btn.querySelector('.toggle').textContent = open ? '点开看详情' : '收起详情';
      }});
    }});
  </script>
</body>
</html>
"""
(root/'public').mkdir(exist_ok=True)
(root/'public/free-tokens.json').write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
(root/'public/index.html').write_text(page)
print(f"built public/index.html with {len(items)} items")
