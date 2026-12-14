import json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
p=Path('data/feed.json'); old=json.loads(p.read_text()); items={}; errors=[]
queries=[('지원공상군경','지원공상군경 뉴스'),('보훈대상자 위탁병원 OR 보훈수당 OR 보훈급여금','보훈정책 뉴스'),('보훈 채용 site:job.alio.go.kr','잡알리오 검색 후보'),('보훈 채용 site:mpva.go.kr','보훈부 채용 검색 후보')]
for q,kind in queries:
 try:
  url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':q,'hl':'ko','gl':'KR','ceid':'KR:ko'})
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as r: root=ET.fromstring(r.read())
  for x in root.findall('./channel/item')[:20]:
   link=x.findtext('link',''); title=x.findtext('title','')
   if link.startswith('https://') and title: items[link]={'title':title,'url':link,'kind':kind,'date':x.findtext('pubDate','')}
 except Exception as e:
  errors.append(kind+' 수집 실패: '+type(e).__name__)
  for x in old['items']:
   if x['kind']==kind: items[x['url']]=x
p.write_text(json.dumps({'updated':datetime.now(timezone.utc).isoformat(),'items':list(items.values()),'errors':errors},ensure_ascii=False,indent=2))
