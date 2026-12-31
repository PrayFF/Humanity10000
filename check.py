"""Audit the public tree, including rendered routes. Run after building."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from collections import Counter
import re,json,sys
root=Path(__file__).resolve().parent
docs=root/'docs'
permitted=r'(?:\.github/DISCUSSION_TEMPLATE/[\w-]+\.yml|(?:METHOD|COMMUNITY|README|REVIEW)\.md|(?:check|build|globe)\.py|\.git(?:ignore|attributes)|catalog/(?:core|systems|detail|domains|threads|reviews-20261231)\.json|(?:docs|site)/(?:world\.svg|symbol\.svg|app\.js|style\.css)|docs/(?:\.nojekyll|sitemap\.xml|(?:browse/|review/|community/|q/(?:H100-\d{3}|H1K-\d{4}|H10K-\d{5})/)?index\.html|index/[ps]\d+\.json|index/meta\.json))'
sensitive=r'(?:[a-z]:[\\/](?!/)|file:/{2}|\.sqlite|\.env\b|EV\d{3}\b|F27-\d|D36-\d|github_pat_\w+|gh[pousr]_\w{12,}|-----BEGIN [A-Z ]*PRIVATE|sk-[a-zA-Z0-9_-]{20,}|[\w.-]+@[\w.-]+\.[a-z]{2,})'
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        assert not any(k.startswith('on') for k in a)
        if tag=='img': assert 'alt' in a
        for key in ('href','src'):
            if key not in a: continue
            u=urlsplit(a[key])
            if u.scheme:
                assert u.scheme=='https' and u.hostname and not u.username and tag!='script',a
            else:
                assert not u.netloc
                dst=(file.parent/u.path).resolve()
                assert dst.is_relative_to(docs) and (dst/'index.html' if dst.is_dir() else dst).is_file(),(file,a)
count=0
for file in root.rglob('*'):
    name=file.relative_to(root).as_posix()
    if name.startswith(('.git/','__pycache__/')):continue
    assert not file.is_symlink(), name
    if not file.is_file():continue
    assert re.fullmatch(permitted,name),name
    raw=file.read_text(encoding='utf8')
    if name!='check.py':
        hit=re.search(sensitive,raw,re.I)
        assert hit is None,(name,hit.group())
    if name.endswith('.html'):
        parser=Links()
        parser.feed(raw)
        assert raw.count('<h1>')==1 and 'rel="canonical"' in raw and 'lang="zh-CN"' in raw
    count+=1
def get(f):return json.loads(f.read_text(encoding='utf8'))
q=sum((get(root/'catalog'/f'{k}.json') for k in ['core','systems','detail']),[])
assert {d.name for d in (docs/'q').iterdir()}=={r['id'] for r in q}
assert len(get(docs/'index/meta.json')['rows'])==len(q)
assert (docs/'sitemap.xml').read_text(encoding='utf8').count('<url>')==len(q)+4
from xml.etree import ElementTree
urls=[e.text for e in ElementTree.parse(docs/'sitemap.xml').iterfind('.//{*}loc')]
base='https://prayff.github.io/Humanity10000/'
assert set(urls)=={base+p for p in ('','browse/','community/','review/')}|{base+'q/'+r['id']+'/' for r in q}
checks={x['id']:x for x in get(root/'catalog/reviews-20261231.json')['items']}
rows=get(docs/'index/meta.json')['rows']
threads=get(root/'catalog/threads.json')
hub=(docs/'community/index.html').read_text(encoding='utf8')
assert hub.count('discussions_q=label%3A')==11
for k,num in threads.items():
    assert f'../q/{k}/' in hub and f'/discussions/{num}"' in hub
for i,r in enumerate(q):
    k=r['id']
    page=(docs/'q'/k/'index.html').read_text(encoding='utf8')
    assert rows[i][5]==checks.get(k,{}).get('status','outside')
    assert ('class="review-note"' in page)==(k in checks)
    if k in checks:
        assert 'source review pending' not in page and 'No separate background' not in page
        from html import escape
        assert all(escape(s) in page for s in checks[k]['note'])
        assert all(escape(x['url']) in page for x in checks[k]['refs']+r['references'])
    assert get(docs/'index'/f'p{i//24}.json')[i%24]==[r['id'],*r['title']]
print(count,'files checked.',len(q),'unique pages.',Counter(r['domain'] for r in q))
