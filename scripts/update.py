import os,json,urllib.request,datetime,html, pathlib, sys
from collections import Counter
A=pathlib.Path('assets'); A.mkdir(exist_ok=True)
USER='umairmd385'
def api(query,variables):
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':variables}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'profile-generator'})
    with urllib.request.urlopen(req,timeout=45) as r: data=json.load(r)
    if data.get('errors'): raise RuntimeError(data['errors'])
    return data['data']['user']
def svg(name,title,body,w=720,h=180):
    (A/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{html.escape(title)}</title><rect width="100%" height="100%" rx="12" fill="#101b2d"/><g font-family="Arial,sans-serif" fill="#e6edf3"><text x="24" y="32" font-size="19" font-weight="bold" fill="#58d8df">{html.escape(title)}</text>{body}</g></svg>')
def label(x,y,t,size=15): return f'<text x="{x}" y="{y}" font-size="{size}">{html.escape(str(t))}</text>'
def snake(days, dark):
    bg='#101b2d' if dark else '#f6f8fa'; empty='#253247' if dark else '#e1e4e8'
    cells=''; coords=[]
    for i,week in enumerate(days):
        for d in week['contributionDays']:
            x=14+i*13;y=12+d['weekday']*13; coords.append((x+5,y+5)); c=d['contributionCount']; color=empty if not c else ['#196c48','#239b56','#45c878','#79e89a'][min(3,c//3)]
            cells+=f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="{color}"/>'
    path='M '+' L '.join(f'{x} {y}' for x,y in coords) if coords else ''
    motion=f'<circle r="4" fill="#f59e0b"><animateMotion dur="35s" repeatCount="indefinite" path="{path}"/></circle>' if path else ''
    (A/('snake-dark.svg' if dark else 'snake-light.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="730" height="116" viewBox="0 0 730 116"><title>Animated contribution grid</title><rect width="100%" height="100%" rx="8" fill="{bg}"/>{cells}{motion}</svg>')
if '--placeholder' in sys.argv:
    for n,t in [('github-stats.svg','GitHub statistics'),('top-languages.svg','Repository languages'),('contribution-graph.svg','Contribution activity'),('snake-dark.svg','Contribution animation'),('snake-light.svg','Contribution animation')]: svg(n,t,label(24,85,'Awaiting first successful GitHub Actions update.'))
    sys.exit()
u=api('query($login:String!){user(login:$login){followers{totalCount} contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{weekday contributionCount date}}}} repositories(privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false,first:1){totalCount}}}',{'login':USER})
cal=u['contributionsCollection']['contributionCalendar']; weeks=cal['weeks']
if '--snake' in sys.argv:
    snake(weeks,True); snake(weeks,False); sys.exit()
langs=Counter(); stars=0; cursor=None
while True:
    r=api('query($login:String!,$cursor:String){user(login:$login){repositories(privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false,first:50,after:$cursor){nodes{stargazerCount languages(first:100){edges{size node{name}}}} pageInfo{hasNextPage endCursor}}}}',{'login':USER,'cursor':cursor})['repositories']
    for repo in r['nodes']:
        stars+=repo['stargazerCount']
        for edge in repo['languages']['edges']: langs[edge['node']['name']]+=edge['size']
    if not r['pageInfo']['hasNextPage']: break
    cursor=r['pageInfo']['endCursor']
svg('github-stats.svg','Public GitHub statistics', ''.join(label(24,65+i*24,f'{k}: {v}') for i,(k,v) in enumerate([('Repositories',u['repositories']['totalCount']),('Stars earned',stars),('Followers',u['followers']['totalCount']),('Contributions (past year)',cal['totalContributions'])])))
body=''; total=sum(langs.values())
for i,(k,v) in enumerate(langs.most_common(5)):
    y=58+i*25; pct=100*v/total; body+=label(24,y,k,13)+f'<rect x="180" y="{y-11}" width="{pct*4:.2f}" height="10" rx="4" fill="#38bdf8"/>'+label(600,y,f'{pct:.1f}%',13)
svg('top-languages.svg','Public repository languages by bytes',body or label(24,80,'No language data available'),h=195)
body=''; counts=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]; m=max(counts+[1]);
for i,c in enumerate(counts):
    h=100*c/m; body+=f'<rect x="{24+i*12}" y="{150-h}" width="9" height="{h}" rx="2" fill="#38bdf8"/>'
svg('contribution-graph.svg','Weekly contributions — past year',body+label(24,172,'Updated '+datetime.date.today().isoformat(),12),h=190)
