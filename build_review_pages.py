#!/usr/bin/env python3
"""预渲染本站影评为静态页 review/<film-id>.html。

用途：微信等分享爬虫不执行 JS，review.html?id=xx 的标题/海报/描述抓不到；
静态页自带 <title>、description、og:title/og:description/og:image 与完整正文，
分享卡片即可显示标题、副标题与海报图，同时对搜索引擎友好。

用法：python3 build_review_pages.py          # 重新生成全部
每写完一篇新影评（登记 originals.js 之后）运行一次即可；
review.html?id=xx 旧链接保持可用，站内入口链接指向静态页。
"""

from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
import html, os, re

from publish_wordpress import load_registry, load_posters, parse_front_matter

ROOT = os.path.dirname(os.path.abspath(__file__))
# 生成到别的部署域（如 surge 镜像）时用环境变量覆盖：
#   SITE_URL=https://daoying.surge.sh python3 build_review_pages.py
SITE_URL = os.environ.get("SITE_URL", "https://daoying.org")
OUT_DIR = os.path.join(ROOT, "review")


def load_films():
    """从 data.js 提取每部影片的元信息（够静态页用即可）。"""
    src = open(os.path.join(ROOT, "data.js"), encoding="utf-8").read()
    src = src[src.index("const FILMS"):]
    films = {}
    for m in re.finditer(r'\{\s*id:\s*"([\w-]+)"(.*?)\n  \}', src, re.S):
        fid, body = m.group(1), m.group(2)
        def field(name):
            fm = re.search(rf'{name}:\s*"((?:[^"\\]|\\.)*)"', body)
            return fm.group(1).replace('\\"', '"') if fm else ""
        ym = re.search(r'year:\s*(\d+)', body)
        films[fid] = {
            "title": field("title"), "titleEn": field("titleEn"),
            "year": ym.group(1) if ym else "", "director": field("director"),
            "summary": field("summary"),
        }
    return films


def esc(s):
    return html.escape(s, quote=False)


def md_inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s


def md_to_html(md):
    """与 app.js mdToHtml 输出同构；相对资源路径补 ../（页面在 review/ 下）。"""
    out = []
    for b in (x.strip() for x in re.split(r"\n{2,}", md)):
        if not b or b.startswith("# "):
            continue
        if b.startswith("## "):
            out.append(f"<h2>{md_inline(b[3:])}</h2>")
            continue
        if b.startswith(">"):
            out.append(f"<blockquote>{md_inline(re.sub(r'^> ?', '', b, flags=re.M))}</blockquote>")
            continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)$", b)
        if m and not re.match(r"^(javascript|data):", m.group(2), re.I):
            cap, src = m.group(1), m.group(2)
            if not src.startswith(("http://", "https://")):
                src = "../" + src
            fig = f'<figure><img src="{html.escape(src)}" alt="{html.escape(cap)}" loading="lazy" />'
            if cap:
                fig += f"<figcaption>{md_inline(cap)}</figcaption>"
            out.append(fig + "</figure>")
            continue
        out.append(f"<p>{md_inline(b)}</p>")
    return "\n".join(out)


PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} — 光影与信仰</title>
  <meta name="description" content="{desc}" />
  <meta property="og:type" content="article" />
  <meta property="og:locale" content="zh_CN" />
  <meta property="og:site_name" content="光影与信仰" />
  <meta property="og:title" content="{title} — 光影与信仰" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
{og_image}  <link rel="canonical" href="{url}" />
  <link rel="alternate" type="application/rss+xml" title="光影与信仰 · 本站影评" href="{site_url}/feed.xml" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ctext x='16' y='24' font-size='24' text-anchor='middle' fill='%239a7320'%3E%E2%9C%A6%3C/text%3E%3C/svg%3E" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@300;400;500&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="../styles.css" />
</head>
<body data-page="review-static">
  <header class="topbar">
    <div class="container">
      <a href="../index.html" class="brand"><span class="mark">✦</span>光影与信仰</a>
      <nav class="nav-links">
        <a href="../index.html">首页</a>
        <a href="../index.html#featured">电影</a>
        <a href="../index.html#authors">作者</a>
        <a href="../originals.html" class="active">本站影评</a>
        <a href="../books.html">文集</a>
        <a href="../index.html#disclaimer">关于</a>
      </nav>
    </div>
  </header>
  <main>
    <div class="container">
      <a href="../film.html?id={fid}" class="back-link">← 《{film}》</a>
    </div>
    <section class="film-hero reveal">
      <div class="container">
        <div class="title-block">
          <h1>{title}</h1>
          <div class="en-title">《{film}》{en_suffix}</div>
        </div>
      </div>
    </section>
    <div class="container">
      <article class="review-article reveal reveal-1">
        {poster_tag}<div class="review-meta mono">{meta_line} · 道影 · 本站原创<span id="busuanzi_container_page_pv" style="display:none"> · 阅读 <span id="busuanzi_value_page_pv"></span> 次</span></div>
{body}
{series_nav}        <div class="review-footnote">
          本文为"光影与信仰"原创影评，以基督信仰的眼光读电影。所引圣经经文采用和合本。
          {figure_note}欢迎链接分享；转载请注明出处。
          <a class="footnote-back" href="../film.html?id={fid}">← 返回《{film}》影片页</a>
        </div>
      </article>
    </div>
  </main>
  <footer>
    <div class="container">
      <span class="mono">光影与信仰 · 导读索引站</span>
      <span class="mono">不搬运原文 · 仅作路标</span>
      <span class="mono" id="busuanzi_container_site_uv" style="display:none">访客 <span id="busuanzi_value_site_uv"></span> · 浏览 <span id="busuanzi_value_site_pv"></span></span>
    </div>
  </footer>
  <script defer src="https://events.vercount.one/js"></script>
</body>
</html>
"""


def series_nav(registry, rid):
    """与 app.js seriesNavHtml 同构：同一 series 的各篇导航（页面在 review/ 下，链接同目录）。"""
    series = registry[rid].get("series")
    if not series:
        return ""
    parts = sorted(((k, v) for k, v in registry.items() if v.get("series") == series),
                   key=lambda kv: kv[1].get("part", 0))
    items = []
    for sid, x in parts:
        label = esc(f"{x['partLabel']} · {x['title']}" if x.get("partLabel") else x["title"])
        items.append(f'<li class="current"><span>{label}</span></li>' if sid == rid
                     else f'<li><a href="{sid}.html">{label}</a></li>')
    return (f'        <nav class="series-nav">\n          <div class="series-kicker">{esc(series)} · 共 {len(parts)} 篇</div>\n'
            f'          <ol>{"".join(items)}</ol>\n        </nav>\n')


def main():
    registry = load_registry()
    posters = load_posters()
    films = load_films()
    os.makedirs(OUT_DIR, exist_ok=True)
    for rid, meta in registry.items():
        # 注册表键为影评 id；系列子篇用 filmId 指向所属影片
        fid = meta.get("filmId", rid)
        film = films.get(fid)
        if not film:
            print(f"!! data.js 中无 {fid}，跳过")
            continue
        raw = open(os.path.join(ROOT, "original-reviews", f"{rid}.md"), encoding="utf-8").read()
        fm, body = parse_front_matter(raw)
        title = meta["title"]
        first_para = next((b.strip() for b in re.split(r"\n{2,}", body)
                           if b.strip() and not b.strip().startswith(("#", "!["))), "")
        sub = " · ".join(x for x in [film["titleEn"], film["year"], film["director"]] if x)
        # 分享卡片副标题优先用注册表单篇简介（系列子篇），其次用影片简介，无简介时退回正文首段
        summary_text = meta.get("blurb") or film["summary"]
        desc = html.escape(f"《{film['title']}》：{summary_text}" if summary_text else f"《{film['title']}》（{sub}）本站原创影评：{first_para[:90]}…", quote=True)
        url = f"{SITE_URL}/review/{rid}.html"
        og_image = ""
        if posters.get(fid):
            og_image = (f'  <meta property="og:image" content="{SITE_URL}/posters/{posters[fid]}" />\n'
                        f'  <meta name="twitter:card" content="summary" />\n')
        poster_tag = ""
        if posters.get(fid):
            poster_tag = (f'<img class="review-poster" src="../posters/{posters[fid]}" '
                          f'alt="《{esc(film["title"])}》海报（低分辨率，仅作影片标识）" />\n        ')
        body_html = md_to_html(body)
        figure_note = ('文中配图为低分辨率剧照或取景地照片，仅作评论配图（合理使用），版权归属见各图注；'
                       '如权利方提出异议，请<a href="https://github.com/ferryzhou/christian-film-reviews/issues" target="_blank" rel="noopener">联系我们</a>，本站将及时移除。\n          '
                       if "<figure>" in body_html else "")
        meta_line = " · ".join(x for x in [film["year"], film["director"],
                                           fm.get("style") or meta.get("style"),
                                           fm.get("date") or meta.get("date")] if x)
        page = PAGE.format(
            title=esc(title), desc=desc, url=url, og_image=og_image, fid=fid,
            site_url=SITE_URL.rstrip("/"),
            film=esc(film["title"]),
            en_suffix=f" · {esc(film['titleEn'])}" if film["titleEn"] else "",
            poster_tag=poster_tag, meta_line=esc(meta_line),
            body=body_html, figure_note=figure_note,
            series_nav=series_nav(registry, rid),
        )
        out = os.path.join(OUT_DIR, f"{rid}.html")
        open(out, "w", encoding="utf-8").write(page)
        print(f"生成 review/{rid}.html")
    for fn in sorted(os.listdir(OUT_DIR)):
        if fn.endswith(".html") and fn[:-5] not in registry:
            os.remove(os.path.join(OUT_DIR, fn))
            print(f"移除过期静态页 review/{fn}")
    if SITE_URL.rstrip("/") == "https://daoying.org":
        write_sitemap(registry)
        write_rss(registry, films)
    print(f"完成，共 {len(registry)} 篇。")


def write_sitemap(registry):
    """生成根目录 sitemap.xml（仅在主站域名下生成，避免镜像构建覆盖）。"""
    base = SITE_URL.rstrip("/")
    urls = [
        (f"{base}/", ""),
        (f"{base}/originals.html", ""),
        (f"{base}/books.html", ""),
    ]
    for rid, meta in registry.items():
        urls.append((f"{base}/review/{rid}.html", meta.get("date", "")))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{html.escape(loc)}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{html.escape(lastmod)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"生成 sitemap.xml（{len(urls)} 个链接）")


def write_rss(registry, films):
    """生成根目录 feed.xml（RSS 2.0，仅在主站域名下生成）。"""
    base = SITE_URL.rstrip("/")
    tz = timezone(timedelta(hours=8))

    def rfc2822(date_str):
        dt = (datetime.strptime(date_str, "%Y-%m-%d").replace(hour=12, tzinfo=tz)
              if date_str else datetime.now(tz))
        return format_datetime(dt)

    items = sorted(registry.items(), key=lambda kv: kv[1].get("part", 0))
    items.sort(key=lambda kv: kv[1].get("date", ""), reverse=True)
    last_build = rfc2822(items[0][1].get("date", "")) if items else format_datetime(datetime.now(tz))

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/">',
        "  <channel>",
        "    <title>光影与信仰 · 本站影评</title>",
        f"    <link>{html.escape(base + '/originals.html')}</link>",
        f'    <atom:link href="{html.escape(base + "/feed.xml")}" rel="self" type="application/rss+xml" />',
        "    <description>光影与信仰原创基督信仰影评（署名：道影）：以基督信仰的眼光进入电影的叙事与细节。</description>",
        "    <language>zh-CN</language>",
        f"    <lastBuildDate>{last_build}</lastBuildDate>",
    ]
    for rid, meta in items:
        fid = meta.get("filmId", rid)
        film = films.get(fid)
        if not film:
            continue
        part_suffix = f" · {meta['partLabel']}" if meta.get("partLabel") else ""
        item_title = f"{meta['title']}（《{film['title']}》{part_suffix}）"
        link = f"{base}/review/{rid}.html"
        desc_text = f"《{film['title']}》：{meta.get('blurb') or film['summary']}"
        lines.extend([
            "    <item>",
            f"      <title>{html.escape(item_title)}</title>",
            f"      <link>{html.escape(link)}</link>",
            f'      <guid isPermaLink="true">{html.escape(link)}</guid>',
            f"      <pubDate>{rfc2822(meta.get('date', ''))}</pubDate>",
            "      <dc:creator>道影</dc:creator>",
            f"      <description>{html.escape(desc_text)}</description>",
            "    </item>",
        ])
    lines.extend(["  </channel>", "</rss>"])
    with open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"生成 feed.xml（{len(items)} 篇文章）")


if __name__ == "__main__":
    main()
