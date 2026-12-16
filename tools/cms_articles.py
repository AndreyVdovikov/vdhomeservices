"""Articles written in the /admin/ editor live as JSON in content/articles/<slug>.json.
This module turns them into the same dicts as the hand-written ARTICLES in articles_data.py.

JSON fields: slug, title, lead, date (YYYY-MM-DD), hero (file in /images/), hero_alt,
             body (simple markup, see render_body), faq ([[question, answer], ...]).
Body markup: blank line = new paragraph, "## " heading, "### " subheading, "- " list,
             **bold**, *italic*, [text](url), and [[fig file | alt | caption]] for photos.
"""
import glob, html, json, os, re

_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
_OK_URL = re.compile(r'^(https?://|/|tel:|sms:|mailto:|#)')

def _slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-') or 'section'

def _inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])', r'<em>\1</em>', t)
    def link(m):
        url = html.unescape(m.group(2)).strip()
        if not _OK_URL.match(url):
            return m.group(1)
        ext = ' target="_blank" rel="noopener"' if url.startswith('http') else ''
        return f'<a href="{html.escape(url, quote=True)}"{ext}>{m.group(1)}</a>'
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)
    return t.replace('\n', '<br>')

def render_body(text):
    """Return (html, toc) for the simple markup."""
    blocks = re.split(r'\n\s*\n', text.replace('\r\n', '\n').strip())
    out, toc, used = [], [], set()
    for b in blocks:
        b = b.strip()
        if not b:
            continue
        if re.fullmatch(r'\[\[(fig|gal) [^\]]+\]\]', b):
            out.append(b)
        elif b.startswith('## '):
            title = b[3:].strip()
            sid, n = _slug(title), 2
            while sid in used:
                sid = f'{_slug(title)}-{n}'; n += 1
            used.add(sid)
            toc.append((sid, title))
            out.append(f'<h2 id="{sid}">{html.escape(title, quote=False)}</h2>')
        elif b.startswith('### '):
            out.append(f'<h3>{html.escape(b[4:].strip(), quote=False)}</h3>')
        elif all(l.lstrip().startswith(('- ', '* ')) for l in b.split('\n')):
            items = ''.join(f'<li>{_inline(l.lstrip()[2:])}</li>' for l in b.split('\n'))
            out.append(f'<ul>{items}</ul>')
        else:
            out.append(f'<p>{_inline(b)}</p>')
    return '\n'.join(out), toc

def load(articles):
    existing = {a['slug'] for a in articles}
    for path in sorted(glob.glob(os.path.join(_ROOT, 'content', 'articles', '*.json'))):
        try:
            d = json.load(open(path, encoding='utf-8'))
            slug = re.sub(r'[^a-z0-9-]', '', d['slug'].lower())
            if not slug or slug in existing:
                continue
            body, toc = render_body(d.get('body', ''))
            faq = [(q.strip(), a.strip()) for q, a in d.get('faq', []) if q.strip() and a.strip()]
            parts = []
            if len(toc) >= 3:
                parts.append('<div class="post-toc" role="navigation" aria-label="In this article"><b>In this article</b>{toc}</div>')
            parts.append(body)
            if faq:
                toc.append(('faq', 'FAQ'))
                parts.append('<h2 id="faq">FAQ</h2>\n<div class="sp-faq">{faq}</div>')
            title = d['title'].strip()
            articles.append(dict(
                slug=slug, title=title, h1=html.escape(title, quote=False),
                desc=(d.get('desc') or d['lead']).strip(), lead=d['lead'].strip(),
                date=d['date'], hero=d['hero'], hero_alt=d.get('hero_alt') or title,
                service=d.get('service', 'handyman'), toc=toc, faq=faq, body='\n'.join(parts)))
            existing.add(slug)
        except Exception as e:  # a broken draft must never break the whole site build
            print('skipped', path, e)
