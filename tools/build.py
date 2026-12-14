import sys,os
OUT=sys.argv[1]
CSS='''
:root{--paper:#F1EFEA;--ink:#111;--body:#2A2A2A;--sub:#6B6A66;--line:#CFCBC2;--orange:#F39801;--g1:#898989;--g2:#B6B6B6}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--body);font-family:'Pretendard Variable',Pretendard,-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;font-size:17px;line-height:1.8;letter-spacing:-.01em;word-break:keep-all}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}
.wrap{max-width:1280px;margin:0 auto;padding:0 40px}
header .wrap{display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap;padding-top:30px;padding-bottom:30px}
header img{height:58px;width:auto}
nav{display:flex;gap:30px;flex-wrap:wrap;font-size:16px;font-weight:600;color:var(--ink)}
nav a{padding-bottom:3px;border-bottom:2px solid transparent}
nav a:hover,nav a.on{border-bottom-color:var(--orange)}
.mk{display:inline-grid;grid-template-columns:repeat(2,1fr);gap:4px;vertical-align:middle}
.mk i{display:block;width:14px;height:14px}
.mk i:nth-child(1){background:var(--orange);border-radius:50%}.mk i:nth-child(2){background:var(--g1)}.mk i:nth-child(3){background:var(--ink)}.mk i:nth-child(4){background:var(--g2)}
/* 첫 화면 */
.hero{padding:70px 0 90px;border-bottom:2px solid var(--ink)}
.hero h1{margin:0;font-size:clamp(46px,8.6vw,132px);line-height:1.08;font-weight:800;letter-spacing:-.045em;color:var(--ink)}
.hero h1 .dot{display:inline-block;width:.42em;height:.42em;border-radius:50%;background:var(--orange);margin-left:.08em;vertical-align:.06em}
.hero .row{display:flex;justify-content:space-between;align-items:flex-end;gap:30px;flex-wrap:wrap;margin-top:48px}
.hero .what{display:flex;gap:10px;flex-wrap:wrap}
.hero .what span{font-size:15px;font-weight:600;border:1.5px solid var(--ink);border-radius:30px;padding:6px 16px;color:var(--ink)}
.hero .where{font-size:15px;color:var(--sub);text-align:right;line-height:1.7}
/* 작업 목록 */
.sec{padding:90px 0}
.sec-h{display:flex;justify-content:space-between;align-items:baseline;gap:20px;margin-bottom:30px}
.sec-h h2{margin:0;font-size:15px;font-weight:700;letter-spacing:.14em;color:var(--ink)}
.sec-h p{margin:0;font-size:15px;color:var(--sub)}
.index{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.index li{border-bottom:1px solid var(--line)}
.index a{display:grid;grid-template-columns:90px minmax(0,1fr) 260px 120px;gap:24px;align-items:center;padding:26px 0;transition:background .2s,padding .2s}
.index a:hover{background:#E8E5DE;padding-left:16px}
.index .n{font-size:16px;font-weight:700;color:var(--orange)}
.index .t{font-size:clamp(24px,2.8vw,38px);font-weight:700;color:var(--ink);letter-spacing:-.03em;line-height:1.25}
.index .m{font-size:15px;color:var(--sub);line-height:1.6}
.index .sw{width:120px;height:78px;justify-self:end}
.index .sw img{width:100%;height:100%;object-fit:cover}
/* 세 가지 */
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--ink)}
.three div{padding:34px 34px 40px 0;border-right:1px solid var(--line)}
.three div+div{padding-left:34px}
.three div:last-child{border-right:0}
.three b{display:block;font-size:26px;font-weight:700;color:var(--ink);letter-spacing:-.03em;margin:14px 0 10px}
.three p{margin:0;font-size:16px;color:var(--body)}
.shape{width:30px;height:30px}
/* 일반 페이지 */
.page-h{padding:60px 0 50px;border-bottom:2px solid var(--ink)}
.page-h h1{margin:0;font-size:clamp(40px,6vw,84px);font-weight:800;letter-spacing:-.04em;line-height:1.12;color:var(--ink)}
.page-h p{margin:22px 0 0;max-width:760px;font-size:18px;color:var(--body)}
.about{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:70px;padding:70px 0}
.about p{margin:0 0 1.1em;font-size:17px}
.values{list-style:none;margin:30px 0 0;padding:0;border-top:1px solid var(--ink)}
.values li{display:flex;gap:18px;padding:14px 0;border-bottom:1px solid var(--line);font-size:18px;font-weight:600;color:var(--ink)}
.values li span{color:var(--orange);min-width:28px}
.person img{width:100%;aspect-ratio:4/3;object-fit:cover}
.person h2{margin:22px 0 2px;font-size:32px;font-weight:800;color:var(--ink);letter-spacing:-.03em}
.person .r{margin:0 0 18px;color:var(--sub);font-size:15px}
.person ul{margin:0;padding:0;list-style:none;border-top:1px solid var(--ink)}
.person li{padding:10px 0;border-bottom:1px solid var(--line);font-size:16px}
.list{list-style:none;margin:0;padding:0;border-top:1px solid var(--ink)}
.list li{display:grid;grid-template-columns:130px minmax(0,1fr) minmax(0,1.1fr);gap:24px;padding:22px 0;border-bottom:1px solid var(--line);align-items:baseline}
.list .y{font-weight:700;color:var(--orange);font-size:15px}
.list .t{font-size:21px;font-weight:700;color:var(--ink);letter-spacing:-.02em;line-height:1.4}
.list .d{font-size:15px;color:var(--sub)}
.contact{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:60px;padding:70px 0}
.contact img{width:100%;aspect-ratio:4/3;object-fit:cover}
.contact dl{margin:0;border-top:1px solid var(--ink)}
.contact dt{font-size:13px;font-weight:700;letter-spacing:.1em;color:var(--sub);padding-top:16px}
.contact dd{margin:2px 0 0;padding-bottom:16px;border-bottom:1px solid var(--line);font-size:18px;color:var(--ink)}
.big-tel{font-size:clamp(34px,4.4vw,56px)!important;font-weight:800;letter-spacing:-.03em}
footer{border-top:2px solid var(--ink)}
footer .wrap{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap;padding-top:30px;padding-bottom:50px;font-size:14px;color:var(--sub)}
footer .l{display:flex;align-items:center;gap:14px}
footer a{color:var(--ink);font-weight:600}
@media (max-width:820px){
 .wrap{padding:0 22px}
 header img{height:44px} nav{gap:18px;font-size:15px}
 .hero{padding:40px 0 60px}.hero .where{text-align:left}
 .index a{grid-template-columns:44px minmax(0,1fr);gap:12px}
 .index .m{grid-column:2}.index .sw{display:none}
 .three{grid-template-columns:1fr}.three div,.three div+div{padding:26px 0;border-right:0;border-bottom:1px solid var(--line)}
 .about,.contact{grid-template-columns:1fr;gap:40px}
 .list li{grid-template-columns:1fr;gap:4px}
}
'''
PAGES=[('index.html','작업'),('about.html','소개'),('activity.html','활동'),('writing.html','글'),('BLOG','블로그'),('contact.html','연락')]
def page(fn,title,body,desc='마음을 읽어 공간으로 번역하는 건축사. 제주 서귀포 안덕의 아움건축사사무소 — 건축설계, 감리, 공공건축, 한옥 및 목조 설계.'):
    nav=''
    for f,l in PAGES:
        if f=='BLOG': nav+='<a href="https://blog.naver.com/aumarchitects" target="_blank" rel="noopener">블로그</a>'
        else: nav+='<a href="%s"%s>%s</a>'%(f,' class="on" aria-current="page"' if f==fn else '',l)
    t='Aum Architects 아움건축사사무소' if fn=='index.html' else f'{title} | Aum Architects 아움건축사사무소'
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="Aum Architects 아움건축사사무소">
<meta property="og:description" content="마음을 읽어 공간으로 번역하는 건축사">
<meta property="og:image" content="images/office.jpg">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap">
<a href="index.html" aria-label="아움건축사사무소 처음으로"><img src="images/aum-logo.png" alt="Aum Architects 아움건축사사무소"></a>
<nav aria-label="주 메뉴">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
<span class="l"><span class="mk" aria-hidden="true"><i></i><i></i><i></i><i></i></span>아움건축사사무소 · 제주 서귀포시 안덕면 중산간서로 1615</span>
<span><a href="tel:0648058599">064-805-8599</a> · <a href="mailto:aumarchi@naver.com">aumarchi@naver.com</a></span>
</div></footer>
</body>
</html>
'''
WORKS=[('05','하예동 근생 및 다가구','서귀포 하예동<br>근린생활시설·다가구 · 설계·감리 · 2023–2024','#D9C7A7'),
('04','제주시 노인복지회관 시설 개선','제주시<br>노유자시설 증축·리모델링 · 설계·감리 · 2023–2024','#2B2B2B'),
('03','상모리 단독주택','대정읍 상모리<br>단독주택 · 설계 · 2023','#898989'),
('02','금등리 주택 Casa del mare','한경면 금등리<br>단독주택 · 설계 · 2022','#B6B6B6'),
('01','함덕 광명샤인빌 경로당','조천읍 함덕리<br>경로당 · 설계·감리 · 2021–2022','#F39801')]
idx=''.join(f'<li><a href="index.html#works"><span class="n">{n}</span><span class="t">{t}</span><span class="m">{m}</span><span class="sw" style="background:{c}"></span></a></li>\n' for n,t,m,c in WORKS)
home=f'''<section class="wrap hero">
<h1>마음을 읽어<br>공간으로 번역합니다<span class="dot"></span></h1>
<div class="row">
<div class="what"><span>건축설계</span><span>감리</span><span>공공건축</span><span>한옥 · 목조</span></div>
<p class="where">아움건축사사무소<br>제주 서귀포 안덕</p>
</div>
</section>
<section class="wrap sec" id="works">
<div class="sec-h"><h2>작업</h2><p>복지·공동체 / 주거 / 근린생활</p></div>
<ol class="index">
{idx}</ol>
</section>
<section class="wrap sec" style="padding-top:0">
<div class="sec-h"><h2>아움이 하는 일</h2></div>
<div class="three">
<div><svg class="shape" viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="15" fill="#F39801"/></svg><b>사람이 모이는 공간</b><p>경로당, 노인복지회관처럼 어르신과 마을이 함께 쓰는 공간을 설계하고 감리합니다.</p></div>
<div><svg class="shape" viewBox="0 0 30 30" aria-hidden="true"><rect width="30" height="30" fill="#111"/></svg><b>한옥과 목조</b><p>한옥전문인력, 목조건축전문과정 수료. 대한건축사협회 한옥건축설계교육 튜터로 참여합니다.</p></div>
<div><svg class="shape" viewBox="0 0 30 30" aria-hidden="true"><rect width="30" height="30" fill="#898989"/></svg><b>마을과 땅 읽기</b><p>서귀포 시민백서 자산조사, 공공건축가 활동, 지역답사 글로 제주의 마을과 땅을 기록합니다.</p></div>
</div>
</section>'''
about='''<section class="wrap page-h">
<h1>마음과 기술이 만나<br>좋은 건축이 됩니다</h1>
</section>
<section class="wrap about">
<div>
<p><b>신뢰를 짓는 건축으로 아움은 최상의 인연이 되고 싶습니다.</b></p>
<p>'Aum'은 건축을 뜻하는 Architect의 'A'와 장소를 나타내는 라틴어 중성형 접미사 'um'의 합성어입니다. 또한 〈옴마니반메훔〉의 첫 글자 〈옴〉의 영어식 표기입니다. 'Aum'은 세상을 깨우는 소리입니다. 종교적 색채를 떠나, 우주에 충만한 지혜와 자비가 지상의 모든 존재에게 그대로 실현되기를 바라는 마음을 담았습니다.</p>
<p>'Aum'이 하는 건축적 작업에도 위와 같은 넉넉한 마음과 좋은 마음이 함께하길 바랍니다. 그래서 우리가 하는 작업으로 인해 모두에게 좋은 영향이 퍼지길 기원합니다.</p>
<ul class="values">
<li><span>01</span>사람이 우선인 회사</li>
<li><span>02</span>신뢰를 주는 회사</li>
<li><span>03</span>일신우일신(日新又日新) 할 수 있는 회사</li>
<li><span>04</span>더불어 성장하는 회사</li>
<li><span>05</span>나눔을 실천하는 회사</li>
</ul>
</div>
<div class="person">
<img src="images/office.jpg" alt="안덕 중산간서로의 아움건축사사무소">
<h2>최경록</h2>
<p class="r">대표 · 건축사 · Choi Kyungrok</p>
<ul>
<li>밀라노 공과대학교 건축공학과 졸업 (학사)</li>
<li>밀라노 공과대학교 건축학과 졸업 (석사)</li>
<li>녹색건축인증전문가 · 한옥전문인력</li>
<li>목조건축전문과정 수료 (WBI, WBO) · 캐나다우드</li>
<li>제주특별자치도 제4기 공공건축가</li>
<li>제주특별자치도 건축연구위원회 위원</li>
<li>서귀포건축문화연구회 위원</li>
<li>대한건축사협회신문 필진</li>
</ul>
</div>
</section>'''
acts=[('2026 –','제주특별자치도 제4기 공공건축가','녹색건축분과 · 「제주형 녹색건축 실행모델 구축안」 분과 대표 발표'),
('2026 –','제주특별자치도 건축연구위원회 위원',''),
('2026','서귀포건축문화연구회 위원','서귀포 도시건축 시민백서 · 삼달2리 복지회관과 안길 자산조사'),
('2026','대한건축사협회 한옥건축설계교육 튜터','2025년 수강, 2026년 튜터로 참여'),
('2026','한국건축역사학회 추계학술발표대회 발표','기획연구세션 「한옥은 과연 유산인가?」 — 건축사에게 한옥설계를 가르친다는 것')]
al=''.join(f'<li><span class="y">{y}</span><span class="t">{t}</span><span class="d">{d}</span></li>\n' for y,t,d in acts)
activity=f'''<section class="wrap page-h"><h1>활동</h1><p>설계 밖에서도 마을과 건축을 공부합니다.</p></section>
<section class="wrap sec" style="padding-top:50px"><ul class="list">
{al}</ul></section>'''
ws=[('대한건축사협회신문','송악산, 층의 결','「지역답사수첩」 연재'),
('대한건축사협회신문','돌담, 시간과 바람 사이','「지역답사수첩」 연재 · 게재 예정'),
('월간 제주건축','[원고 제목]','[호수 · 연도]')]
wl=''.join(f'<li><span class="y">{y}</span><span class="t">{t}</span><span class="d">{d}</span></li>\n' for y,t,d in ws)
writing=f'''<section class="wrap page-h"><h1>글</h1><p>제주의 땅과 돌, 바람과 지붕, 마을과 길을 걸으며 씁니다. 대한건축사협회신문과 월간 제주건축 등에 글을 싣고 있습니다.</p></section>
<section class="wrap sec" style="padding-top:50px"><ul class="list">
{wl}</ul></section>'''
contact='''<section class="wrap page-h"><h1>설계 상담</h1><p>방문하실 때는 미리 연락 부탁드립니다.</p></section>
<section class="wrap contact">
<img src="images/office.jpg" alt="안덕 중산간서로의 아움건축사사무소">
<dl>
<dt>전화</dt><dd class="big-tel"><a href="tel:0648058599">064-805-8599</a></dd>
<dt>메일</dt><dd><a href="mailto:aumarchi@naver.com">aumarchi@naver.com</a></dd>
<dt>주소</dt><dd>제주특별자치도 서귀포시 안덕면 중산간서로 1615, 1층<br>(세계자동차&amp;피아노 박물관 건너편)</dd>
<dt>팩스</dt><dd>064-805-8577</dd>
<dt>근무 시간</dt><dd>월–금 09:00–17:00 · 주말 및 공휴일 휴무</dd>
<dt>사업자등록번호</dt><dd>664-18-01545</dd>
</dl>
</section>'''
for fn,title,body in [('index.html','작업',home),('about.html','소개',about),('activity.html','활동',activity),('writing.html','글',writing),('contact.html','연락',contact)]:
    open(os.path.join(OUT,fn),'w').write(page(fn,title,body))
