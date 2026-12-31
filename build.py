"""Build self-contained, crawlable bilingual pages with a sharded search index."""
from collections import defaultdict, Counter
from pathlib import Path
from html import escape as e
from urllib.parse import urlsplit
import json, re, unicodedata, shutil, datetime, math
root = Path(__file__).resolve().parent
docs = root/'docs'
base='https://prayff.github.io/Humanity10000/'
repo='https://github.com/PrayFF/Humanity10000'
talk=repo+'/discussions'
def data(name):
    return json.loads((root/'catalog'/f'{name}.json').read_text(encoding='utf8'))
domains=data('domains')
questions=data('core')+data('systems')+data('detail')
threads=data('threads')
release=data('reviews-20261231')
assert set(release)=={'date','items'}
review_date=datetime.date.fromisoformat(release['date']).isoformat()
reviews={x['id']:x for x in release['items']}
assert len(reviews)==len(release['items'])==94
assert set(reviews)=={q['id'] for q in questions[100:1074] if q['end']<=2028 or any(c in u.lower() for c in ('isoc_eb_ai','lfsa_epgar') for u in q['links'])}
status_text={'matched':['字段匹配','Fields match'],'partial':['部分核实','Partial fit'],'gap':['资料缺口','Evidence gap'],'outside':['本批未查','Outside review']}
for k,x in reviews.items():
    assert set(x)=={'id','status','note','refs'} and x['status'] in ('matched','partial','gap'),k
    assert len(x['note'])==2 and re.search('[一-鿿]',x['note'][0]) and not re.search('[一-鿿]',x['note'][1]) and x['note'][1].strip()
def status(k):
    return reviews.get(k,{}).get('status','outside')
def bibliography(q):
    return q['references']+reviews.get(q['id'],{}).get('refs',[])
labels=['D01-AI','D02-Work','D03-World','D04-Education','D05-History','D06-Health','D07-Population','D08-Energy','D09-Space','D10-Civilization','Methods']
submission=[
    ('题号与版本','Question ID and version'),('日期和时区','Date and time zone'),
    ('概率（0–100%）或估计值和单位，定性题可略','Probability (0–100%) or estimate with units, optional for qualitative work'),
    ('理由与反例','Reasoning and counterevidence'),('来源、日期与定位','Sources, dates and locators'),
    ('改变判断的条件','What would change your mind'),('辅助工具和是否看过他人预测','Assistance and prior exposure to forecasts')]
look={q['id']:q for q in questions}
assert len(look)==len(questions) and len(data('core'))==100 and len(domains)==10
assert not data('detail') or len(data('systems'))==900
kinds={'binary':['二元','Binary'],'numeric':['数值','Numeric'],'qualitative':['定性','Qualitative'],'category':['多分类','Categorical']}
tags=[]
topics=defaultdict(list)
children=defaultdict(list)
norm=lambda s:re.sub(r'[^a-z0-9一-鿿]+','',unicodedata.normalize('NFKC',s).lower())
seen=set()
for i,q in enumerate(questions):
    ident=q['id']
    tier=0 if i<100 else (1 if i<1000 else 2)
    assert re.fullmatch([r'H100-\d{3}',r'H1K-\d{4}',r'H10K-\d{5}'][tier],ident)
    assert (1,101,1001)[tier]<=int(ident.split('-')[1])<=(100,1000,10000)[tier]
    assert set(q)==set('id domain tag title why window end kind deadline rule source links references parent featured version date'.split()), ident
    assert 1<=q['domain']<=10 and q['kind'] in kinds and q['links']
    assert datetime.date.fromisoformat(q['deadline']).year>=q['end']
    for key in 'title why window rule source tag'.split():
        assert len(q[key])==2 and all(isinstance(s,str) and s.strip() for s in q[key]),(ident,key)
    for j,title in enumerate(q['title']):
        assert (j,norm(title)) not in seen,ident
        seen.add((j,norm(title)))
    if ident in reviews: assert bibliography(q)
    for r in bibliography(q):
        assert set(r)==set('title url publisher date locator grade'.split()) and r['grade'] in ('A','B','C') and all(isinstance(a,str) and a.strip() for a in r.values()),ident
    for link in q['links']+[r['url'] for r in bibliography(q)]:
        u=urlsplit(link)
        assert u.scheme=='https' and u.hostname and not u.username and (not u.query or
           (u.hostname=='unstats.un.org' and u.path.rstrip('/')=='/sdgs/metadata' and re.fullmatch('Goal=(1|3|4|11|16)',u.query)) or
           link in ('https://gwosc.org/api/v2/catalogs/GWTC/events?format=api','https://www.ilo.org/gimi/WSPDB.action?id=32','https://www.worldvaluessurvey.org/WVSContents.jsp?CMSID=Documentation')) and not re.search(r'[\s<>"]',link),link
    if tier:
        assert q['parent'] in look and q['parent'].startswith(('','H100-','H1K-')[tier])
        children[q['parent']].append(q)
    else:
        assert q['parent'] is None
    if q['tag'] not in tags: tags.append(q['tag'])
    topics[q['tag'][0]].append(q)
assert all(k in look and type(v)==int and v>0 for k,v in threads.items())
def put(path, body):
    file=docs/path
    file.parent.mkdir(exist_ok=True, parents=True)
    file.write_text(body.replace('    \n','\n') if str(path).endswith('.html') else body,encoding='utf8',newline='\n')
def compact(path,obj):
    put(path,json.dumps(obj,ensure_ascii=False,separators=(',',':')))
for a in ('app.js','style.css','world.svg','symbol.svg'):
    shutil.copyfile(root/'site'/a,docs/a)
put('.nojekyll','')
def t(zh,en):
    return f'<span lang="zh-CN">{e(zh)}</span><span lang="en">{e(en)}</span>'
def label(zh,en): return '<div class="label">'+t(zh,en)+'</div>'
def arrow(): return '<span aria-hidden="true" class="arrow">↗</span>'
def btn(href,zh,en,cl='btn'):
    return f'<a class="{cl}" href="{e(href)}">{t(zh,en)}{arrow()}</a>'
def logo(p):
    return f'<a class="brand" href="{p}"><img src="{p}symbol.svg" alt="" width="34" height="34">HUMANITY <b>10000</b></a>'
routes=[]
def page(route,title,description,body):
    p='../'*route.count('/') or './'
    url=base+route
    routes.append(url)
    put(route+'index.html',f'''<!doctype html>
<html lang="en" data-root="{p}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · HUMANITY 10000</title><meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="icon" href="{p}symbol.svg"><link rel="stylesheet" href="{p}style.css?v=4"><script src="{p}app.js?v=4" defer></script></head>
<body><a class="skip" href="#main">{t("跳到正文","Skip to content")}</a>
<header><div class="wrap nav">{logo(p)}<nav>
<a href="{p}browse/">{t("题库","Questions")}</a><a href="{p}#fields">{t("研究领域","Fields")}</a><a href="{p}#method">{t("研究方法","Method")}</a>
<a href="{p}community/">{t("讨论","Discussions")}</a></nav>
<button class="lang" type="button" aria-label="Switch language / 切换语言"><span lang="en">中文</span><i>/</i><span lang="zh-CN">EN</span></button></div></header>
<main class="wrap" id="main">{body}</main>
<footer><div class="wrap foot">{logo(p)}<div><a href="{repo}">GitHub ↗</a><a href="{repo}/blob/main/COMMUNITY.md">{t("行为与隐私","Conduct & privacy")}</a><a href="{repo}/blob/main/METHOD.md">{t("研究协议","Protocol")}</a></div></div></footer>
</body></html>''')
def row(q,p=''):
    return f'''<a class="row" href="{p}q/{q['id']}/"><small>{q['id']}</small><strong>{t(*q['title'])}</strong><em>{t(*q['tag'])}</em><small>{q['end']}</small>{arrow()}</a>'''
def home():
    n=len(questions)
    tiers=''.join(f'''<a class="tier" href="browse/?tier={m}"><div class="label">0{i+1} &nbsp; / &nbsp; {t(*desc)} {arrow()}</div><strong>Humanity {m:,}</strong><p>{min(m,n):,} / {m:,} · {t("已收录","listed")}</p><div class="meter"><i style="width:{min(100,n/m*100)}%"></i></div></a>''' for i,(m,desc) in enumerate(zip([100,1000,10000],[['核心问题','Core'],['系统研究','Systems'],['细分预测','Detailed forecasts']])))
    fields=''.join(f'''<a href="browse/?domain={i}"><small>{i:02}</small>{t(*d)}{arrow()}</a>''' for i,d in enumerate(domains,1))
    picks=''.join(row(look[k]) for k in (['H1K-0101','H1K-0102','H1K-0103'] if 'H1K-0103' in look else [])+['H100-001','H100-011','H100-071','H100-081'])
    page('',"10,000 Questions About Our Future", "关于人类未来的一万个问题 · A bilingual public research project on the future of civilization.",f'''
    <section class="hero"><div class="copy">{label('开放未来研究计划','Open futures research')}
    <h1><span lang="en"><b>10,000</b> Questions<br>About Our Future</span><span lang="zh-CN">关于人类未来的<br><b>一万</b>个问题</span></h1>
    <p>{t('在十个研究领域提出可检验的问题。选择你关心的未来，写下判断，并说明什么证据会让你改变看法。','Explore the future across ten fields. Make a forecast, share your reasoning and name the evidence that would change your mind.')}</p>
    <div class="actions">{btn('browse/','探索题库','Explore questions')}{btn('#join','如何参与','How to participate','plain')}</div></div>
    <figure><img src="world.svg" alt="" width="560" height="466"><figcaption>FIG. 01 &nbsp; / &nbsp; {t('地球 · 研究视野','EARTH · RESEARCH HORIZON')} &nbsp; 2027—2036</figcaption></figure></section>
    <section class="tiers">{tiers}</section>
    <p class="note">{t('各层包含前一层。核心题已登记，扩展题为公开研究稿，供讨论及复核。','Each collection includes the previous one. Core questions are registered. Extensions are public drafts for review.')}</p>
    <div class="actions releases">{btn('browse/?tier=1000&added=1','仅看系统新增题','Systems additions','plain')}{btn('browse/?tier=10000&added=1','仅看细分新增题','Detailed additions','plain')}{btn('review/','来源复核','Source checks','plain')}{btn('community/','讨论试点','Discussion pilots','plain')}</div>
    <section class="block"><div class="line"><h2>{t('重点问题','Selected questions')}</h2>{btn('browse/?featured=1','全部重点','All featured','plain')}</div>{picks}</section>
    <section class="block" id="fields"><h2>{t('十大研究领域','Ten fields of research')}</h2><div class="fields">{fields}</div></section>
    <section class="block split"><article id="method">{label('研究方法','Method')}<h2>{t('如何判断结果？','What counts as an answer?')}</h2>
    <p>{t('每题列出观察窗口、判据、来源和判定日期。可评分的子命题只回答原题的一部分。缺少可比证据就保留未决，开放问题并列解释与反例。','Each question specifies a window, test, sources and review date. A measurable proxy may answer only part of a question. Missing evidence stays unresolved. Open questions invite competing explanations.')}</p>
    {btn(repo+'/blob/main/METHOD.md','查看研究协议','Read the protocol','plain')}</article>
    <article id="join">{label('参与讨论','Participate')}<h2>{t('你的判断是什么？','What do you expect?')}</h2>
    <p>{t('先独立写下判断，再查看讨论。按编号查找已有话题，注明日期、理由和可核验的出处。欢迎反例和新问题。公开投稿可能受到他人影响，与盲测分开。','Write down your view before reading others. Find the question ID, then post your date, reasoning and sources. Counterexamples and new questions are welcome. Public replies are separate from blind studies.')}</p>
    {btn(talk,'加入 GitHub 讨论','Join discussions','plain')}<br>{btn('community/','领域讨论和投稿模板','Discussion topics and template','plain')}</article></section>''')
def browse():
    fields=[('tier','嵌套题库','Collection'),('domain','领域','Field'),('tag','标签','Topic'),('end','预测截止年','Horizon'),('kind','类型','Type'),('review','来源复核','Source check')]
    controls=''.join(f'<label>{t(z,en)}<select name="{key}"></select></label>' for key,z,en in fields)
    page('browse/','Question index · 题库','Find questions by topic, language, time horizon or research field.',f'''
    <section class="inside">{label('开放索引','Open index')}<h1>{t('探索题库','Explore questions')}</h1>
    {btn('../review/','了解来源复核状态','About source checks','plain')}
    <form id="search"><label>{t('搜索中英文题目、编号或主题','Search by title, ID or topic in English or Chinese')}<input type="search" name="q" maxlength="90" autocomplete="off"></label>
    <div class="filters">{controls}</div><div class="line"><label id="scope" hidden><input name="added" type="checkbox" value="1"> {t('仅显示本层新增','Only additions to this collection')}</label><label><input name="featured" type="checkbox" value="1"> {t('仅看重点问题','Featured only')}</label><button type="reset">{t('重置筛选','Reset filters')}</button></div></form>
    <p id="count" role="status"></p><div id="results"></div><nav id="pages" aria-label="Pages / 分页"></nav>
    <noscript><a href="../sitemap.xml">Question URLs / 题目链接</a></noscript></section>''')

def detail(q):
    k=q['id']
    refs=''.join(f'''<li><a href="{e(r['url'])}">{e(r['title'])} ↗</a><br><small>{r['grade']} · {e(r['publisher'])} · {e(r['date'])} · {e(r['locator'])}</small></li>''' for r in bibliography(q))
    links=''.join(f'<a class="source" href="{e(u)}">{i}. {e(urlsplit(u).hostname)} ↗</a>' for i,u in enumerate(q['links'],1))
    if not refs:
        refs='<li>'+t('C · 仅列待核实的判定来源，暂无独立背景文献。','C · Source proposed for verification. No separate background reference yet.')+'</li>'
    parent=look.get(q['parent'])
    omitted={k,q['parent'],*(r['id'] for r in children[k])}
    # Show siblings where available. Stop as soon as the four links are filled.
    related=[]
    for pool in (children.get(q['parent'],[]), topics[q['tag'][0]], questions):
        for r in pool:
            if len(related)==4: break
            if r['id'] in omitted or (pool is questions and r['domain']!=q['domain']): continue
            related.append(r)
            omitted.add(r['id'])
    def group(title,records):
        return '<h3>'+t(*title)+'</h3>'+''.join(row(r,'../../') for r in records) if records else ''
    family=group(('上级问题','Parent question'),[parent] if parent else [])+group(('下级问题','Child questions'),children[k])+group(('相关问题','Related questions'),related[:4])
    topic=labels[q['domain']-1]
    discuss=f'{talk}/{threads[k]}' if k in threads else f'{talk}?discussions_q={k}'
    entry=reviews.get(k)
    flag=t('扩展研究稿 · 判定来源待复核','Research draft · source review pending')
    note=''
    if entry:
        flag=t('扩展研究稿','Research draft')+' · '+t(*status_text[status(k)])
        note=f'''<section class="review-note">{label('来源复核 · '+review_date,'Source check · '+review_date)}
        <h3>{t(*status_text[status(k)])}</h3><p>{t(*entry['note'])}</p>
        {btn('../../review/','复核范围与说明','About this review','plain')}</section>'''
    about=(('公开首版','First public edition') if q['version']=='1.0' else ('扩展研究稿 · 待进一步核验','Research draft · pending verification'))
    if entry: about=('扩展研究稿 · 复核见正文','Research draft · see source check')
    page(f'q/{k}/',k+' · '+q['title'][1],q['title'][0]+' · '+q['why'][1],f'''
    <section class="inside"><a class="plain" href="../../browse/?domain={q['domain']}">← {t(*domains[q['domain']-1])}</a>
    <div class="headline">{label(k+'  /  '+q['tag'][0],k+'  /  '+q['tag'][1])}
    {('<div class="draft">'+flag+'</div>') if q['parent'] else ''}
    <h1>{t(*q['title'])}</h1><div class="translation"><span lang="en">{e(q['title'][0])}</span><span lang="zh-CN">{e(q['title'][1])}</span></div></div>
    <div class="layout"><article>
    <h2>{t('研究背景','Why it matters')}</h2><p>{t(*q['why'])}</p>
    <h2>{t('判定规则与边界','Resolution criteria')}</h2><p>{t(*q['rule'])}</p>
    <p class="note">{t('判定日按北京时间当日结束。除另有约定，使用此前最新同版可比观测，等值不计作升降。无法核实则未决。定性题只评议依据和反例。','Review closes at the end of the stated day in Beijing. Unless specified, use the latest comparable observations from one edition. Ties are neither increases nor decreases. Missing evidence stays unresolved. Qualitative questions are unscored.')}</p>
    {note}<h2>{t('原登记来源','Original source entry') if entry else t('判定来源','Where to check')}</h2><p>{t(*q['source'])}</p>{links}
    <h2>{t('参考资料','References') if entry else t('背景资料','Further reading')}</h2><ul class="refs">{refs}</ul>
    <p class="note">{t('A 为原始记录，B 为研究或汇编，C 为线索。参考资料不代表结论。同源不重复计证。','A denotes primary records, B research or synthesis, C leads. References are context. Records with shared origins count once.')}</p></article>
    <aside><dl>''' + ''.join(f'<dt>{t(z,en)}</dt><dd>{s}</dd>' for z,en,s in [
        ('预测类型','Question type',t(*kinds[q['kind']])),('观察期','Observation window',t(*q['window'])),('判定截止','Review by',q['deadline']),('版本记录','Revision history','v'+q['version']+' · '+q['date']+'<br>'+t(*about))])+f'''</dl>
    <button id="share" data-id="{k}">{t('复制问题链接','Copy question link')}</button><div role="status" id="notice"></div>
    {btn(discuss,'进入本题讨论' if k in threads else '查找本题讨论','Open discussion' if k in threads else 'Find discussion')}
    <p class="note">{t('请先独立思考。没有帖子时，可用编号新建话题。公开投稿与盲测分开。','Form your view first. If no thread exists, start one using this ID. Public posts are separate from blind research.')}</p>
    {btn(talk+'/new?category=general&title=%5B'+k+'%5D%20','新建讨论','Start a discussion','plain')}
    <br>{btn(talk+'?discussions_q=label%3A'+topic,'浏览领域讨论','Browse field discussions','plain')}
    <details><summary>{t('投稿模板','Submission template')}</summary><pre>{k}
v{q['version']}
{'<br>'.join(t(*v) for v in submission[1:])}</pre></details></aside></div>
    <section class="block">{family}</section></section>''')
def community():
    cards=''.join(f'''<article class="pilot"><small>{k}</small><h3><a href="../q/{k}/">{t(*look[k]['title'])}</a></h3>
        <div class="actions">{btn('../q/'+k+'/','读判据','Read criteria','plain')}{btn(talk+'/'+str(num),'参与讨论','Join thread','plain')}</div></article>''' for k,num in threads.items())
    topics=''.join(f'<a href="{talk}?discussions_q=label%3A{code}"><small>{code[:3]}</small>{t(*field)}{arrow()}</a>' for field,code in zip(domains,labels))
    page('community/','Discussions · 公开讨论','Open discussion pilots, submission guide and topic directory. 讨论试点、投稿指南与领域索引。',f'''
    <section class="inside">{label('参与研究','Participate')}<h1>{t('公开讨论','Open discussions')}</h1>
    <p class="intro">{t('先读问题和判据，独立写下判断，再看其他人的意见。公开讨论可能影响后来的判断，单独保存，不能并入盲测成绩。','Read the question and criteria. Write down your view before reading replies. Public forecasts may influence later judgments and are kept separate from blind studies.')}</p>
    <div class="actions">{btn(talk,'进入 GitHub 讨论','Open GitHub Discussions')}{btn('#submit','查看投稿模板','Submission guide','plain')}</div>
    <section class="block"><h2>{t('正在讨论的问题','Discussion pilots')}</h2><div class="pilots">{cards}</div></section>
    <section class="block"><h2>{t('按领域查找','Browse by field')}</h2><p>{t('下列链接按 GitHub 标签筛选。没有加标签权限时，请在标题写明领域编号和题号。','These links filter GitHub labels. If you cannot add labels, put the field code and question ID in the title.')}</p>
    <div class="fields">{topics}</div>
    <div class="actions">{btn(talk+'/categories/announcements','公告','Announcements','plain')}{btn(talk+'/categories/general','一般讨论','General','plain')}{btn(talk+'/categories/ideas','新题与反馈','Ideas and feedback','plain')}{btn(talk+'?discussions_q=label%3AMethods','研究方法','Methods','plain')}</div></section>
    <section class="block split" id="submit"><article>{label('投稿模板','Submission template')}<h2>{t('先写下你的判断','Record your forecast')}</h2>
    <ol>{''.join('<li>'+t(*field)+'</li>' for field in submission)}</ol></article>
    <article>{label('社区规范','Community standards')}<h2>{t('按题号参与','Use the question ID')}</h2>
    <p>{t('在题目页查找已有讨论。无帖时可在 General 发起。只提供证据或反例也可以。公开回复可被搜索，不要填写个人联系方式、未公开预测或受限材料。请通过 GitHub 举报骚扰或垃圾信息。','Search from the question page before starting a thread in General. Evidence or counterexamples alone are welcome. Posts are searchable. Omit contact details, private forecasts and restricted material. Report abuse or spam to GitHub.')}</p>
    {btn(repo+'/blob/main/COMMUNITY.md','行为、审核与隐私','Conduct, moderation and privacy','plain')}</article></section></section>''')

def evidence():
    counts=Counter(x['status'] for x in reviews.values())
    definitions={
        'matched':('现有公开表或规则提供了所需字段。未来版次仍须复查。','A current table or rule contains the required fields. Recheck the eventual edition.'),
        'partial':('已找到相关资料，尚需核实分组、覆盖或能否精确配对。','Relevant records exist. Coverage, breakdowns or matching still need verification.'),
        'gap':('现有公开资料无法单独判定。缺口持续则保留未决。','Current records cannot isolate the outcome. Leave it open if the gap persists.')}
    panels=''.join(f'''<a class="tier" href="../browse/?review={key}"><div class="label">{t(*status_text[key])}{arrow()}</div>
    <strong>{counts[key]}</strong><p>{t(*definition)}</p></a>''' for key,definition in definitions.items())
    samples=''.join(row(look[k],'../') for k in ('H1K-0153','H1K-0235','H1K-0118','H10K-01030','H10K-01047','H10K-01062'))
    page('review/','Source checks · 来源复核','Check current evidence coverage for research drafts. 查看近期研究稿的来源、口径与缺口。',f'''
    <section class="inside">{label('来源复核 · '+review_date,'Source checks · '+review_date)}
    <h1>{t('哪些问题有据可查？','Can we check the outcome?')}</h1>
    <p class="intro">{t(f'本次复核 {len(reviews)} 道扩展题，包括观察期止于2027或2028年的75题，以及另19道沿用相同欧洲统计表的问题。下列数字反映资料覆盖情况，未来结果尚未判定。',f'We checked {len(reviews)} drafts, including 75 with horizons in 2027 or 2028 and 19 others using the same Eurostat series. The counts describe evidence coverage. The outcomes remain open.')}</p>
    <div class="tiers audit-tiers">{panels}</div>
    <div class="actions">{btn('../browse/?review=checked','查看全部复核记录','Explore checked questions')}{btn(repo+'/blob/main/REVIEW.md','发布审核报告','Release review','plain')}</div>
    <section class="block"><h2>{t('口径为何重要','Why definitions matter')}</h2>
    <p>{t('合并项可能掩盖单项差异。要回答原题，有时必须另找分项资料。以下问题中可查看具体限制和原始出处。','A combined figure can conceal differences. Some questions need a separate breakdown. Read the limitations and source references in these examples.')}</p>{samples}</section>
    <p class="note">{t('A、B、C 表示单条资料的性质。本页状态表示资料是否足以核对某一问题。未纳入本批的题目仍保留各自的书目与规则。','Grades A, B and C apply to individual references. These checks concern how well records fit a question. Entries outside this review retain their own references and rules.')}</p></section>''')

def index():
    # Only metadata and posting lists for the active query travel to the browser.
    buckets=defaultdict(lambda:defaultdict(list))
    metadata=[]
    for i,q in enumerate(questions):
        metadata.append([q['domain'],tags.index(q['tag']),q['end'],q['kind'],int(q['featured']),status(q['id'])])
        s=' '.join([q['id'],*q['title'],*q['tag'],*domains[q['domain']-1]])
        words=re.findall('[a-z0-9]+|[一-鿿]+',unicodedata.normalize('NFKC',s).lower())
        # Offset postings allow exact long-term matches without fetching result pages.
        full=' '.join(words)
        assert len(full)<4096
        for n in (1,2):
            for key in {full[k:k+n] for k in range(len(full)-n+1) if ' ' not in full[k:k+n]}:
                buckets[sum(map(ord,key))%256][key].append(i)
        for k in range(len(full)-2):
            key=full[k:k+3]
            if ' ' not in key:
                buckets[sum(map(ord,key))%256][key].append(i*4096+k)
    compact('index/meta.json',dict(domains=domains,tags=tags,kinds=kinds,checks=status_text,rows=metadata))
    for key in range(256):
        compact(f'index/s{key}.json',buckets[key])
    for i in range(0,len(questions),24):
        compact(f'index/p{i//24}.json',[[q['id'],*q['title']] for q in questions[i:i+24]])
    # Link pages directly for crawlers and readers without JavaScript.
    put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{r}</loc></url>\n' for r in routes)+'</urlset>')
home()
browse()
community()
evidence()
for q in questions: detail(q)
index()
print(len(routes),'routes',Counter(q['kind'] for q in questions),len(tags),'topics')
