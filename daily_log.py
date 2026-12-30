"""Daily builder log for English /new/ (weekdays; started Nov 2, 2026).

Reads one JSON file per day from content/daily-log/YYYY-MM-DD.json (schema and routine steps:
content/daily-log/README.md), validates it, then, after build.py has written the site:
  - inserts the 'Daily builder log' section (note, Deadlines strip, dated days, newest first) at the top of
    site/new/index.html, above the release list, and a <link rel="alternate"> to the daily feed in its <head>
  - writes site/new/daily.xml (RSS 2.0, one item per day, linking to the day's dated anchor)
  - appends the section's styles to site/style.css
  - inserts the "What Broke This Week: fixes" block (content/wbtw-fixes.json) above the daily log on English
    /new/, and after the lede on pt-BR and es /new/; each episode entry gets its own anchor (e.g. #fix-ep6)
The daily log itself stays English-only; only the WBTW fixes block is mirrored to pt-BR and es. Deadlines that have passed (before today in Pacific Time)
are dropped from the Deadlines strip at build time; set DAILY_LOG_TODAY=YYYY-MM-DD to preview another date.
"""
import os, re, json, glob, html
from datetime import datetime, date
from email.utils import format_datetime
from zoneinfo import ZoneInfo

PT = ZoneInfo("America/Los_Angeles")
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "content", "daily-log")
TYPES = ("Breaking change", "Deadline", "Price change", "New release")
TYPE_COLOR = {"Breaking change": "#b42318", "Deadline": "#c08a00", "Price change": "#0b5cad", "New release": "#1d6b34"}
NO_CHANGES = "No verified changes today."
NOTE = "Updated on weekdays. Only verified breaking changes, deadlines, price changes and new releases."
FEED_PATH = "new/daily.xml"
FEED_TITLE = "Tool Use Cases: Daily builder log"
CHECKED_RE = re.compile(r"^(0[1-9]|1[0-2]):[0-5]\d (AM|PM)$")
ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
CSS = """
.dl{background:#fff;border:1px solid #ddd;border-radius:8px;padding:6px 18px 12px;margin:18px 0 26px}.dl>h2{margin:14px 0 4px}
.dl-note{background:#f1f8f3;border-left:3px solid #1d6b34;padding:6px 12px;margin:8px 0;font-size:.95rem}
.dl-deadlines{background:#fffaf0;border:1px solid #ecd9a8;border-radius:8px;padding:8px 14px;margin:12px 0}.dl-deadlines h3{margin:2px 0 4px;font-size:1rem}.dl-deadlines ul{margin:4px 0;padding-left:20px}.dl-deadlines li{margin:3px 0}
.dl-day{border-top:1px solid #e3e3e3;margin-top:14px;padding-top:4px}.dl-day h3{font-size:1.12rem;margin:10px 0 6px}.dl-perma{font-size:.85rem;font-weight:400;margin-left:6px}
.dl-items{list-style:none;padding:0;margin:0}.dl-items li{margin-bottom:10px}.dl-items .badge{margin:0 6px 4px 0}.dl-test{font-size:.95rem}
"""

def e(s): return html.escape(str(s))
def x(s): return html.escape(str(s), quote=False)
def iso_date(s): return datetime.strptime(s, "%Y-%m-%d").date()
def mdy(d): return f"{MONTHS[d.month-1]} {d.day}, {d.year}"
def long_date(d): return f"{d.strftime('%A')}, {mdy(d)}"
def today_pt():
    o = os.environ.get("DAILY_LOG_TODAY")
    return iso_date(o) if o else datetime.now(PT).date()
def checked_dt(d, hhmm):  # PT wall-clock time on day d -> aware datetime
    return datetime.strptime(f"{d.isoformat()} {hhmm}", "%Y-%m-%d %I:%M %p").replace(tzinfo=PT)

def _fail(fn, msg): raise ValueError(f"daily log {os.path.basename(fn)}: {msg}")

def load(uc_titles):
    """Return validated days, newest first."""
    days = []
    for fn in sorted(glob.glob(os.path.join(DATA, "*.json"))):
        stem = os.path.basename(fn)[:-5]
        if not ISO_RE.match(stem): _fail(fn, "file name must be YYYY-MM-DD.json")
        raw = open(fn, encoding="utf-8").read()
        if "surroach" in raw.lower(): _fail(fn, "personal surname must not appear on the site")
        d = json.loads(raw)
        if d.get("date") != stem: _fail(fn, f'"date" must equal the file name ({stem})')
        day = iso_date(stem)
        items = d.get("items", [])
        if d.get("no_changes"):
            if items: _fail(fn, '"no_changes": true days must have no items')
            if not CHECKED_RE.match(d.get("checked", "")): _fail(fn, '"checked" must look like "09:30 AM" (Pacific Time)')
        else:
            if not 1 <= len(items) <= 15: _fail(fn, f"a day needs 1-15 items (found {len(items)}), or use \"no_changes\": true")
            for i, it in enumerate(items, 1):
                for k in ("type", "tool", "what", "source_url", "source_name", "checked", "test"):
                    if not str(it.get(k, "")).strip(): _fail(fn, f"item {i} is missing \"{k}\"")
                if it["type"] not in TYPES: _fail(fn, f"item {i} type must be one of {TYPES}")
                if "\n" in it["what"] or len(it["what"]) > 260: _fail(fn, f"item {i} \"what\" must be one line (max 260 characters)")
                if not it["source_url"].startswith("https://") or "tools.lalipublications.com" in it["source_url"]:
                    _fail(fn, f"item {i} source_url must be an official https source")
                if not CHECKED_RE.match(it["checked"]): _fail(fn, f'item {i} "checked" must look like "09:30 AM" (Pacific Time)')
                if it.get("use_case") and it["use_case"] not in uc_titles: _fail(fn, f"item {i} use_case {it['use_case']!r} is not a use-case slug")
                dls = it.get("deadlines", [])
                if it["type"] == "Deadline" and not dls: _fail(fn, f"item {i} is a Deadline but has no \"deadlines\" entry")
                for dl in dls:
                    if not ISO_RE.match(dl.get("date", "")) or not dl.get("label"): _fail(fn, f"item {i} deadlines need \"date\" (YYYY-MM-DD) and \"label\"")
        days.append({"date": day, "preview": bool(d.get("preview")), "no_changes": bool(d.get("no_changes")), "checked": d.get("checked"), "items": items})
    return sorted(days, key=lambda d: d["date"], reverse=True)

def upcoming_deadlines(days, today):
    seen, out = set(), []
    for day in days:
        for it in day["items"]:
            for dl in it.get("deadlines", []):
                dd = iso_date(dl["date"])
                key = (it["tool"], dl["date"], dl["label"])
                if dd >= today and key not in seen:  # passed deadlines drop out at build time
                    seen.add(key); out.append((dd, it, dl, day["date"]))
    return sorted(out, key=lambda t: (t[0], t[1]["tool"]))

def item_html(it, uc_titles):
    c = TYPE_COLOR[it["type"]]
    fits = f' · Fits: <a href="../use-cases/{it["use_case"]}/">{e(uc_titles[it["use_case"]])}</a>' if it.get("use_case") else ""
    return (f'<li class="card"><span class="badge" style="background:{c}">{e(it["type"])}</span><b>{e(it["tool"])}</b>: {e(it["what"])}'
            f'<p class="dl-test"><b>Test for this:</b> {e(it["test"])}</p>'
            f'<p><small>Source: <a href="{e(it["source_url"])}" rel="noopener" target="_blank">{e(it["source_name"])}</a> · Checked {e(it["checked"])} PT{fits}</small></p></li>')

def section_html(days, today, uc_titles, base):
    ups = upcoming_deadlines(days, today)
    strip = "".join(f'<li><b><time datetime="{dd.isoformat()}">{mdy(dd)}</time></b>: {e(it["tool"])}, {e(dl["label"])} <small>(<a href="#{src.isoformat()}">log</a> · <a href="{e(it["source_url"])}" rel="noopener" target="_blank">source</a>)</small></li>' for dd, it, dl, src in ups) \
            or '<li class="muted">No upcoming dated deadlines in the log.</li>'
    out = [f'<section class="dl" id="daily-log" aria-labelledby="daily-log-h">',
           f'<h2 id="daily-log-h">Daily builder log</h2>',
           f'<p class="dl-note">{e(NOTE)}</p>',
           f'<p class="muted"><small>Each item is checked against the tool\'s official changelog, docs or pricing page, with the time we checked it (Pacific Time). Published by Lali Publications. No sponsored items. <a href="{base}{FEED_PATH}">RSS feed for the daily log</a></small></p>',
           f'<div class="dl-deadlines" id="deadlines"><h3>Deadlines</h3><ul>{strip}</ul><p class="muted"><small>Upcoming dated deadlines from the log, soonest first. Passed deadlines drop off automatically.</small></p></div>']
    for day in days:
        a = day["date"].isoformat()
        tag = ' <span class="badge" style="background:#555">Format preview</span>' if day["preview"] else ""
        out.append(f'<article class="dl-day" id="{a}" aria-label="Daily builder log, {mdy(day["date"])}"><h3><time datetime="{a}">{long_date(day["date"])}</time>{tag} <a class="dl-perma" href="#{a}">Permalink</a></h3>')
        if day["preview"]:
            out.append('<p class="muted"><small>Format preview, checked before the daily log started on Nov 2, 2026.</small></p>')
        if day["no_changes"]:
            out.append(f'<p>{NO_CHANGES} <small class="muted">Checked {e(day["checked"])} PT</small></p>')
        else:
            out.append('<ul class="dl-items">' + "".join(item_html(it, uc_titles) for it in day["items"]) + '</ul>')
        out.append('</article>')
    out.append('</section>')
    return "\n".join(out)

def day_pubdate(day):
    times = [day["checked"]] if day["no_changes"] else [it["checked"] for it in day["items"]]
    return max(checked_dt(day["date"], t) for t in times)

def feed_xml(days, base):
    items = []
    for day in days:
        url = f'{base}new/#{day["date"].isoformat()}'
        title = f'Daily builder log: {mdy(day["date"])}' + (" (format preview)" if day["preview"] else "")
        if day["no_changes"]:
            desc = NO_CHANGES
        else:
            desc = " | ".join(f'{it["type"]}: {it["tool"]}: {it["what"]} Test for this: {it["test"]} Source: {it["source_url"]} (checked {it["checked"]} PT)' for it in day["items"])
        items.append(f'  <item><title>{x(title)}</title><link>{url}</link><guid isPermaLink="true">{url}</guid><pubDate>{format_datetime(day_pubdate(day))}</pubDate><category>Daily builder log</category><description>{x(desc)}</description></item>\n')
    last = format_datetime(day_pubdate(days[0])) if days else ""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{x(FEED_TITLE)}</title>
  <link>{base}new/#daily-log</link>
  <atom:link href="{base}{FEED_PATH}" rel="self" type="application/rss+xml"/>
  <description>{x(NOTE)} Published by Lali Publications.</description>
  <language>en</language>
  <lastBuildDate>{last}</lastBuildDate>
{"".join(items)}</channel>
</rss>
"""

# ---- "What Broke This Week: fixes" block (English, pt-BR and es /new/) ----
# Data: content/wbtw-fixes.json. One entry per published episode; each entry's "id" is its anchor on /new/
# (for example /new/#fix-ep6). To register a new episode, add an entry (see content/WBTW-FIXES.md).
WBTW_FILE = os.path.join(HERE, "content", "wbtw-fixes.json")
WBTW_LOCALES = {"": "en", "pt/": "pt", "es/": "es"}
WBTW_ID_RE = re.compile(r"^(?:fix|news)-[a-z0-9]+(?:-[a-z0-9]+)*$")
WBTW_LABELS = {
    "en": {"news": "News", "action": "What builders should do", "error": "Error", "problem": "Problem", "fix": "Fix", "watch": "Watch the episode", "source": "Source", "sources": "Sources", "permalink": "Permalink"},
    "pt": {"news": "Notícia", "action": "O que os desenvolvedores devem fazer", "error": "Erro", "problem": "Problema", "fix": "Correção", "watch": "Assista ao episódio", "source": "Fonte", "sources": "Fontes", "permalink": "Link permanente"},
    "es": {"news": "Noticia", "action": "Qué deben hacer los desarrolladores", "error": "Error", "problem": "Problema", "fix": "Solución", "watch": "Mira el episodio", "source": "Fuente", "sources": "Fuentes", "permalink": "Enlace permanente"},
}
MONTHS_PT = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
MONTHS_ES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]

def wbtw_date(d, lang):
    if lang == "pt": return f"{d.day} de {MONTHS_PT[d.month-1]} de {d.year}"
    if lang == "es": return f"{d.day} de {MONTHS_ES[d.month-1]} de {d.year}"
    return mdy(d)

def load_wbtw():
    if not os.path.exists(WBTW_FILE): return None
    raw = open(WBTW_FILE, encoding="utf-8").read()
    low = raw.lower()
    if "surroach" in low: raise ValueError("wbtw-fixes.json: personal surname must not appear on the site")
    if "stripe" in low: raise ValueError("wbtw-fixes.json: must not mention Stripe")
    if "utm_" in low: raise ValueError("wbtw-fixes.json: no tracking parameters in links")
    d = json.loads(raw)
    langs = ("en", "pt", "es")
    for k in ("heading", "intro"):
        for L in langs:
            if not str(d.get(k, {}).get(L, "")).strip(): raise ValueError(f'wbtw-fixes.json: "{k}" needs "{L}"')
    seen = set()
    for i, ep in enumerate(d.get("episodes", []), 1):
        a = ep.get("id", "")
        if not WBTW_ID_RE.match(a): raise ValueError(f'wbtw-fixes.json entry {i}: "id" must look like "fix-ep7"')
        if a in seen: raise ValueError(f"wbtw-fixes.json entry {i}: duplicate id {a}")
        seen.add(a)
        if not ISO_RE.match(ep.get("published", "")): raise ValueError(f'wbtw-fixes.json {a}: "published" must be YYYY-MM-DD')
        iso_date(ep["published"])
        if ep.get("break_kind") not in ("error", "problem", "news"): raise ValueError(f'wbtw-fixes.json {a}: "break_kind" must be "error" or "problem"')
        for k in ("label", "break", "fix"):
            v = ep.get(k, {})
            if not isinstance(v, dict) or not str(v.get("en", "")).strip(): raise ValueError(f'wbtw-fixes.json {a}: "{k}" needs "en"')
            # pt/es are optional: a missing one falls back to English (use this for exact English error strings)
        if not str(ep.get("tool", "")).strip(): raise ValueError(f'wbtw-fixes.json {a}: "tool" is required')
        v = ep.get("video_url", "")
        if not ("video_url" in ep and v == "") and not (v.startswith("https://youtu.be/") or v.startswith("https://www.youtube.com/")):
            raise ValueError(f'wbtw-fixes.json {a}: "video_url" must be an https YouTube link')
        for src in ep.get("sources", []):
            u = src.get("url", "")
            if not (u.startswith("https://") or (u.startswith("#") and u[1:] in {x.get("id") for x in d["episodes"]})):
                raise ValueError(f"wbtw-fixes.json {a}: source url must be https or an anchor of another entry here")
            if not str(src.get("name", {}).get("en", "")).strip(): raise ValueError(f'wbtw-fixes.json {a}: source "name" needs "en"')
    return d

def wbtw_t(v, lang): return v.get(lang) or v["en"]

WBTW_SUBSCRIBE = {
    "en": ("Watch and subscribe to What Broke This Week on YouTube", " for same-day breaking AI tool fixes — editorial, unpaid, no sponsors."),
    "pt": ("Assista ao What Broke This Week no YouTube e inscreva-se", " para receber, no mesmo dia, soluções para problemas urgentes em ferramentas de IA — conteúdo editorial, não pago, sem patrocinadores."),
    "es": ("Mira What Broke This Week en YouTube y suscríbete", " para conocer el mismo día soluciones a problemas urgentes de herramientas de IA — contenido editorial, sin pago y sin patrocinadores."),
}

def wbtw_html(d, lang):
    L = WBTW_LABELS[lang]
    sub_link, sub_rest = WBTW_SUBSCRIBE[lang]
    out = ['<section class="dl wbtw" id="wbtw-fixes" aria-labelledby="wbtw-fixes-h">',
           f'<h2 id="wbtw-fixes-h">{e(wbtw_t(d["heading"], lang))}</h2>',
           f'<p class="wbtw-subscribe"><a href="https://www.youtube.com/@lalipublications">{e(sub_link)}</a>{e(sub_rest)}</p>',
           f'<p class="muted"><small>{e(wbtw_t(d["intro"], lang))}</small></p>',
           '<ul class="wbtw-list">']
    # Newest published date first; for the same date, the later-added entry comes first.
    for ep in sorted(reversed(d["episodes"]), key=lambda ep: ep["published"], reverse=True):
        a = ep["id"]
        pub = iso_date(ep["published"])
        kind = L[ep["break_kind"]]
        links = [f'<a href="{e(ep["video_url"])}" rel="noopener" target="_blank">{e(L["watch"])}</a>']
        if not ep["video_url"]: links = []
        fix_label = L["action"] if ep["break_kind"] == "news" else L["fix"]
        srcs = []
        for src in ep.get("sources", []):
            ext = ' rel="noopener" target="_blank"' if src["url"].startswith("https://") else ""
            srcs.append(f'<a href="{e(src["url"])}"{ext}>{e(wbtw_t(src["name"], lang))}</a>')
        out.append(
            f'<li class="wbtw-ep" id="{a}">'
            f'<p class="wbtw-head"><b>{e(wbtw_t(ep["label"], lang))}</b> · {e(ep["tool"])} · <time datetime="{pub.isoformat()}">{wbtw_date(pub, lang)}</time>'
            f' <a class="dl-perma" href="#{a}">{e(L["permalink"])}</a></p>'
            f'<p><b>{e(kind)}:</b> {e(wbtw_t(ep["break"], lang))}</p>'
            f'<p><b>{e(fix_label)}:</b> {e(wbtw_t(ep["fix"], lang))}</p>'
            f'<p><small>{" · ".join(links + ([f'{e(L["sources"] if len(srcs) > 1 else L["source"])}: ' + " · ".join(srcs)] if srcs else []))}</small></p></li>')
    out += ['</ul>', '</section>']
    return "\n".join(out)

WBTW_CSS = """
.wbtw-list{list-style:none;padding:0;margin:6px 0 0}.wbtw-ep{border-top:1px solid #e3e3e3;padding:8px 0 4px;scroll-margin-top:12px}.wbtw-ep p{margin:3px 0}.wbtw-head{font-size:1.02rem}
.wbtw-subscribe{background:#eef4fb;border:1px solid #cbdcef;border-radius:8px;padding:8px 12px;margin:8px 0;color:#1d1d1f;font-size:.95rem;overflow-wrap:anywhere}.wbtw-subscribe a{color:#0b4f96;font-weight:700;text-decoration:underline}.wbtw-subscribe a:focus-visible{outline:3px solid #1d2a36;outline-offset:3px}
"""

def build(out, base, uc_titles):
    days = load(uc_titles)
    if days:
      page = os.path.join(out, "new", "index.html")
      s = open(page, encoding="utf-8").read()
      feed_link = f'<link rel="alternate" type="application/rss+xml" title="Tool Use Cases" href="{base}feed.xml">'
      assert feed_link in s, "daily_log: /new/ <head> changed; update the feed link insertion in daily_log.build"
      s = s.replace(feed_link, feed_link + f'<link rel="alternate" type="application/rss+xml" title="{e(FEED_TITLE)}" href="{base}{FEED_PATH}">', 1)
      anchor = re.search(r'<h1>New releases &amp; trending</h1><p class="lede">.*?</p>\n', s)
      assert anchor, "daily_log: /new/ layout changed; update the section insertion point in daily_log.build"
      s = s[:anchor.end()] + section_html(days, today_pt(), uc_titles, base) + "\n" + s[anchor.end():]
      open(page, "w", encoding="utf-8").write(s)
      open(os.path.join(out, FEED_PATH), "w", encoding="utf-8").write(feed_xml(days, base))
    # What Broke This Week fixes: above the daily log in English, after the lede on pt-BR and es /new/.
    w = load_wbtw()
    if w and w.get("episodes"):
        for prefix, lang in WBTW_LOCALES.items():
            p = os.path.join(out, prefix, "new", "index.html")
            if not os.path.exists(p): continue
            t = open(p, encoding="utf-8").read()
            m = re.search(r'<h1>.*?</h1><p class="lede">.*?</p>\n', t, re.S)
            assert m, f"daily_log: /{prefix}new/ layout changed; update the WBTW fixes insertion point"
            t = t[:m.end()] + wbtw_html(w, lang) + "\n" + t[m.end():]
            open(p, "w", encoding="utf-8").write(t)
    css = os.path.join(out, "style.css")
    c = open(css, encoding="utf-8").read()
    if ".dl{" not in c: open(css, "a", encoding="utf-8").write(CSS)
    if w and w.get("episodes") and ".wbtw-list{" not in c: open(css, "a", encoding="utf-8").write(WBTW_CSS)
