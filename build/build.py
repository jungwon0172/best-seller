#!/usr/bin/env python3
"""북타임 만들기: 저장소 맨 위에서 python3 build/build.py"""
import json,re,os,html,shutil,hashlib,collections
from pages import *
H=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(H);DATE='2026-12-26';DK='2026년 12월 26일';S='https://best-seller-zeta.vercel.app'
NAVER='525eacc23350114a6b98d58a679947ba41c5b834';PUB='ca-pub-2557338953436433';KY='https://store.kyobobook.co.kr/bestseller/total/annual'
e=lambda s:html.escape(str(s),quote=True)
def rd(p):return open(os.path.join(H,p),encoding='utf-8').read()
def wr(p,t):
    p=os.path.join(O,p);os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(t)
K={'소설':'novel','경제/경영':'money','인문':'human','자기계발':'self','시/에세이':'essay','외국어':'lang'}
BK=json.loads(rd('data/books.json'));B={b['id']:b for b in BK}
for n in range(1,6):
    for l in rd(f'content/books{n}.txt').strip().split('\n'):
        f=l.split('|');b=B[int(f[0])];b.update(m=f[1],l=int(f[2]),z=f[3],o=f[4],intro=f[5],why=f[6],fit=f[7],un=f[8],x=f[9] if len(f)>9 else '')
for b in BK:b['r']={int(y):r for y,r in b['r'].items()};b['k']=K.get(b['c'],'etc');b['full']=bool(b['x'])
YS=list(range(2020,2026));AY=YS+[2026]
Y={y:sorted([b for b in BK if y in b['r']],key=lambda b:b['r'][y]) for y in AY}
PA={**B[73],'r':{2021:31,2022:37},'p':'문학사상'};Y[2022].append(PA);Y[2022].sort(key=lambda b:b['r'][2022])
for y in YS:assert [b['r'][y] for b in Y[y]]==list(range(1,51)),y
bl=lambda b:f'/books/{b["id"]}.html'
T2B={b['t']:b for b in BK};SHORT={'원씽':102,'더 해빙':0,'해커스 토익 기출 VOCA':8,'달러구트 꿈 백화점':9,'파친코':73,'지적 대화를 위한 넓고 얕은 지식':39,'인간관계론':35,'더 머니북':161,'빨모쌤의 라이브 영어회화':171,'삼체':174,'삼체 1':174,'쇼펜하우어 아포리즘':146,'웰씽킹':93,'주식투자 무작정 따라하기':6,'하루 한 장 나의 어휘력을 위한 필사 노트':160,'귀멸의 칼날 23':76}
def link(t,seen,me=None):
    def f(m):
        n=m[1];b=T2B.get(n) or (B[SHORT[n]] if n in SHORT else None)
        if not b or b['id'] in seen or b['id']==me:return m[0]
        seen.add(b['id']);return f'『<a href="{bl(b)}">{n}</a>』'
    return re.sub('『([^』]+)』',f,t)
cover=lambda b,c='':f'<span class="cover c-{b["k"]} {c}" aria-hidden="true">'+(e(b['t'][0]) if c=='s' else f'<b>{e(b["t"])}</b><small>{e(b["a"])}</small>')+'</span>'
save=lambda b:f'<button class="save" type="button" data-save="{b["id"]}" aria-pressed="false" aria-label="{e(b["t"])} 찜하기">♡</button>'
def best(b):
    y=min(b['r'],key=lambda y:(b['r'][y],y));return y,b['r'][y]
def bcard(b,p=None):
    y,r=best(b);return f'<a class="card bcard" href="{bl(b)}">{cover(b)}<span><strong>{e(b["t"])}</strong><span class="muted small">{e(b["a"])} · {y}년 {r}위</span><p>{e(p or b["intro"].split(". ")[0].rstrip(".")+".")}</p></span></a>'
CSS=re.sub(r'\n+','\n',rd('src/style.css'));APP=rd('src/app.js');ADS=rd('src/ads.js')
data=[dict(i=b['id'],t=b['t'],a=b['a'],p=b['p'],c=b['c'],k=b['k'],r=b['r'],m=b['m'],l=b['l'],z=b['z'],o=b['o'],f=int(b['full']),s=b['intro'].split('. ')[0].rstrip('.')+'.') for b in BK]
BJS='window.BT='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';'
V=hashlib.md5((CSS+APP+ADS+BJS).encode()).hexdigest()[:8]
for n,t in(('style.css',CSS),('app.js',APP),('ads.js',ADS),('books.js',BJS)):wr('assets/'+n,t)
NAV=[('/#years','연도별','years'),('/genre/','분야별','genre'),('/books/','책 찾기','books'),('/read/','읽을거리','read'),('/trend.html','트렌드','trend')]
ic=lambda p:f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
TAB=[('/','홈','home',ic('<path d="M3 11l9-8 9 8v10h-6v-6H9v6H3z"/>')),('/#years','연도','years',ic('<path d="M4 5h16v15H4zM4 10h16M8 3v4M16 3v4"/>')),('/books/','찾기','books',ic('<circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/>')),('/my.html','내 책장','my',ic('<path d="M5 3h4v18H5zM9 3h4v18H9zM14 4l4-1 3 17-4 1z"/>'))]
SM=[];TITLES={}
def page(path,title,desc,body,sec='',ads=False,index=True,ld=(),og='og-default.png',data=False,typ='website'):
    url=S+'/'+re.sub(r'(^|/)index\.html$',r'\1',path);assert title not in TITLES,(title,path);TITLES[title]=path
    if index:SM.append(url)
    cur=lambda k:' aria-current="page"' if k==sec else ''
    L=''.join('<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org",**x},ensure_ascii=False).replace('</','<\\/')+'</script>\n' for x in ld)
    wr(path,f'''<!DOCTYPE html>
<html lang="ko" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'index, follow, max-snippet:-1, max-image-preview:large' if index else 'noindex, follow'}">
<meta name="theme-color" content="#0E0C09">
{f'<link rel="canonical" href="{url}">' if path!='404.html' else ''}
<meta name="naver-site-verification" content="{NAVER}">
<meta name="google-adsense-account" content="{PUB}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/icon-192.png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.json">
<link rel="alternate" type="application/rss+xml" href="/rss.xml" title="북타임 읽을거리">
<script>try{{var d=document.documentElement,t=localStorage.getItem("booktime.theme");t=t?JSON.parse(t):matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light";d.setAttribute("data-theme",t==="dark"?"dark":"light");if(localStorage.getItem("booktime.big")==="true")d.setAttribute("data-big","")}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={V}">
<meta property="og:site_name" content="북타임"><meta property="og:locale" content="ko_KR"><meta property="og:type" content="{typ}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{S}/{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
{L}</head>
<body{' data-ads' if ads else ''}>
<a class="skip" href="#main">본문 바로가기</a>
<header class="site-header"><div class="wrap header-inner"><a href="/" class="brand" aria-label="북타임 홈"><span class="brand-mark" aria-hidden="true">B</span>북타임</a>
<nav class="site-nav" aria-label="주 메뉴">{''.join(f'<a href="{h}"{cur(k)}>{t}</a>' for h,t,k in NAV)}</nav>
<div class="tools"><button id="big" type="button" aria-pressed="false" aria-label="큰 글씨">가+</button><button id="theme" type="button">어둡게</button></div></div></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="wrap"><nav aria-label="연도별 베스트셀러">{''.join(f'<a href="/{y}.html">{y}년</a>' for y in AY[::-1])}</nav>
<nav aria-label="사이트 안내"><a href="/steady.html">스테디셀러</a><a href="/authors.html">저자</a><a href="/publishers.html">출판사</a><a href="/compare.html">두 해 비교</a><a href="/find.html">책 골라주기</a><a href="/glossary.html">낱말 풀이</a><a href="/about.html">소개</a><a href="/contact.html">문의</a><a href="/privacy.html">개인정보처리방침</a><a href="/terms.html">이용약관</a></nav>
<p>&copy; 2026 북타임 · 순위 자료는 교보문고 종합 베스트셀러(연간)를 바탕으로 정리했습니다. 북타임은 교보문고와 제휴 관계가 없는 독립 사이트입니다.</p></div></footer>
<nav class="tabbar" aria-label="빠른 메뉴">{''.join(f'<a href="{h}"{cur(k)}>{i}<span>{t}</span></a>' for h,t,k,i in TAB)}</nav>
{f'<script src="/assets/books.js?v={V}" defer></script>' if data else ''}<script src="/assets/ads.js?v={V}" defer></script><script src="/assets/app.js?v={V}" defer></script>
</body>
</html>
''')
def crumb(*x):
    items=[('홈','/')]+list(x);h='<nav class="crumb" aria-label="현재 위치">'+' › '.join(f'<a href="{u}">{e(t)}</a>' if u and i<len(items)-1 else f'<span>{e(t)}</span>' for i,(t,u) in enumerate(items))+'</nav>'
    return h,{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":t,**({"item":S+u} if u else {})} for i,(t,u) in enumerate(items)]}
def counts(bs):
    c=collections.Counter(b['k'] for b in bs);return [(k,GEN[k][0],c[k]) for k in GEN if c[k]]
def bars(bs):
    c=sorted(counts(bs),key=lambda x:-x[2]);m=c[0][2];return '<ul class="bars">'+''.join(f'<li class="c-{k}"><span>{n}</span><i style="width:{v/m*100:.0f}%"></i><span>{v}권</span></li>' for k,n,v in c)+'</ul>'
src=lambda l:'<ul class="small">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{e(t)} ↗</a> (확인: {DK})</li>' for t,u in l)+'</ul>'
bookld=lambda b:{"@type":"Book","name":b['t'],"author":{"@type":"Person" if ' 외' not in b['a'] and b['a'] not in('ETS','토스') else "Organization","name":b['a'].replace(' 외','')},"publisher":{"@type":"Organization","name":b['p']},"url":S+bl(b)}
keep=lambda y:[b for b in Y[y] if y-1 in b['r']]
# 연도
YE={}
for blk in rd('content/years.txt').strip().lstrip('@').split('\n@'):
    L=blk.split('\n');y,top,t=L[0].split('|');YE[int(y)]=(t,[x for x in L[1:] if not x.startswith('src|')],[tuple(x.split('|')[1:3]) for x in L[1:] if x.startswith('src|')])
KEY={2025:'한강, 2년 연속 1위',2024:'노벨문학상, 서점가를 흔들다',2023:'자기계발서 강세',2022:'소설의 약진',2021:'경제·경영서 강세',2020:'경제·자기계발서 강세',2026:'영화가 부른 원작, 다시 읽힌 고전'}
def row(b,y):
    r=b['r'][y];p=b['r'].get(y-1)
    if y==2020:ch=''
    elif p:ch=f'<span class="up">▲ {p-r}</span>' if p>r else f'<span class="muted">▼ {r-p}</span>' if p<r else '<span class="muted">그대로</span>'
    else:ch='<span class="new">다시 진입</span>' if any(q<y-1 for q in b['r']) else '<span class="new">새로 진입</span>'
    if y==2026 and not p:ch='<span class="new">전년 TOP50 밖</span>'
    return f'<li class="bk" data-k="{b["k"]}" data-o="{b["o"]}"><span class="rk">{r}</span>{cover(b,"s")}<div><a class="t" href="{bl(b)}">{e(b["t"])}</a><p class="meta">{e(b["a"])} · {e(b["p"])} · {e(b["c"])} {ch}</p><p>{e(b["why"].split(". ")[0].rstrip("."))}.</p></div>{save(b)}</li>'
for y in AY:
    bs=Y[y];t10=[b for b in bs if b['r'][y]<=10];n=50 if y<2026 else 10;seen=set();title=f'{y}년 베스트셀러 TOP{n} 순위 (교보문고) | 북타임';t3=bs[:3]
    c,cl=crumb((f'{y}년 베스트셀러',f'/{y}.html'));top=sorted(counts(bs),key=lambda x:-x[2]);mx=[x for x in top if x[2]==top[0][2]]
    summ=f'교보문고 연간 종합 베스트셀러 기준, {y}년 1위는 『{t3[0]["t"]}』({t3[0]["a"]})입니다. '+(f'TOP50에서 가장 많은 분야는 {"과 ".join(x[1] for x in mx)}({mx[0][2]}권)입니다.' if y<2026 else 'TOP10 가운데 8권이 소설입니다. 보도로 확인한 10위까지와 14위, 16위를 실었습니다.')
    ess=YE[y];h=f'''<div class="wrap hero">{c}<p class="eyebrow">{KEY[y]}</p><h1><span class="year-number">{y}</span><span class="year-title-sub">년 교보문고 연간 종합 베스트셀러 TOP{n}</span></h1><p class="lead">{e(summ)}</p><p class="small muted">자료: {f'<a href="{KY}" target="_blank" rel="noopener nofollow">교보문고 종합 베스트셀러(연간) ↗</a>' if y<2026 else '교보문고 2026년 결산을 전한 기사(아래 출처)'} · 고친 날 <time datetime="{DATE}">{DK}</time></p>
<ol class="podium" aria-label="1위부터 3위">{''.join(f'<li><span class="rk">{b["r"][y]}위</span>{cover(b)}<a href="{bl(b)}">{e(b["t"])}</a><br><span class="small muted">{e(b["a"])}</span></li>' for b in t3)}</ol>
<div class="row"><a class="btn" href="#list">전체 순위 보기</a><button class="btn ghost" type="button" data-share>공유하기</button></div></div>
<section class="wrap section article"><h2>{ess[0]}</h2>{''.join('<p>'+link(p,seen)+'</p>' for p in ess[1])}<h3>참고한 자료</h3>{src(ess[2])}</section>'''
    ob,why=ONE[y];h+=f'<section class="wrap section"><h2>{y}년에서 딱 한 권만 읽는다면</h2>{bcard(B[ob],why)}</section>'
    if y<2026:h+=f'<section class="wrap section"><h2>분야별로 몇 권일까</h2>{bars(bs)}<p><a href="/trend.html">여섯 해의 변화 보기</a></p></section>'
    if 2020<y<2026:
        kp=keep(y);out=[b for b in Y[y-1] if y not in b['r']][:5];nw=[b for b in bs if y-1 not in b['r']][:5];ln=lambda x:', '.join(f'<a href="{bl(b)}">{e(b["t"])}</a>' for b in x)
        h+=f'<section class="wrap section"><h2>{y-1}년과 무엇이 달라졌나</h2><p>전년에도 TOP50에 있던 책은 <strong>{len(kp)}권</strong>, 새로 들어온 책은 <strong>{50-len(kp)}권</strong>입니다.{" 두 출판사 판이 함께 오른 『파친코 1』은 두 권으로 셌습니다." if y==2022 else ""}</p><div class="two"><div><h3>높은 순위로 들어온 책</h3><p>{ln(nw)}</p></div><div><h3>전년 상위권에서 빠진 책</h3><p>{ln(out)}</p></div></div><p><a href="/compare.html">다른 해끼리 비교하기</a></p></section>'
    chips=''.join(f'<button type="button" data-yc="{k}" aria-pressed="false">{m}</button>' for k,m,_ in counts(bs))
    gs=''.join(f'<section class="grp"><h3 class="group">{a}~{a+9}위</h3><ol class="book-list" start="{a}">{"".join(row(b,y) for b in bs if a<=b["r"][y]<a+10)}</ol></section>' for a in range(1,n+1,10))
    if y==2026:gs+=f'<section class="grp"><h3 class="group">그 밖에 확인된 순위</h3><ol class="book-list">{"".join(row(b,y) for b in bs if b["r"][y]>10)}</ol></section>'
    h+=f'<section class="wrap section" id="list"><h2>{y}년 TOP{n} 전체 순위</h2><p class="small muted">제목을 누르면 책 소개를 볼 수 있어요. ♡를 누르면 내 책장에 담깁니다.</p><div class="chips" role="group" aria-label="분야 고르기"><button type="button" data-yc="" aria-pressed="true">전체</button>{chips}<button type="button" data-yc="K" aria-pressed="false">국내 저자</button><button type="button" data-yc="F" aria-pressed="false">외국 저자</button></div>{gs}</section>'
    h+=f'<section class="wrap section"><h2>{y}년 순위에 대해 자주 묻는 질문</h2>{"".join(f"<details><summary>{q}</summary><p>{link(a,set())}</p></details>" for q,a in FAQ[y])}</section><nav class="wrap row" aria-label="다른 해">'+(f'<a class="btn ghost" href="/{y-1}.html">← {y-1}년</a>' if y>2020 else '')+(f'<a class="btn ghost" href="/{y+1}.html">{y+1}년 →</a>' if y<2026 else '')+'</nav>'
    page(f'{y}.html',title,f'{y}년 교보문고 연간 베스트셀러 TOP{n} 순위와 해설. 1위 『{t3[0]["t"]}』, 2위 『{t3[1]["t"]}』, 3위 『{t3[2]["t"]}』. 왜 많이 읽혔는지도 함께 정리했습니다.',h,'years',True,ld=[cl,{"@type":"CollectionPage","name":f'{y}년 연간 종합 베스트셀러 TOP{n}',"url":f'{S}/{y}.html',"inLanguage":"ko-KR","dateModified":DATE,"mainEntity":{"@type":"ItemList","numberOfItems":len(bs),"itemListElement":[{"@type":"ListItem","position":b['r'][y],"item":bookld(b)} for b in bs]}}],og=f'og-{y}.png' if y<2026 else 'og/2026.jpg')
# 글
RD=[]
for blk in rd('content/reads.txt').strip().lstrip('@').split('\n@'):
    L=blk.split('\n');s,cat,ids,t,d=L[0].split('|');RD.append(dict(s=s,cat=cat,ids=[int(i) for i in ids.split(',')],t=t,d=d,L=[x for x in L[1:] if not x.startswith('src|')],src=[tuple(x.split('|')[1:3]) for x in L[1:] if x.startswith('src|')]))
rcard=lambda a:f'<a class="card" href="/read/{a["s"]}.html"><span class="small muted">{a["cat"]}</span><strong>{a["t"]}</strong><p>{a["d"]}</p></a>'
for i,a in enumerate(RD):
    seen=set();o='';ul=False
    for x in a['L']:
        if x.startswith('- '):
            if not ul:o+='<ul>';ul=True
            o+='<li>'+link(x[2:],seen)+'</li>';continue
        if ul:o+='</ul>';ul=False
        o+=f'<h2>{x[3:]}</h2>' if x.startswith('## ') else f'<p>{link(x,seen)}</p>'
    if ul:o+='</ul>'
    c,cl=crumb(('읽을거리','/read/'),(a['t'],f'/read/{a["s"]}.html'));sr=a['src'] or [('교보문고 종합 베스트셀러(연간)',KY)];mo=[x for x in RD if x is not a and x['cat']==a['cat']];mo=(mo[i%len(mo):]+mo)[:3]
    h=f'<article class="wrap article hero">{c}<h1>{a["t"]}</h1><p class="lead">{a["d"]}</p><p class="small muted">글 북타임 · 고친 날 <time datetime="{DATE}">{DK}</time> <button class="btn ghost" type="button" data-share>공유하기</button></p>{o}<h2>참고한 자료</h2>{src(sr)}<p class="note">순위와 권수는 북타임이 가진 연간 순위로 계산했습니다. 읽힌 이유에 대한 설명은 해석을 포함합니다.</p></article><section class="wrap section"><h2>글에 나온 책</h2><div class="grid">{"".join(bcard(B[j]) for j in a["ids"][:6])}</div></section><section class="wrap section"><h2>이어서 읽기</h2><div class="grid">{"".join(rcard(x) for x in mo)}</div></section>'
    page(f'read/{a["s"]}.html',a['t']+' | 북타임',a['d'],h,'read',True,ld=[cl,{"@type":"Article","headline":a['t'],"description":a['d'],"inLanguage":"ko-KR","datePublished":DATE,"dateModified":DATE,"image":f'{S}/og/{a["s"]}.jpg',"author":{"@type":"Organization","name":"북타임","url":S+'/about.html'},"publisher":{"@type":"Organization","name":"북타임"},"mainEntityOfPage":f'{S}/read/{a["s"]}.html'}],og=f'og/{a["s"]}.jpg',typ='article')
c,cl=crumb(('읽을거리','/read/'))
page('read/index.html','베스트셀러 읽을거리 | 북타임','순위의 흐름, 순위를 바르게 읽는 법, 처음 읽는 사람을 위한 책 고르기까지 북타임이 쓴 글 모음입니다.',f'<div class="wrap hero">{c}<h1>읽을거리</h1><p class="lead">순위표만으로는 보이지 않는 이야기를 글로 정리했습니다.</p></div>'+''.join(f'<section class="wrap section"><h2>{k}</h2><div class="grid">{"".join(rcard(a) for a in RD if a["cat"]==k)}</div></section>' for k in dict.fromkeys(a['cat'] for a in RD)),'read',ld=[cl])
# 책
def chart(b):
    xs={y:60+(y-2020)*105 for y in AY};yy=lambda r:28+(r-1)*164/49;g=''.join(f'<line class="g" x1="45" x2="710" y1="{yy(r):.0f}" y2="{yy(r):.0f}"/><text x="8" y="{yy(r)+5:.0f}">{r}위</text>' for r in(1,10,25,50));ps='';pre=None
    for y in AY:
        g+=f'<text x="{xs[y]-16}" y="232">{y}</text>'
        if y in b['r']:
            r=b['r'][y]
            if pre==y-1:ps+=f'<line class="l" x1="{xs[pre]}" y1="{yy(b["r"][pre]):.0f}" x2="{xs[y]}" y2="{yy(r):.0f}"/>'
            ps+=f'<circle cx="{xs[y]}" cy="{yy(r):.0f}" r="6"/><text x="{xs[y]+9}" y="{yy(r)-7:.0f}">{r}위</text>';pre=y
    return f'<svg class="rank" viewBox="0 0 740 245" role="img" aria-label="{e(b["t"])} 연도별 순위: {", ".join(f"{y}년 {r}위" for y,r in sorted(b["r"].items()))}">{g}{ps}</svg>'
LV={1:'쉽게 읽혀요',2:'보통이에요',3:'천천히 읽어야 해요'};LZ={'S':'짧은 편','M':'보통','L':'긴 편'}
AU=collections.defaultdict(list)
for b in BK:AU[b['a']].append(b)
def similar(b):
    def sc(x):return (x['a']==b['a'])*5+(x['k']==b['k'])*3+(x['c']==b['c'])+len(set(x['m'])&set(b['m']))*2+(x['l']==b['l'])*.5+x['full']*.6-(x['t'][:4]==b['t'][:4])*4-(x['c']=='정치/사회' and b['c']!='정치/사회')*6
    return sorted([x for x in BK if x is not b],key=lambda x:(-sc(x),x['id']))[:3]
for b in BK:
    y,r=best(b);ys=sorted(b['r']);c,cl=crumb((GEN[b['k']][0],f'/genre/{b["k"]}.html'),(b['t'],bl(b)));buy=b['u'] or 'https://search.kyobobook.co.kr/search?keyword='+__import__('urllib.parse').parse.quote(b['t'])
    rs=f'{", ".join(str(q)+"년 "+str(b["r"][q])+"위" for q in ys)}'
    same=[x for x in RD if b['id'] in x['ids']][:2]
    h=f'''<div class="wrap">{c.replace('class="crumb"','class="crumb" style="padding-top:1.4rem"')}<div class="bookhead">{cover(b,'l')}<div><h1>{e(b['t'])}</h1><dl class="facts"><dt>저자</dt><dd>{f'<a href="/authors.html#a{AU[b["a"]][0]["id"]}">{e(b["a"])}</a>' if len(AU[b['a']])>1 else e(b['a'])}</dd><dt>출판사</dt><dd>{e(b['p'])}{' · '+e(b['ed']) if b.get('ed') else ''}</dd><dt>분야</dt><dd><a href="/genre/{b['k']}.html">{e(b['c'])}</a></dd><dt>난이도</dt><dd>{LV[b['l']]}</dd><dt>분량</dt><dd>{LZ[b['z']]}</dd></dl></div></div>
<div class="row"><button class="btn" type="button" data-save="{b['id']}" aria-pressed="false">♡ 찜하기</button><button class="btn ghost" type="button" data-read="{b['id']}" aria-pressed="false">읽은 책으로 표시</button><button class="btn ghost" type="button" data-share>공유하기</button></div></div>
<div class="wrap article section"><h2>어떤 책인가요</h2><p>{link(e(b['intro']),set(),b['id'])}</p><h2>왜 많이 읽혔을까</h2><p>{link(e(b['why']),set(),b['id'])}</p>{f"<h2>읽기 전에 알아 두면 좋은 것</h2><p>{link(e(b['x']),set(),b['id'])}</p>" if b['x'] else ''}<h2>나에게 맞을까</h2><div class="two"><div><h3>이런 분께 맞아요</h3><p>{e(b['fit'])}</p></div><div><h3>안 맞을 수 있어요</h3><p>{e(b['un'])}</p></div></div></div>
<section class="wrap section"><h2>순위 기록</h2><p>{rs}. {f'{len(ys)}개 연도에 이름을 올렸습니다.' if len(ys)>1 else f'북타임 자료에서는 {y}년에만 보입니다.'}</p>{chart(b)}<p class="small muted">점이 없는 해는 TOP50 밖이거나 확인하지 못한 해입니다. 2026년은 일부 순위만 확인했습니다.</p></section>
<section class="wrap section"><h2>이어서 볼 만한 책</h2><div class="grid">{''.join(bcard(x) for x in similar(b))}</div></section>{f'<section class="wrap section"><h2>이 책이 나오는 글</h2><div class="grid">{"".join(rcard(x) for x in same)}</div></section>' if same else ''}
<div class="wrap section"><p><a class="btn ghost" href="{e(buy)}" target="_blank" rel="noopener nofollow">교보문고에서 보기 ↗</a></p><p class="small muted">새 창으로 열립니다. 제휴 링크가 아니며 북타임은 구매 수수료를 받지 않습니다. 고친 날 {DK}</p></div>'''
    page(f'books/{b["id"]}.html',f'{b["t"]} ({b["a"]}, {b["p"]}) 소개와 순위 | 북타임',f'{b["intro"].split(". ")[0].rstrip(".")}. 순위 기록: {rs}. 맞는 사람과 안 맞을 수 있는 사람도 정리했습니다.',h,'books',b['full'],b['full'],[cl,bookld(b)],typ='book')
c,cl=crumb(('책 찾기','/books/'))
fl=''.join(f'<button type="button" data-f="c" data-v="{k}" aria-pressed="false">{GEN[k][0]}</button>' for k in GEN)
page('books/index.html','베스트셀러 책 찾기 | 북타임',f'2020~2026년 순위에 오른 책 {len(BK)}종을 제목, 저자, 출판사로 찾고 분야와 난이도로 골라 보세요.',f'''<div class="wrap hero">{c}<h1>책 찾기</h1><p class="lead">순위에 오른 책 {len(BK)}종을 한곳에 모았습니다.</p><form class="search" id="sf" role="search"><label class="skip" for="q">검색어</label><input id="q" type="search" placeholder="제목, 저자, 출판사" autocomplete="off"><button class="btn">찾기</button></form>
<div class="chips" role="group" aria-label="분야"><button type="button" data-f="c" data-v="" aria-pressed="true">전체</button>{fl}</div><div class="chips" role="group" aria-label="조건"><button type="button" data-f="o" data-v="K" aria-pressed="false">국내 저자</button><button type="button" data-f="o" data-v="F" aria-pressed="false">외국 저자</button><button type="button" data-f="e" data-v="1" aria-pressed="false">쉬운 책만</button><label>순서 <select id="sort" class="field"><option value="best">높은 순위부터</option><option value="years">오래 머문 책부터</option><option value="name">가나다</option></select></label></div><p id="count" aria-live="polite">모두 {len(BK)}권</p></div>
<div class="wrap"><ol class="book-list" id="allbooks">{''.join(f'<li class="bk" data-i="{b["id"]}"><span class="rk"><span class="small">{best(b)[1]}위</span></span>{cover(b,"s")}<div><a class="t" href="{bl(b)}">{e(b["t"])}</a><p class="meta">{e(b["a"])} · {e(b["p"])} · {"·".join(str(q) for q in sorted(b["r"]))}년</p></div>{save(b)}</li>' for b in sorted(BK,key=lambda b:(best(b)[1],b["id"])))}</ol></div>''','books',ld=[cl],data=True)
# 분야
c,cl=crumb(('분야별','/genre/'))
page('genre/index.html','분야별 베스트셀러 | 북타임','소설, 경제/경영, 인문, 자기계발, 시/에세이 등 분야마다 어떤 책이 많이 읽혔는지 모았습니다.',f'<div class="wrap hero">{c}<h1>분야별 베스트셀러</h1><p class="lead">분야마다 여섯 해의 흐름과 고르는 법을 적었습니다.</p></div><div class="wrap grid">'+''.join(f'<a class="card" href="/genre/{k}.html"><strong>{g[0]}</strong><p>{sum(b["k"]==k for b in BK)}종 · {g[1].split(". ")[0]}.</p></a>' for k,g in GEN.items())+'</div>','genre',ld=[cl])
for k,g in GEN.items():
    bs=sorted([b for b in BK if b['k']==k],key=lambda b:(-len(b['r']),best(b)[1]));n=[sum(b['k']==k for b in Y[y]) for y in YS];c,cl=crumb(('분야별','/genre/'),(g[0],f'/genre/{k}.html'));s=set()
    page(f'genre/{k}.html',f'{g[0]} 베스트셀러 2020~2026 | 북타임',f'{g[1].split(". ")[0]}. 여섯 해 동안 TOP50에 오른 {g[0]} 책과 고르는 법을 정리했습니다.',f'<div class="wrap hero article">{c}<h1>{g[0]} 베스트셀러</h1><p>{link(g[1],s)}</p><h2>고르는 법</h2><p>{link(g[2],s)}</p></div><section class="wrap section"><h2>해마다 몇 권이었나</h2><ul class="bars">'+''.join(f'<li class="c-{k}"><span>{y}년</span><i style="width:{v/max(n)*100:.0f}%"></i><span>{v}권</span></li>' for y,v in zip(YS,n))+f'</ul></section><section class="wrap section"><h2>오래 머문 책부터</h2><div class="grid">{"".join(bcard(b) for b in bs)}</div></section>','genre',True,ld=[cl])
# 트렌드
c,cl=crumb(('분야별 트렌드','/trend.html'));tot=collections.Counter(b['k'] for y in YS for b in Y[y])
tb=lambda lim:''.join(f'<tr><th scope="row">{GEN[k][0]}</th>'+''.join(f'<td class="n">{sum(b["k"]==k and b["r"][y]<=lim for b in Y[y])}</td>' for y in YS)+f'<td class="n"><strong>{sum(b["k"]==k and b["r"][y]<=lim for y in YS for b in Y[y])}</strong></td></tr>' for k in GEN)
th='<thead><tr><th scope="col">분야</th>'+''.join(f'<th scope="col" class="n">{y}</th>' for y in YS)+'<th scope="col" class="n">합계</th></tr></thead>'
seg=''.join(f'<div class="seg"><strong>{y}</strong><div role="img" aria-label="{y}년 '+', '.join(f'{m} {v}권' for _,m,v in counts(Y[y]))+'">'+''.join(f'<i class="c-{k}" style="width:{v*2}%">{v if v>2 else ""}</i>' for k,m,v in counts(Y[y]))+'</div></div>' for y in YS)
s=set();TR=['소설은 2020년과 2021년에 10권이었다가 2025년에 19권이 됐습니다. 자리가 50개뿐인 표에서 거의 두 배가 된 것입니다. 『불편한 편의점』 같은 공간 소설이 앞에서 끌고, 2024년에는 한강의 작품이 크게 밀어 올렸습니다.','경제/경영은 정반대입니다. 2021년 14권에서 2025년 3권으로 줄었습니다. 주식 입문서가 한꺼번에 들어왔다 빠진 자리가 큽니다. 다만 순위에 든 책의 수가 준 것이지 분야 전체 판매가 같은 비율로 준 것은 아닙니다.','인문은 2022년 4권까지 줄었다가 2025년 11권으로 늘었습니다. 『마흔에 읽는 쇼펜하우어』와 『초역 부처의 말』처럼 옛 철학자의 말을 풀어 쓴 책이 늘어난 영향입니다.','자기계발은 권수로는 4권에서 8권 사이를 오가 큰 변화가 없어 보입니다. 그러나 TOP10만 보면 2023년에 4권이었다가 2024년과 2025년에는 한 권도 없습니다. 전체 수보다 위쪽 자리의 변화가 더 뚜렷한 분야입니다.']
assert [sum(b['k']=='self' and b['r'][y]<=10 for b in Y[y]) for y in(2023,2025)]==[4,0]
n24=sum(b['k']=='self' and b['r'][2024]<=10 for b in Y[2024])
TR[3]=TR[3].replace('2024년과 2025년에는 한 권도 없습니다',f'2024년 {n24}권, 2025년 0권으로 줄었습니다')
page('trend.html','베스트셀러 분야별 비중 변화 2020~2025 | 북타임',f'교보문고 연간 TOP50 여섯 해 300건을 분야별로 비교했습니다. 소설 {tot["novel"]}건, 경제/경영 {tot["money"]}건, 인문 {tot["human"]}건. 무엇이 늘고 줄었는지 해설합니다.',f'<div class="wrap hero">{c}<h1>베스트셀러 분야별 비중 변화<span class="h1-sub">2020~2025년 TOP50 비교</span></h1><p class="lead">해마다 50권씩, 모두 300개 자리에 어떤 분야가 앉았는지 살펴봅니다.</p></div><section class="wrap section"><h2>한눈에 보기</h2>{seg}<div class="legend">'+''.join(f'<span class="c-{k}"><i></i>{GEN[k][0]}</span>' for k in GEN)+f'</div></section><section class="wrap section article"><h2>무엇이 달라졌을까</h2>'+''.join(f'<p>{link(x,s)}</p>' for x in TR)+f'<p><a href="/read/business-books-decline.html">경제/경영서가 줄어든 까닭 자세히 보기</a></p></section><section class="wrap section"><h2>숫자로 보기</h2><div class="tw" tabindex="0" role="region" aria-label="표"><table><caption>연도별 TOP50 분야별 도서 수</caption>{th}<tbody>{tb(50)}</tbody></table></div><br><div class="tw" tabindex="0" role="region" aria-label="표"><table><caption>연도별 TOP10 분야별 도서 수</caption>{th}<tbody>{tb(10)}</tbody></table></div><p class="small muted">분야는 교보문고의 표기를 따랐습니다. 2026년은 50위까지 확인하지 못해 뺐습니다.</p></section>','trend',True,ld=[cl])
# 스테디, 저자, 출판사
c,cl=crumb(('스테디셀러','/steady.html'));old=lambda b:sum(y<2026 for y in b['r']);G=[(n,sorted([b for b in BK if old(b)==n],key=lambda b:best(b)[1])) for n in(6,5,4,3)]
page('steady.html','스테디셀러 명예의 전당 | 북타임','2020~2025년 교보문고 연간 TOP50에 세 해 이상 오른 책을 모았습니다. 여섯 해 모두 오른 책은 두 권입니다.',f'<div class="wrap hero article">{c}<h1>스테디셀러 명예의 전당</h1><p>2020년부터 2025년까지 세 해 이상 TOP50에 오른 책입니다. 처음부터 끝까지 있던 책은 단 두 권이고, 나머지는 저마다 다른 길로 오래 머물렀습니다. 어떤 책은 해마다 새 독자를 만났고, 어떤 책은 잊혔다가 다시 불려 나왔습니다.</p><p>처음 책을 고르는 분이라면 올해의 1위보다 이 목록이 더 안전할 수 있습니다. 여러 해에 걸쳐 서로 다른 독자가 골랐다는 뜻이기 때문입니다. <a href="/read/steady-sellers.html">오래 팔리는 책의 공통점</a>도 함께 읽어 보세요.</p></div>'+''.join(f'<section class="wrap section"><h2>{n}년 동안 머문 책 {len(x)}권</h2><div class="grid">{"".join(bcard(b,", ".join(f"{y}년 {r}위" for y,r in sorted(b["r"].items()))) for b in x)}</div></section>' for n,x in G if x)+f'''<section class="wrap section article" id="before"><h2>2020년 이전에는 어땠을까</h2><p>북타임은 출처를 확인할 수 있는 해만 싣습니다. 지금까지 순위를 일부 확인한 해는 2018년입니다. 당시 보도에 따르면 교보문고 연간 종합 1위는 『곰돌이 푸, 행복한 일은 매일 있어』였습니다.</p><ul><li>2위 『모든 순간이 너였다』(하태완)</li><li>3위 『무례한 사람들에게 웃으며 대처하는 법』(정문정)</li><li>5위 {link('『나는 나로 살기로 했다』',set())}(김수현). 2020년에도 27위에 올랐습니다.</li><li>6위 『언어의 온도』(이기주)</li><li>7위 『죽고 싶지만 떡볶이는 먹고 싶어』(백세희)</li></ul><p>10위 가운데 여섯 권이 삶을 위로하는 에세이였다고 하니, 돈과 투자가 앞에 선 2020년과는 분위기가 달랐습니다.</p>{src([('뉴시스, 2018 교보문고 연간 베스트셀러','https://mobile.newsis.com/view/NISX20181203_0000490756')])}</section>''',ads=True,ld=[cl])
c,cl=crumb(('저자','/authors.html'));mu=sorted([a for a in AU if len(AU[a])>1],key=lambda a:(-len(AU[a]),min(best(b)[1] for b in AU[a])))
AN={'한강':'2024년 노벨문학상을 받은 소설가입니다. 처음이라면 『소년이 온다』나 『흰』부터 골라 보세요.','흔한남매':'유튜브에서 시작한 어린이 코믹북 시리즈입니다. 어느 권부터 읽어도 괜찮습니다.','김난도 외':'해마다 가을에 다음 해의 소비 흐름을 정리합니다. 실제 계획에는 최신 편을 고르세요.','헤르만 헤세':'성장과 깨달음을 그린 독일 출신 작가입니다. 얇은 『싯다르타』가 시작하기 좋습니다.','유시민':'역사와 과학, 정치를 넘나드는 글을 씁니다. 책마다 주제가 크게 다르니 소개를 먼저 보세요.','히가시노 게이고':'추리소설로 유명하지만 『녹나무의 파수꾼』처럼 따뜻한 작품도 있습니다.','오건영':'환율, 금리, 물가를 쉬운 말로 설명하는 경제 책을 씁니다.','양귀자':'1990년대 소설이 젊은 독자에게 다시 읽히고 있습니다.','김호연':'동네 편의점을 배경으로 한 다정한 소설로 널리 알려졌습니다.'}
page('authors.html','베스트셀러 저자 모아보기 | 북타임',f'순위에 두 종 이상 오른 저자 {len(mu)}팀의 책을 한곳에 모았습니다. 한강, 양귀자, 김호연, 헤르만 헤세 등 무엇부터 읽을지도 적었습니다.',f'<div class="wrap hero">{c}<h1>저자 모아보기</h1><p class="lead">2020~2026년 순위에 두 종 이상 오른 저자입니다. 책이 많은 순서로 놓았습니다. 한 종만 오른 저자는 <a href="/books/">책 찾기</a>에서 이름으로 찾을 수 있습니다.</p></div>'+''.join(f'<section class="wrap section" id="a{AU[a][0]["id"]}"><h2>{e(a)} <span class="muted small">{len(AU[a])}종</span></h2>{"<p>"+AN[a]+"</p>" if a in AN else ""}<div class="grid">{"".join(bcard(b) for b in AU[a])}</div></section>' for a in mu),ld=[cl])
c,cl=crumb(('출판사','/publishers.html'));P=collections.defaultdict(list)
for b in BK:P[b['p']].append(b)
pn=lambda p:sum(sum(y<2026 for y in b['r']) for b in P[p]);pl=sorted(P,key=lambda p:(-pn(p),-len(P[p]),p))[:20]
page('publishers.html','베스트셀러 출판사 순위 | 북타임','2020~2025년 연간 TOP50에 많이 이름을 올린 출판사 20곳과 대표 책을 정리했습니다.',f'<div class="wrap hero article">{c}<h1>출판사별 순위</h1><p>여섯 해의 TOP50 300개 자리를 출판사별로 셌습니다. 한 책이 세 해 오르면 세 번으로 셉니다. 여러 책이 고르게 오른 곳과 한 권이 오래 버틴 곳을 구별하려고 책의 종수도 함께 적었습니다.</p><p>종수와 횟수가 비슷하면 해마다 다른 책이 오른 출판사이고, 횟수가 훨씬 많으면 스테디셀러가 있는 출판사입니다. 출판사의 규모나 전체 매출을 뜻하지는 않습니다.</p></div><section class="wrap section"><div class="tw" tabindex="0" role="region" aria-label="표"><table><caption>TOP50에 오른 횟수 상위 20곳</caption><thead><tr><th scope="col">출판사</th><th scope="col" class="n">횟수</th><th scope="col" class="n">종수</th><th scope="col">가장 높이 오른 책</th></tr></thead><tbody>'+''.join((lambda bb:f'<tr><th scope="row">{e(p)}</th><td class="n">{pn(p)}</td><td class="n">{len(P[p])}</td><td><a href="{bl(bb)}">{e(bb["t"])}</a> ({best(bb)[0]}년 {best(bb)[1]}위)</td></tr>')(min(P[p],key=lambda b:best(b)[1])) for p in pl)+'</tbody></table></div><p class="small muted">출판사가 바뀐 책은 마지막으로 순위에 오른 판의 출판사로 셉니다. 2022년에 두 판이 함께 오른 『파친코 1』은 한 번만 셌습니다.</p></section>',ld=[cl])
# 도구
opt=lambda s:''.join(f'<option{" selected" if y==s else ""}>{y}</option>' for y in YS[::-1])
page('compare.html','베스트셀러 두 해 비교 | 북타임','두 해를 골라 계속 남은 책, 새로 들어온 책, 빠진 책과 분야 변화를 비교합니다.',f'<div class="wrap hero"><h1>두 해 비교하기</h1><p class="lead">해를 고르면 겹치는 책과 달라진 책을 바로 보여 드려요.</p><div class="row section" id="cmp"><label>앞의 해 <select class="field" id="ya">{opt(2021)}</select></label><label>뒤의 해 <select class="field" id="yb">{opt(2025)}</select></label></div><div id="cmpout" aria-live="polite"></div><h2 style="margin-top:2rem">분야별 권수</h2><div class="tw"><table><thead><tr><th scope="col">분야</th><th scope="col" class="n" id="ha"></th><th scope="col" class="n" id="hb"></th><th scope="col" class="n">차이</th></tr></thead><tbody id="cmpt"></tbody></table></div><noscript>자바스크립트를 켜면 비교할 수 있어요.</noscript></div>',index=False,data=True)
rad=lambda n,o:'<div class="opts">'+''.join(f'<label><input type="radio" name="{n}" value="{v}"><span>{t}</span></label>' for v,t in o)+'</div>'
page('find.html','질문 세 개로 책 고르기 | 북타임','지금 기분, 좋아하는 분야, 읽을 수 있는 시간을 고르면 베스트셀러 가운데 어울리는 책 세 권을 골라 드립니다.',f'''<div class="wrap hero article"><h1>질문 세 개로 책 고르기</h1><p class="lead">정답은 없어요. 지금 끌리는 쪽을 눌러 주세요.</p><form id="findform" class="section"><fieldset><legend>1. 지금 어떤 책이 필요한가요?</legend>{rad('m',[('c','위로받고 싶어요'),('f','푹 빠지고 싶어요'),('t','생각하고 싶어요'),('g','힘을 내고 싶어요'),('m','돈 공부를 하고 싶어요'),('l','새로 배우고 싶어요'),('h','아이와 읽고 싶어요')])}</fieldset><fieldset><legend>2. 어떤 종류가 좋나요?</legend>{rad('g',[('n','소설'),('x','소설이 아닌 책'),('any','상관없어요')])}</fieldset><fieldset><legend>3. 얼마나 읽을 수 있나요?</legend>{rad('l',[('S','짧은 책'),('M','보통'),('L','긴 책도 좋아요')])}</fieldset><div class="opts"><label><input type="checkbox" name="e" value="1"><span>책이 오랜만이라 쉬운 책이 좋아요</span></label></div><p id="msg" class="new" role="alert"></p><button class="btn">책 보여 주기</button></form></div><section class="wrap section" id="resbox" hidden><h2 id="resh" tabindex="-1">이 책은 어떠세요?</h2><div class="grid" id="result"></div><p class="small muted">다시 누르면 다른 책을 보여 드려요. 순위에 오른 책 가운데 분위기, 난이도, 분량으로 고릅니다.</p></section><section class="wrap section"><h2>책이 오랜만이라면</h2><div class="grid">{rcard(next(a for a in RD if a["s"]=="restart-reading"))}{rcard(next(a for a in RD if a["s"]=="novel-by-mood"))}</div></section>''','books',data=True)
page('my.html','내 책장 | 북타임','찜한 책과 읽은 책을 모아 봅니다. 기록은 이 기기에만 저장됩니다.','<div class="wrap hero" id="my"><h1>내 책장</h1><p class="lead"><span id="cnt"></span><br><span class="small">가입 없이 이 기기에만 저장돼요. 브라우저 데이터를 지우면 함께 사라집니다.</span></p><div class="row"><button class="btn" id="img" type="button">읽은 책 이미지 만들기</button><button class="btn ghost" id="install" type="button" hidden>앱으로 설치하기</button></div></div><section class="wrap section"><h2>읽고 싶은 책</h2><div class="grid" id="sv"></div></section><section class="wrap section"><h2>읽은 책</h2><div class="grid" id="rd"></div></section><section class="wrap section"><h2>TOP50 중 몇 권 읽었을까</h2><div id="prog"></div></section><section class="wrap section"><h2>홈 화면에 두고 쓰기</h2><details><summary>아이폰·아이패드</summary><p>사파리에서 공유 버튼을 누르고 \'홈 화면에 추가\'를 고르세요.</p></details><details><summary>안드로이드</summary><p>크롬 메뉴에서 \'홈 화면에 추가\' 또는 \'앱 설치\'를 고르세요.</p></details><p><button class="btn ghost" id="clear" type="button">모두 지우기</button></p></section>','my',index=False,data=True)
c,cl=crumb(('낱말 풀이','/glossary.html'))
page('glossary.html','책과 순위 낱말 풀이 | 북타임','스테디셀러, 역주행, 초역, 리커버처럼 책 소개에 자주 나오는 말을 쉽게 풀었습니다.',f'<div class="wrap hero article">{c}<h1>낱말 풀이</h1><p class="lead">책 소개와 순위에 자주 나오는 말을 쉽게 풀었습니다.</p>'+''.join(f'<h2>{a}</h2><p>{d}</p>' for a,d in GLO)+'</div>',ld=[cl])
for p,t,d,h in(('about.html','소개 | 북타임','북타임을 누가 만들고, 순위 자료와 해설을 어떻게 정리하는지 설명합니다.',ABOUT),('contact.html','문의 | 북타임','순위 오류 제보와 자료 제안을 받는 곳입니다.',CONTACT),('privacy.html','개인정보처리방침 | 북타임','북타임의 개인정보, 기기 저장, 광고 쿠키 안내입니다.',PRIV),('terms.html','이용약관 | 북타임','북타임 콘텐츠를 이용하는 조건입니다.',TERMS)):page(p,t,d,f'<div class="wrap hero article">{h}</div>')
page('404.html','페이지를 찾을 수 없습니다 | 북타임','주소가 바뀌었거나 없는 페이지입니다.','<div class="wrap hero"><h1>페이지를 찾을 수 없어요</h1><p class="lead">주소가 바뀌었거나 잘못 적힌 것 같아요. 책 제목으로 찾아보세요.</p><form class="search" action="/books/" role="search"><input name="q" type="search" aria-label="책 찾기" placeholder="제목, 저자, 출판사"><button class="btn">찾기</button></form><p><a href="/">처음으로 가기</a></p></div>',index=False)
page('offline.html','인터넷 연결이 끊겼어요 | 북타임','연결되면 다시 볼 수 있습니다.','<div class="wrap hero"><h1>인터넷 연결이 끊겼어요</h1><p class="lead">한 번 본 페이지와 연도별 순위는 연결 없이도 볼 수 있어요.</p><p class="row">'+''.join(f'<a class="btn ghost" href="/{y}.html">{y}년</a>' for y in AY[::-1])+'</p></div>',index=False)
# 홈
two=sorted([b for b in BK if sum(r<=10 for y,r in b['r'].items() if y<2026)>1],key=lambda b:min(y for y in b['r'] if b['r'][y]<=10))
FQ=[('2020~2025년 연도별 종합 베스트셀러 1위는 무엇인가요?',', '.join(f'{y}년 『{Y[y][0]["t"]}』' for y in YS)+'입니다. 2026년 1위는 『프로젝트 헤일메리』로 보도됐습니다.'),('순위는 어떤 자료를 바탕으로 하나요?','교보문고 종합 베스트셀러(연간) 자료입니다. 서점마다 집계 방식이 달라 예스24나 알라딘의 순위와 다를 수 있습니다.'),('책 제목을 누르면 어디로 연결되나요?','북타임의 책 소개 페이지가 열립니다. 소개를 읽은 뒤 아래쪽 버튼으로 교보문고 상품 페이지에 갈 수 있습니다.'),('찜한 책은 어디에 저장되나요?','지금 쓰는 기기의 브라우저에만 저장됩니다. 가입이 필요 없고 다른 기기와는 이어지지 않습니다.')]
h=f'''<section class="wrap hero"><p class="eyebrow">교보문고 연간 종합 베스트셀러 아카이브</p><h1>연도별 베스트셀러 순위<span class="h1-sub">2020~2025년, 그해 가장 많이 읽힌 책</span></h1><p class="lead">무엇이 많이 읽혔는지, 왜 읽혔는지, 나에게도 맞을지 살펴보세요. 책 {len(BK)}종의 소개와 2026년 TOP10까지 담았습니다.</p><form class="search" action="/books/" role="search"><input name="q" type="search" aria-label="책 찾기" placeholder="제목, 저자, 출판사"><button class="btn">찾기</button></form><div class="chips"><a href="/find.html">질문 3개로 책 고르기</a><a href="/read/restart-reading.html">책이 오랜만이라면</a><a href="/steady.html">오래 사랑받은 책</a></div></section>
<section class="wrap section" id="years"><h2>연도별 순위</h2><div class="years">{''.join(f'<a class="yc" href="/{y}.html">{cover(Y[y][0])}<span><strong>{y}</strong><span class="small muted">{KEY[y]}</span><span>1위 {e(Y[y][0]["t"])}</span><span class="small muted">TOP{50 if y<2026 else 10} 보기</span></span></a>' for y in AY[::-1])}</div></section>
<section class="wrap section"><h2 id="today-h">오늘의 한 권</h2><div id="today">{bcard(B[133])}</div><p><button class="btn ghost" id="shuffle" type="button">다른 책 뽑기</button></p></section>
<section class="wrap section"><h2>먼저 읽어 볼 글</h2><div class="grid">{''.join(rcard(next(a for a in RD if a["s"]==s)) for s in("comeback-books","han-kang-nobel","how-ranking-works","novel-by-mood","business-books-decline","bestseller-not-for-me"))}</div><p><a href="/read/">읽을거리 {len(RD)}편 모두 보기</a></p></section>
<section class="wrap section"><h2>여러 해 TOP10에 오른 책</h2><p class="muted">2020~2025년 사이 두 번 이상 TOP10에 든 책입니다.</p><div class="tw"><table><thead><tr><th scope="col">책</th><th scope="col">저자</th><th scope="col">TOP10 기록</th></tr></thead><tbody>{''.join(f'<tr><th scope="row"><a href="{bl(b)}">{e(b["t"])}</a></th><td>{e(b["a"])}</td><td>{", ".join(f"{y}년 {r}위" for y,r in sorted(b["r"].items()) if r<=10)}</td></tr>' for b in two)}</tbody></table></div></section>
<section class="wrap section"><h2>분야별로 보기</h2><div class="chips">{''.join(f'<a href="/genre/{k}.html">{GEN[k][0]}</a>' for k in GEN)}</div><p>소설은 10권에서 19권으로 늘고, 경제/경영은 14권에서 3권으로 줄었습니다. <a href="/trend.html">여섯 해의 분야 변화 보기</a></p></section>
<section class="wrap section"><h2>자주 묻는 질문</h2>{''.join(f'<details><summary>{q}</summary><p>{link(a,set())}</p></details>' for q,a in FQ)}</section>'''
page('index.html','연도별 베스트셀러 순위 TOP50 (2020~2025) | 북타임','2020~2025년 교보문고 연간 베스트셀러 TOP50과 2026년 TOP10. 왜 많이 읽혔는지, 나에게 맞는지까지 책마다 정리했습니다.',h,'home',True,ld=[{"@type":"WebSite","name":"북타임","url":S+'/',"inLanguage":"ko-KR","potentialAction":{"@type":"SearchAction","target":S+'/books/?q={q}',"query-input":"required name=q"}}],data=True)
# 부속 파일
wr('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in sorted(SM,key=lambda u:(u.count('/'),u)))+'</urlset>\n')
wr('rss.xml','<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>북타임 읽을거리</title><link>'+S+'/read/</link><description>베스트셀러의 흐름과 책 고르는 법</description><language>ko</language>'+''.join(f'<item><title>{e(a["t"])}</title><link>{S}/read/{a["s"]}.html</link><guid>{S}/read/{a["s"]}.html</guid><description>{e(a["d"])}</description><pubDate>Sat, 26 Dec 2026 00:00:00 +0900</pubDate></item>' for a in RD)+'</channel></rss>\n')
wr('manifest.json',json.dumps({"name":"북타임","short_name":"북타임","description":"연도별 베스트셀러 순위와 책 소개","lang":"ko","start_url":"/","scope":"/","display":"standalone","background_color":"#F2ECDE","theme_color":"#0E0C09","icons":[{"src":"/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/icon-512.png","sizes":"512x512","type":"image/png"}],"shortcuts":[{"name":"책 찾기","url":"/books/"},{"name":"내 책장","url":"/my.html"}]},ensure_ascii=False,indent=1))
wr('sw.js',f'''var C="booktime-{V}",A=["/","/offline.html","/books/","/find.html","/my.html",{",".join(f'"/{y}.html"' for y in AY)},"/assets/style.css?v={V}","/assets/app.js?v={V}","/assets/ads.js?v={V}","/assets/books.js?v={V}"];
self.addEventListener("install",function(e){{e.waitUntil(caches.open(C).then(function(c){{return c.addAll(A)}}).then(function(){{return self.skipWaiting()}}))}});
self.addEventListener("activate",function(e){{e.waitUntil(caches.keys().then(function(k){{return Promise.all(k.filter(function(x){{return x.indexOf("booktime-")===0&&x!==C}}).map(function(x){{return caches.delete(x)}}))}}).then(function(){{return self.clients.claim()}}))}});
self.addEventListener("fetch",function(e){{var r=e.request,u=new URL(r.url);if(r.method!=="GET"||u.origin!==location.origin)return;
if(r.mode==="navigate"){{e.respondWith(fetch(r).then(function(x){{if(x.ok&&!u.search){{var y=x.clone();e.waitUntil(caches.open(C).then(function(c){{return c.put(r,y)}}))}}return x}}).catch(function(){{return caches.match(r,{{ignoreSearch:true}}).then(function(x){{return x||caches.match("/offline.html")}})}}))}}
else if(u.pathname.indexOf("/assets/")===0)e.respondWith(caches.match(r).then(function(x){{return x||fetch(r)}}))}});
''')
wr('llms.txt',f'# 북타임\n\n> 교보문고 연간 종합 베스트셀러(2020~2025 TOP50, 2026 TOP10)와 책별 소개, 해설을 정리한 한국어 도서 아카이브. 교보문고와 제휴 관계 없음.\n\n## 연도별 1위\n\n'+''.join(f'- [{y}년]({S}/{y}.html): {Y[y][0]["t"]} ({Y[y][0]["a"]})\n' for y in AY)+'\n## 읽을거리\n\n'+''.join(f'- [{a["t"]}]({S}/read/{a["s"]}.html): {a["d"]}\n' for a in RD)+f'\n## 전체 데이터\n\n- [llms-full.txt]({S}/llms-full.txt)\n- [자료와 정리 방법]({S}/about.html)\n')
wr('llms-full.txt','# 북타임 전체 순위\n\n출처: 교보문고 종합 베스트셀러(연간). 2026년은 보도로 확인한 순위만 포함.\n'+''.join(f'\n## {y}년\n\n'+''.join(f'{b["r"][y]}. {b["t"]} | {b["a"]} | {b["p"]} | {b["c"]}\n' for b in Y[y]) for y in AY))
wr('vercel.json',json.dumps({"redirects":[{"source":p+"index.html","destination":p,"permanent":True} for p in("/","/books/","/read/","/genre/")],"headers":[{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]},{"source":"/sw.js","headers":[{"key":"Cache-Control","value":"public, max-age=0, must-revalidate"}]},{"source":"/assets/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]}]+[{"source":"/"+f,"headers":[{"key":"Content-Type","value":"text/plain; charset=utf-8"}]} for f in("llms.txt","llms-full.txt")]},ensure_ascii=False,indent=2))
wr('.vercelignore','build\n')
json.dump([['2026','2026년 베스트셀러 TOP10','영화가 부르고 고전이 답한 해']]+[[a['s'],a['t'],a['cat']] for a in RD],open(os.path.join(H,'og.json'),'w'),ensure_ascii=False)
print('pages',len(TITLES),'sitemap',len(SM),'full',sum(b['full'] for b in BK),'keep',{y:len(keep(y)) for y in YS[1:]},'steady',[(n,len(x)) for n,x in G],'2+',sum(old(b)>1 for b in BK),'n24',n24)
print('안 이어진 책 이름:',sorted({m for f in('content/years.txt','content/reads.txt') for m in re.findall('『([^』]+)』',rd(f)) if m not in T2B and m not in SHORT}))
