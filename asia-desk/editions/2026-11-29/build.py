import json
from datetime import datetime,timedelta
from pathlib import Path
from PIL import Image
from render import frame
ROOT=Path(__file__).resolve().parent
stories=[
dict(desk='JAPAN',source='The Japan Times / AFP-Jiji',label='REGIONAL REPORT',headline='Manila seeks workers allegedly recruited for war',deck='Officials are verifying Filipinos’ circumstances in Russia after reports of deceptive civilian job offers.',url='https://www.japantimes.co.jp/news/2026/11/29/asia-pacific/philippines-workers-russian-army/',time='29 Nov · Date only · JST',published='2026-11-29',updated=None,timezone='Asia/Tokyo',precision='date',listing='https://www.japantimes.co.jp/latest-news/1/',position=2),
dict(desk='SOUTH KOREA',source='The Korea Herald',label='RETIREMENT',headline='Korea debates raising retirement age to 65',deck='A ruling-party proposal would phase in the increase by 2037. Unions and employers remain divided over wages and rehiring; the change is not enacted.',url='https://www.koreaherald.com/article/10952774',time='29 Nov · 11:10 KST · Published',published='2026-11-29T11:10:49+09:00',updated=None,timezone='Asia/Seoul',precision='second',listing='https://www.koreaherald.com/',position=2),
dict(desk='HONG KONG',source='South China Morning Post',label='PROPERTY ANALYSIS',headline='To Kwa Wan tender reveals uneven property market',deck='A Sunday analysis examines the HK$2.69 billion award, at least 22% below pre-tender valuations. Analysts cite strict terms and substantial local supply.',url='https://www.scmp.com/business/article/3376109/why-did-latest-ura-project-tender-come-least-22-below-market-valuation',time='29 Nov · 10:00 HKT · Published',published='2026-11-29T10:00:00+08:00',updated=None,timezone='Asia/Hong_Kong',precision='minute',listing='https://www.scmp.com/news/hong-kong',position=1),
dict(desk='SINGAPORE',source='The Straits Times',label='WEATHER OUTLOOK',headline='Year-end rains likely despite El Nino',deck='Experts expect cooler monsoon conditions; this remains an outlook.',url='https://www.straitstimes.com/singapore/environment/el-nino-unlikely-to-compromise-singapores-year-end-winter-of-cooler-weather-experts',time='29 Nov · 18:17 SGT · Updated',published='2026-11-29T12:00:00+08:00',updated='2026-11-29T18:17:00+08:00',timezone='Asia/Singapore',precision='minute',listing='https://www.straitstimes.com/global',position=1),
dict(desk='INDIA',source='The Indian Express',label='DELIMITATION',headline='DMK retains support after opposition talks',deck='Stalin reiterated his party’s support for the revised Bill after Sunday’s Chennai meeting with INDIA bloc leaders. The report describes a proposal, not enacted law.',url='https://indianexpress.com/article/political-pulse/mk-stalin-dmk-delimitation-bill-sonia-rahul-gandhi-india-bloc-chennai-10983674/',time='29 Nov · 18:57 IST · Published',published='2026-11-29T18:57:00+05:30',updated=None,timezone='Asia/Kolkata',precision='minute',listing='https://indianexpress.com/',position=1),
dict(desk='INDONESIA',source='The Jakarta Post',label='TRAVEL RESTRICTION',headline='Papuan activists barred from Vanuatu trip',deck='Twelve travelers remained at Bali’s airport Sunday after being stopped Friday. The government cited suspected separatist coordination; that allegation is not established here.',url='https://www.thejakartapost.com/indonesia/2026/11/29/bali-immigration-blocks-12-papuan-activists-bound-for-vanuatu',time='29 Nov · 16:47 WIB · Published',published='2026-11-29T16:47:01+07:00',updated=None,timezone='Asia/Jakarta',precision='second',listing='https://www.thejakartapost.com/indonesia/',position=1),
dict(desk='PAKISTAN',source='Dawn',label='AVIATION PLAN',headline='PIA outlines major fleet-order plan',deck='Its CEO targets early 2027; no completed purchase is announced.',url='https://www.dawn.com/news/2047899/pia-plans-to-place-largest-single-aircraft-order-in-pakistans-history-ceo',time='29 Nov · 18:23 PKT · Updated',published='2026-11-29',updated='2026-11-29T18:23:00+05:00',timezone='Asia/Karachi',precision='minute',listing='https://www.dawn.com/',position=2),
]
for s in stories:
 s['verified']=True
 s['published_precision']='date' if s['published'] and len(s['published'])==10 else ('not_exposed' if s['published'] is None else s['precision'])
 s['updated_precision']=s['precision'] if s['updated'] else 'not_exposed'
 s['verification_note']='Original publisher article and prominent listing checked. Missing separate timestamps remain null; local time zone and precision preserved.'
for i in (0,2,5):stories[i]['verification_note']+=' Direct access restricted; indexed publisher article content used.'
stories[0]['verification_note']+=' Date-only publication; exact hour unavailable. Sunday official response establishes current relevance. Recruitment allegations remain attributed.'
stories[1]['verification_note']+=' Sunday explainer of proposed reform; current talks resumed Friday. Proposal and planned legislation are not enactment.'
stories[2]['verification_note']+=' Fresh Sunday analysis of a tender awarded earlier this month; transaction is not described as occurring today. No updated time exposed.'
stories[3]['verification_note']+=' Forecast attributed to experts; not a guarantee or an emergency warning.'
stories[4]['display_timestamp']='2026-11-29T19:16:00+05:30'
stories[4]['verification_note']+=' First published 18:57 explicitly labeled. Header also shows 19:16 without an Updated label; retained separately as display_timestamp, not classified as an independently verified update. Sunday Chennai meeting is a new development.'
stories[5]['verification_note']+=' Sunday publication includes continuing airport situation Sunday afternoon. Government suspicion is attributed, not verified as fact. Travelers are not described as convicted.'
stories[6]['verification_note']+=' Publication date only; exact update exposed. CEO’s reported acquisition intention is not a placed order or completed purchase.'
data=dict(id='ASIA-20261129',date='2026-11-29',edition='Sunday, 29 November 2026',cutoff='29 NOV · 19:55 IST',window_start='2026-11-28T19:55:00+05:30',window_end='2026-11-29T19:55:00+05:30',release_tag='asia-desk-2026-11-29',stories=stories,selection_note='Up to first three prominent stories per source reviewed. Seven distinct events, with no repeated wire event across selections. Freshness uses explicit publication or update; date-only publication cannot establish exact hour. Current Sunday relevance separately recorded. Analysis, forecasts, allegations and plans remain labeled.')
data['reviewed_candidates']={'The Japan Times':['Spain politics','Philippine workers','Medical shopping'],'The Korea Herald':['Summit speculation','Retirement proposal','Seoul running routes'],'South China Morning Post':['Property tender analysis','Surgical safety','Clubhouse ceiling lights'],'The Straits Times':['Weather outlook','Red Sea escalation','Myanmar strikes'],'The Indian Express':['Chennai talks','Opposition outreach','Revised Bills explainer'],'The Jakarta Post':['Papuan travelers','Mine search ended','Bullying arrests'],'Dawn':['Provinces referendum','Airline plan','Iran live coverage']}
cutoff=datetime.fromisoformat(data['window_end'])
for s in stories:
 stamp=s['updated'] or s['published']
 if stamp and 'T' in stamp: assert cutoff-timedelta(hours=24)<=datetime.fromisoformat(stamp)<=cutoff,(s['source'],stamp)
(ROOT/'edition.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
out=ROOT/'slides';out.mkdir(exist_ok=True)
for i,s in enumerate([None]+stories):
 art=Image.open(ROOT/f'art/{i:02d}.png').convert('RGB')
 frame(data,i+1,art,s).save(out/f'{i+1:02d}.jpg',quality=87,optimize=True)
caption='Asia in Seven Headlines | 29 November 2026\n\nWork, public policy and regional developments across seven newspapers.\n\nTimes are local to each publisher. AI editorial illustrations.\n\nSources\n'+'\n'.join(s['url'] for s in stories)
assert len(caption)<2200
(ROOT/'caption.txt').write_text(caption)
board=Image.new('RGB',(864,540),'white')
for i,f in enumerate(sorted(out.glob('*.jpg'))):
 im=Image.open(f);assert im.size==(1080,1350)
 board.paste(im.resize((216,270)),((i%4)*216,(i//4)*270))
board.save(ROOT/'preview.jpg')
print('Rendered 8 slides; caption characters:',len(caption))
