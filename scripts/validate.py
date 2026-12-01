"""Validate the generated Pages artifact; no third-party Python packages required.

External URLs are deliberately not requested: their downtime must not prevent
publication. Only the site structure and its own links are checked here.
"""
import json
import os
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path('_site').resolve()
ORIGIN = os.environ['SITE_ORIGIN'].rstrip('/')
BASE = os.environ.get('SITE_BASE_PATH', '').rstrip('/')
HOME = ORIGIN + BASE + '/'
ERRORS = []


def require(condition, message):
    if not condition:
        ERRORS.append(message)


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__(convert_charrefs=True)
        self.file = file
        self.title_count = 0
        self.h1_count = 0
        self.article_count = 0
        self.canonical = []
        self.meta = {}
        self.links = []
        self.ids = set()
        self.ld = []
        self.ld_buffer = None
        self.feed(file.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'title':
            self.title_count += 1
        elif tag == 'h1':
            self.h1_count += 1
        elif tag == 'article' and 'article' in attrs.get('class', '').split():
            self.article_count += 1
        elif tag == 'meta':
            self.meta[attrs.get('name') or attrs.get('property')] = attrs.get('content', '')
        elif tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.ld_buffer = []
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical.append(attrs.get('href', ''))
        if tag in ('a', 'link') and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag in ('img', 'script') and attrs.get('src'):
            self.links.append(attrs['src'])

    def handle_endtag(self, tag):
        if tag == 'script' and self.ld_buffer is not None:
            self.ld.append(''.join(self.ld_buffer))
            self.ld_buffer = None

    def handle_data(self, data):
        if self.ld_buffer is not None:
            self.ld_buffer.append(data)


def public_url(file):
    path = file.relative_to(ROOT).as_posix()
    if path == 'index.html':
        path = ''
    elif path.endswith('/index.html'):
        path = path[:-len('index.html')]
    return HOME + path


def local_file(url):
    parts = urlsplit(url)
    if parts.scheme not in ('http', 'https') or parts.netloc != urlsplit(ORIGIN).netloc:
        return None
    path = unquote(parts.path)
    if not (path == BASE or path.startswith(BASE + '/')):
        return None  # Another site on the same GitHub Pages host.
    file = (ROOT / path[len(BASE):].lstrip('/')).resolve()
    if not file.is_relative_to(ROOT):
        return None
    if file.is_dir() or path.endswith('/'):
        file = file / 'index.html'
    return file


def main():
    if not ROOT.is_dir():
        raise SystemExit('Jekyll did not produce _site')
    required = ['index.html', '404.html', 'robots.txt', 'sitemap.xml', 'assets/site.css']
    for path in required:
        require((ROOT / path).is_file(), f'Missing output: {path}')
    pages = {f: Page(f) for f in sorted(ROOT.rglob('*.html'))}
    posts = {f: p for f, p in pages.items() if p.article_count}
    expected = set()
    for source in sorted(Path('_posts').glob('*.md')):
        match = re.fullmatch(r'\d{4}-\d{2}-\d{2}-([a-z0-9]+(?:-[a-z0-9]+)*)\.md', source.name)
        require(match is not None, f'Use YYYY-MM-DD-lowercase-slug.md: {source.name}')
        if match:
            target = ROOT / 'articles' / match.group(1) / 'index.html'
            require(target not in expected, f'Duplicate article slug: {match.group(1)}')
            expected.add(target)
    require(set(posts) == expected, f'Article output mismatch: missing {sorted(str(p.relative_to(ROOT)) for p in expected-set(posts))}; unexpected {sorted(str(p.relative_to(ROOT)) for p in set(posts)-expected)}')
    for file, page in pages.items():
        url = public_url(file)
        name = file.relative_to(ROOT)
        require(page.title_count == 1, f'{name}: expected one HTML title')
        require(page.h1_count == 1, f'{name}: expected one H1 (do not put the title again in the Markdown body)')
        require(page.canonical == [url], f'{name}: canonical {page.canonical!r} != {url}')
        require(bool(page.meta.get('description')), f'{name}: missing description')
        require(bool(page.meta.get('author')), f'{name}: missing author')
        require(len(page.ld) == 1, f'{name}: expected one JSON-LD block')
        for raw in page.ld:
            try:
                data = json.loads(raw)
                if file in posts:
                    require(data.get('@type') == 'Article', f'{name}: not Article structured data')
                    require(data.get('url') == url, f'{name}: structured data URL mismatch')
                    require(bool(data.get('headline')) and bool(data.get('datePublished')), f'{name}: missing Article metadata')
            except (ValueError, TypeError, AttributeError) as exc:
                require(False, f'{name}: invalid JSON-LD: {exc}')
        for href in page.links:
            absolute = urljoin(url, href)
            target = local_file(absolute)
            if target is None:
                continue
            require(target.is_file(), f'{name}: missing internal link {href}')
            fragment = unquote(urlsplit(absolute).fragment)
            if fragment and target in pages:
                require(fragment in pages[target].ids, f'{name}: missing anchor {href}')
    index = pages.get(ROOT / 'index.html')
    if index:
        linked = {urljoin(HOME, href) for href in index.links}
        require(all(public_url(f) in linked for f in posts), 'Home page omits one or more articles')
    sitemap = ROOT / 'sitemap.xml'
    if sitemap.exists():
        try:
            root = ET.parse(sitemap).getroot()
            ns = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
            urls = [el.text for el in root.findall('s:url/s:loc', ns)]
            require(set(urls) == {HOME, *(public_url(f) for f in posts)}, f'Sitemap URL mismatch: {urls!r}')
            require(len(urls) == len(set(urls)), 'Duplicate sitemap URL')
        except ET.ParseError as exc:
            require(False, f'Invalid sitemap XML: {exc}')
    robots = ROOT / 'robots.txt'
    if robots.exists():
        require(f'Sitemap: {HOME}sitemap.xml' in robots.read_text(encoding='utf-8'), 'robots.txt sitemap URL mismatch')
    for name in ('_config.yml', 'scripts', 'README.md', '.github', '_posts'):
        require(not (ROOT / name).exists(), f'Internal source unintentionally included in deployed site: {name}')
    if ERRORS:
        raise SystemExit('\n'.join(['Site validation failed:', *(' - ' + e for e in ERRORS)]))
    print(f'Validated {len(posts)} article(s), {len(pages)} HTML pages, internal links, canonical URLs, structured data, robots.txt and sitemap.')


if __name__ == '__main__':
    main()
