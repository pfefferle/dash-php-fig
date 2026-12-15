"""The recommendations and bylaws of the PHP-FIG."""

import glob, os, re
from html import escape
import yaml
from .common import CACHE, Page, clone, read
from .markdown import render

DOCSET = 'PHP-FIG'
SITE = 'https://www.php-fig.org/'
GITHUB = 'https://github.com/php-fig/%s/blob/master/%s'
GROUPS = (('psr', 'PHP Standard Recommendations'), ('per', 'PHP Evolving Recommendations'), ('bylaws', 'Bylaws'))


def download():
    # the website includes the repositories of the documents as submodules
    clone('https://github.com/php-fig/www.php-fig.org.git', 'website', options=['--recurse-submodules', '--shallow-submodules'])


def front_matter(*path):
    _, meta, content = read('website', 'source', *path).split('---\n', 2)
    return yaml.safe_load(meta), content


def sort_key(page):
    return [int(part) if part.isdigit() else part for part in re.split(r'(\d+)', page.path)]


def load_group(group):
    pages, sources = [], set()
    for file in sorted(glob.glob(os.path.join(CACHE, 'website', 'source', '_' + group, '*.html'))):
        name = os.path.basename(file)
        meta, _ = front_matter('_' + group, name)
        source = meta['markdown_source']
        if source in sources:
            raise SystemExit('%s: %s is used twice' % (name, source))
        slug = name.replace('.twig.html', '')
        title = meta['title']
        if slug == 'psr-0-meta':
            continue  # only a copy of PSR-0
        sources.add(source)
        if slug.endswith('-meta') and 'Meta' not in title:
            title = title.partition(':')[0] + ' Meta Document'  # PSR-12 has the wrong title
        if 'permalink' in meta:
            url = meta['permalink'].strip('/')
        else:
            url = 'bylaws/' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
        path = url + '.html'
        repository, _, document = source.partition('/')
        # the documents link to each other on GitHub
        pages.append(Page(path, title, SITE + url + '/', render(read('website', 'source', '_includes', *source.split('/'))),
                          [(title, 'Guide', path)], True, [GITHUB % (repository, document)]))
    if not pages:
        raise SystemExit('no documents found for %s' % group)
    return sorted(pages, key=sort_key)


def load():
    meta, content = front_matter('_pages', 'faqs.twig.html')
    faq = Page('faqs.html', meta['title'], SITE + 'faqs/', '<h1>%s</h1>%s' % (escape(meta['title']), content), [(meta['title'], 'Guide', 'faqs.html')])
    for tag in faq.soup.select('.faqs__questions'):
        tag.extract()  # replaced by the sidebar of Dash

    psr = Page('psr.html', 'All PSRs', SITE + 'psr/', render(read('website', 'source', '_includes', 'fig-standards', 'PSR.md')), [('All PSRs', 'Guide', 'psr.html')])
    pages, html = [psr, faq], '<h1>PHP-FIG</h1><p><a href="psr.html">All PSRs</a> with their status, <a href="faqs.html">%s</a></p>' % escape(meta['title'])
    for group, title in GROUPS:
        found = load_group(group)
        pages += found
        html += '<h2>%s</h2><ul>%s</ul>' % (title, ''.join('<li><a href="%s">%s</a></li>' % (page.path, escape(page.name)) for page in found))
    return pages + [Page('index.html', 'PHP-FIG', None, html)]
