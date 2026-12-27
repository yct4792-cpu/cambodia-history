"""从埃及页面的 app.js / index.html 改出柬埔寨版（会覆盖本页的 app.js 与 index.html）。"""
import re, os
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.dirname(here); src=os.path.join(out,'..','egypt-history')
def R(s, a, b, n=None):
    c=s.count(a); assert c, ('missing', a[:80]); return s.replace(a,b) if n is None else s.replace(a,b,n)
def cut(s, start, end, new):
    i=s.index(start); j=s.index(end,i); return s[:i]+new+s[j:]
a=open(os.path.join(src,'app.js'),encoding='utf-8').read()
# 首相（PM 列表）与国家元首（PRES 列表）
a=R(a,"sec('总理', 'Prime ministers', prs","sec('国家元首', 'Heads of state', prs")
a=R(a,"sec('总统', 'Prime Ministers', pms","sec('首相', 'Prime ministers', pms")
a=R(a,"sec('任内总理', 'Prime ministers at the time'","sec('任内国家元首', 'Heads of state at the time'")
a=a.replace("'Prime Ministers at the time'","'Prime ministers at the time'").replace("'Prime Ministers in their lifetime'","'Prime ministers in their lifetime'")
a=R(a,"`${ord(p.no)} prime minister`","`${ord(p.no)} head of state`"); a=R(a,"'Acting prime minister'","'Acting head of state'")
a=R(a,"`${ord(p.no)} president`","`${ord(p.no)} prime minister`"); a=R(a,"'Acting president'","'Acting prime minister'")
a=R(a,"第${p.no}任总理","第${p.no}位国家元首")
a=R(a,"T('代理总理', ","T('代理国家元首', ")
a=a.replace('总理','\x01').replace('总统','首相').replace('\x01','国家元首')
a=R(a,"第${p.no}位首相","第${p.no}位首相")
a=R(a,"'eg-lang'","'kh-lang'"); a=a.replace("'eg-theme'","'kh-theme'"); a=a.replace("'sisi'","'manet'")
a=R(a,"T('埃及历代全史', 'A Complete History of Egypt')","T('柬埔寨历代全史', 'A Complete History of Cambodia')")
a=cut(a,"const LINE = [","\nconst drawOverview","const LINE = ['funan', 'chenla', 'split', 'found', 'angkor2', 'surya1', 'surya2', 'j7', 'lateang', 'chaktomuk', 'longvek', 'udong', 'vietsiam', 'protect', 'japan', 'sangkum', 'republic', 'dk', 'prk', 'dual', 'hunsen', 'manet'];")
a=R(a,"'位法老与君主', 'pharaohs & rulers'","'位国王与统治者', 'kings & rulers'")
a=cut(a,"[PMS.filter(p => p.no).length + '+'","[EV.length","[PMS.filter(p => p.no).length, '位首相', 'prime ministers'], ")
a=cut(a,"  const curP = PMS.find","  $('groups').innerHTML",'''  const curP = PMS.find(p => p.cur), king = RL.find(r => r.p === 'manet');
  $('today').innerHTML = `<h3>${T('今日柬埔寨', 'Cambodia today')}</h3><div class="facts">
<div><span>${T('国名', 'Country')}</span>${NB('柬埔寨王国', 'Kingdom of Cambodia')}</div><div><span>${T('首都', 'Capital')}</span>${NB('金边', 'Phnom Penh')}</div>
<div><span>${T('国王', 'King')}</span><button type="button" class="lnk" data-r="${king.i}">${NB(king.t, king.te)}</button>（${T('2004年起', 'since 2004')}）</div>
<div><span>${T('首相', 'Prime Minister')}</span><button type="button" class="lnk" data-p="${curP.i}">${NB(curP.n, curP.en)}</button>（${T('2023年8月起', 'since August 2023')}）</div>
<div><span>${T('参议院主席', 'Senate President')}</span>${NB('洪森', 'Hun Sen')}</div><div><span>${T('国会主席', 'National Assembly President')}</span>${NB('昆索达莉', 'Khuon Sudary')}</div>
<div><span>${T('政体', 'System')}</span>${T('君主立宪制', 'Constitutional monarchy')}</div><div><span>${T('行政区划', 'Divisions')}</span>${T('金边与24个省', 'Phnom Penh and 24 provinces')}</div></div>
<p class="small">${T('现任职务核对于2026年12月。', 'Office-holders checked December 2026.')}</p>`;
''')
a=cut(a,"const SEG = [","\nconst Y = y =>","const SEG = [[-9000, -2000, .012], [-2000, -500, .02], [-500, 50, .12], [50, 802, .5], [802, 928, .75], [928, 944, 1.15], [944, 1177, .75], [1177, 1181, 4.6], [1181, 1431, .75], [1431, 1848, .65], [1848, 1863, 1.2], [1863, 1945, 1.8], [1945, 1975, 4], [1975, 1979, 4.6], [1979, 1989, 4], [1989, 1993, 8.8], [1993, NOW + 1, 4]];")
a=cut(a,"const REG = [","\nconst LANES","const REG = [[['柬埔寨各时期', 'Periods of Cambodian history'], PER.map(d => d.id).join(' ')]];")
a=cut(a,"const TICKS = [","\nconst drawGantt","const TICKS = [-9000, -2000, -500, 50, 550, 802, 1177, 1431, 1594, 1794, 1863, 1953, 1975, 1993, 2023];")
a=R(a,"r.p === 'd18'","D[r.p].g === 'ang'")
a=R(a,"const realRL = RL.filter(r => r.s != null && r.e != null);","const realRL = RL.filter(r => r.s != null && (r.e != null || r.p === 'manet'));")
a=R(a,"r.s <= b && r.e >= a && (!p","r.s <= b && (r.e ?? NOW) >= a && (!p")
a=R(a,"esc(span(r.s, r.e, r.ap))}</div><div><span>${T('时长'","esc(span(r.s, r.e, r.ap, r.p === 'manet'))}</div><div><span>${T('时长'")
a=cut(a,"const MODERN = [","\nconst LAND","const MODERN = [['金边', 'Phnom Penh', 104.92, 11.57], ['暹粒', 'Siem Reap', 103.86, 13.36], ['马德望', 'Battambang', 103.2, 13.1], ['西哈努克市', 'Sihanoukville', 103.53, 10.63], ['磅湛', 'Kampong Cham', 105.46, 12.0], ['胡志明市', 'Ho Chi Minh City', 106.7, 10.78], ['曼谷', 'Bangkok', 100.5, 13.75], ['万象', 'Vientiane', 102.6, 17.97], ['河内', 'Hanoi', 105.85, 21.03]];")
a=a.replace("GEO.minLon) * K * 30","GEO.minLon) * K * GEO.s").replace("(GEO.maxLat - lat) * 30","(GEO.maxLat - lat) * GEO.s")
a=R(a,"k === 'Egypt' ? ' in' : ''}\"/>`).join('');","k === 'Cambodia' ? ' in' : ''}\"/>`).join('') + `<path d=\"${GEO.lakes}\" class=\"lake\"/>`;")
a=R(a,"const w = 21 * GEO.k * 30, h = w * GEO.h / GEO.w; return [(20.5 - GEO.minLon) * GEO.k * 30, (GEO.maxLat - 34.5) * 30, w, h];","const w = 8 * GEO.k * GEO.s, h = w * GEO.h / GEO.w; return [(101 - GEO.minLon) * GEO.k * GEO.s, (GEO.maxLat - 15.8) * GEO.s, w, h];")
a,n=re.subn(r"<span style=\"--c:#a8a29e\">\$\{T\('斜线：今日争议地区', 'Hatched: areas disputed today'\)\}</span>","",a); assert n==1
a=a.replace('埃及大事','柬埔寨大事').replace('Egyptian events','Cambodian events').replace("T('埃及', 'Egypt')","T('柬埔寨', 'Cambodia')")
a=R(a,"$('wg').value || 'new'","$('wg').value || 'ang'")
a=a.replace("法老与君主', 'Rulers'","国王与统治者', 'Rulers'")
a=a.replace('1953','1945')
SRC='''// ===== 资料 =====
const SRC = [
  ['柬埔寨政府首相府新闻网', 'Press and Quick Reaction Unit (pressocm.gov.kh)', 'https://pressocm.gov.kh/en/'],
  ['柬埔寨文献中心', 'Documentation Center of Cambodia (DC-Cam)', 'https://dccam.org/'],
  ['柬埔寨法院特别法庭', 'Extraordinary Chambers in the Courts of Cambodia', 'https://www.eccc.gov.kh/en'],
  ['联合国教科文组织：柬埔寨世界遗产', 'UNESCO World Heritage: Cambodia', 'https://whc.unesco.org/en/statesparties/kh'],
  ['英文维基百科：柬埔寨历史', 'Wikipedia: History of Cambodia', 'https://en.wikipedia.org/wiki/History_of_Cambodia'],
  ['英文维基百科：首相列表', 'Wikipedia: Prime ministers of Cambodia', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Cambodia'],
  ['英文维基百科：2026年的柬埔寨', 'Wikipedia: 2026 in Cambodia', 'https://en.wikipedia.org/wiki/2026_in_Cambodia'],
  ['中文维基百科：柬埔寨历史', 'Chinese Wikipedia: History of Cambodia', wikiUrl('zh', '柬埔寨历史')],
  ['History Files：后吴哥时期君主年表', 'History Files: kings after Angkor', 'https://www.historyfiles.co.uk/KingListsFarEast/SouthEastCambodiaMiddle.htm'],
  ['Natural Earth（地图底图，公共领域）', 'Natural Earth (base map, public domain)', 'https://www.naturalearthdata.com/']
];
const drawSources = () => {
  const rows = [['时期', 'Periods', PER.length, '从史前到今天', 'Prehistory to today'],
    ['国王与统治者', 'Kings & rulers', RL.length, '吴哥诸王与十九世纪以后较全；扶南、真腊、金边与乌栋时期只收代表人物，年代多为约数', 'Fuller for Angkor and from the 19th century; representative for Funan, Chenla and the post-Angkor era, with approximate dates'],
    ['首相与国家元首', 'Prime ministers & heads of state', PMS.length + ' + ' + PR.length, '首相自1945年起（含代理）；国家元首为1970—1993年等非君主元首', 'Prime ministers since 1945 incl. acting; non-royal heads of state mainly 1970–93'],
    ['大事 / 故事 / 关系图', 'Events / stories / charts', `${EV.length} / ${ST.length} / ${GR.length}`, '传说故事已标明', 'Legends are marked'],
    ['法律 / 人物 / 同期世界', 'Laws / people / world', `${LW.length} / ${PP.length} / ${WD.length}`, '人物不含君主与首相', 'People exclude rulers and prime ministers'],
    ['古今地名 / 时代地图', 'Place names / maps', `${PL.length} / ${MAPS.length}`, '地图范围为手绘示意', 'Map extents are approximate'],
    ['视频', 'Videos', MD.length, '链接与标题来自2026年12月的网页搜索，未逐个播放试看', 'From a December 2026 web search; not watched']];
  const table = `<div class="scroll"><table><thead><tr><th>${T('内容', 'Content')}</th><th>${T('数量', 'Count')}</th><th>${T('说明', 'Notes')}</th></tr></thead><tbody>${rows.map(r => `<tr><td>${esc(T(r[0], r[1]))}</td><td>${r[2]}</td><td>${esc(T(r[3], r[4]))}</td></tr>`).join('')}</tbody></table></div>`;
  const zh = `<div class="note"><b>核对情况与较薄弱的部分：</b><br>
· 现任职务与2025—2026年时事查过网页来源（维基百科、星报、Khaosod、Cambodianess 等）。<br>
· 首相任期依英文维基百科列表；后吴哥君主年代参照 History Files。<br>
· 更早的年代、人物简介、故事和地名依据通行历史知识整理，没有逐条与来源核对。<br>
· 扶南、真腊与后吴哥时期史料少，不同来源的年代常有出入。<br>
· 传说故事（如龙女、甜瓜王、圣牛圣宝）已标明，不等于史实。<br>
· 红色高棉时期死亡人数是研究估计；与泰国、越南有关的领土问题，本页只陈述事实，不作判断。<br>
· 页内维基阅读、维基图片和视频播放需要联网，在 Claude 预览里会被拦截；装成手机应用需要网页版。</div>`;
  const en = `<div class="note"><b>How it was checked:</b> office-holders and 2025–26 events were checked against web sources. Prime-ministerial terms follow Wikipedia’s list and post-Angkor reigns follow History Files. Older dates, biographies, stories and place names follow standard accounts and were not each checked. Legends are marked. Khmer Rouge death tolls are estimates, and the page takes no side on border disputes. The in-page Wikipedia reader, pictures and videos are blocked inside the Claude preview.</div>`;
  $('srcBody').innerHTML = `<h3>${T('本页收录范围', 'What this page covers')}</h3>${table}${LANG === 'en' ? en : zh}<h3>${T('资料链接', 'Sources')}</h3><ul class="srcs">${SRC.map(([z, e, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(T(z, e))}</a></li>`).join('')}</ul>`;
};

'''
a=cut(a,"// ===== 资料 =====","// ===== 弹窗 =====",SRC)
a=R(a,"<b>${p.terms.map(t => t.a.slice(0, 4) + '—' + (t.cur ? T('今', 'now') : t.b.slice(0, 4))).join(', ')}</b>","<b>${p.terms.length > 2 ? p.s + '—' + p.e : p.terms.map(t => t.a.slice(0, 4) + '—' + (t.cur ? T('今', 'now') : t.b.slice(0, 4))).join(', ')}</b>")
open(os.path.join(out,'app.js'),'w',encoding='utf-8').write(a)

h=open(os.path.join(src,'index.html'),encoding='utf-8').read()
h=cut(h,'<meta name="claude:search"','<link rel="preconnect"','''<meta name="claude:search" content="一个中英文切换的柬埔寨通史网页，从史前、扶南、真腊、吴哥王朝、后吴哥、法国保护国、独立、红色高棉到2026年，有时间轴、国王、首相、大事、故事、人物关系图、古今地图、法律、名人和同期中国与世界等标签页。适合手机阅读。">
<meta name="description" content="柬埔寨历代全史：从史前到2026年的时期、国王与首相、大事、故事、关系图、古今地图，中英文对照。A complete bilingual history of Cambodia.">
''')
h=h.replace('埃及历代全史','柬埔寨历代全史').replace('content="埃及史"','content="柬埔寨史"').replace('A Complete History of Egypt','A Complete History of Cambodia')
h=h.replace('#14456b','#0b2e7a').replace('border-bottom:5px solid #d4a017','border-bottom:5px solid #c8102e')
def H(a_,b_):
    global h; h=R(h,a_,b_)
H('data-en="The Nile to today · dynasties, pharaohs, leaders, events">从尼罗河史前到今天 · 王朝、法老、总统总理、大事一览','data-en="Funan and Angkor to today · kings, leaders, events">从扶南、吴哥到今天 · 国王、首相、大事一览')
H('data-en="Pharaohs & rulers">法老君主','data-en="Kings & rulers">国王'); H('data-en="Presidents & PMs">总统总理','data-en="PMs & heads of state">首相元首')
H('data-en="Seven thousand years along the Nile">尼罗河七千年，一条线串起来','data-en="Two thousand years on the Mekong">湄公河两千年，一条线串起来')
H('data-en="Nine eras">九大历史阶段','data-en="Eight eras">八大历史阶段')
H('data-en="Arranged in nine eras. Tap a card to read more.">按九个历史阶段排列','data-en="Arranged in eight eras. Tap a card to read more.">按八个历史阶段排列')
h,n=re.subn(r'data-en="Time runs from top to bottom; rival states[^"]*">[^<]*','data-en="Time runs from top to bottom. Early ages are compressed. Striped bars are periods rather than single dynasties. Tap a bar for details.">纵向从上到下为时间。早期年代按比例压缩。斜纹表示“时期”而非单一王朝。点色条看详情。',h); assert n==1
h=h.replace('各地政权并立时间轴','历代时间轴').replace('data-en="Parallel timeline"','data-en="Timeline"')
H('data-en="Pharaohs, kings, caliphs and sultans">历代法老、国王、哈里发与苏丹','data-en="Kings, queens and rulers">历代国王、女王与统治者')
H('(e.g. Tutankhamun, Cleopatra, 拉美西斯).">可按历史阶段筛选，或搜索中英文名字（例如“图坦卡蒙”“Cleopatra”“拉美西斯”）。','(e.g. Jayavarman, Sihanouk, 苏利耶).">可按历史阶段筛选，或搜索中英文名字（例如“阇耶跋摩”“Sihanouk”“苏利耶”）。')
H('data-en="Presidents and prime ministers since 1952">1952年以来的总统与总理','data-en="Prime ministers and heads of state">首相与国家元首')
H('data-en="Each stripe is one presidential term since 1953, coloured by party. Tap a stripe or a name for details.">下面每一段色条代表一位总统（或代理元首）的任期','data-en="Each stripe is one prime-ministerial term since 1945, coloured by party. Tap a stripe or a name for details.">下面每一段色条代表一段首相任期')
H('placeholder="搜索总统" data-ph-en="Search presidents" aria-label="搜索总统"','placeholder="搜索首相" data-ph-en="Search prime ministers" aria-label="搜索首相"')
H('data-en="Prime ministers since 1952">1952年以来的总理','data-en="Non-royal heads of state">非君主的国家元首（1970—1993）')
H('data-en="Table of presidents">总统总表','data-en="Table of prime ministers">首相总表')
H('data-ph-en="Search, e.g. pyramid, canal"','data-ph-en="Search, e.g. Angkor, canal"'); H('搜索事件，例如“金字塔”“运河”','搜索事件，例如“吴哥”“运河”')
H('data-en="Stories from Egyptian history">埃及历史故事','data-en="Stories from Cambodian history">柬埔寨历史故事')
H('金框是君主，点任何人','金框是君主或领导人，点任何人')
h,n=re.subn(r'data-en="Thinkers, scientists, writers, artists, queens[^"]*">[^<]*','data-en="Monks, writers, artists, builders, survivors and more (rulers and prime ministers have their own tabs).">僧人、作家、艺术家、建筑师、幸存者等（国王与首相另见各自标签）。',h); assert n==1
h,n=re.subn(r'data-en="From the ancient idea of Maat[^"]*">[^<]*','data-en="From Angkor’s temple inscriptions to the 2026 anti-scam law.">从吴哥碑铭到2026年的反诈骗法。',h); assert n==1
H('data-en="Egypt, China and the world">同期埃及、中国与世界','data-en="Cambodia, China and the world">同期柬埔寨、中国与世界')
H('data-en="Egyptian events mixed in date order with what was happening in China and the rest of the world.">把埃及大事','data-en="Cambodian events mixed in date order with what was happening in China and the rest of the world.">把柬埔寨大事')
H('data-en="Each Egyptian period and the Chinese dynasties of its time">埃及各时期对应的中国朝代','data-en="Each Cambodian period and the Chinese dynasties of its time">柬埔寨各时期对应的中国朝代')
H('<th data-en="Egypt">埃及</th>','<th data-en="Cambodia">柬埔寨</th>')
H('data-en="Presidents by time in office (years)">历任总统任期（年）','data-en="Prime ministers by time in office (years)">历任首相任期（年）')
H('data-en="Years in power by party since 1953">1953年以来各政党执政年数','data-en="Years as prime minister by party since 1945">1945年以来各政党任首相年数')
H('data-en="Reigns in the 18th Dynasty (years)">第十八王朝法老在位年数','data-en="Reigns of the Angkorian kings (years)">吴哥诸王在位年数')
H('footer{padding-right:72px;padding-bottom:56px}\n</style>','footer{padding-right:72px;padding-bottom:56px}\nsvg.map .lake{fill:var(--sea);stroke:#60a5c8;stroke-width:1}\n:root[lang=en] .ribbon button{min-width:112px}:root[lang=en] .ribbon b{font-size:15px;overflow-wrap:anywhere}\n</style>')
open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(h)
left=[l for l in (h+a).split('\n') if re.search('埃及|Egypt|法老|[Pp]haraoh|尼罗|Nile|总统|[Pp]resident|sisi|开罗|Cairo',l)]
print('leftover lines:',len(left)); [print(' ',x[:170]) for x in left]
