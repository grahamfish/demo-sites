import sys,subprocess,re,html,os
D=os.path.dirname(os.path.abspath(__file__))+"/_r/"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
import time,datetime
for u in sys.argv[1:]:
    f=D+re.sub(r'\W+','_',u)[-60:]+'.html'
    r=subprocess.run(['curl','-sL','-m','30','-A',UA,'-H','Accept-Language: en-US','-H','Accept: text/html','-H','Sec-Fetch-Mode: navigate','-o',f,'-w','%{http_code} %{size_download}',u],capture_output=True,text=True)
    t=open(f,errors='ignore').read() if os.path.exists(f) else ''
    s=html.unescape(t).replace('\\u0040','@').replace('\\/','/')
    title=re.search(r'og:title" content="(.*?)"',t); d=re.search(r'og:description" content="(.*?)"',t)
    print('##',u,r.stdout,html.unescape(title.group(1)) if title else ''); print('  D:',html.unescape(d.group(1))[:400] if d else '')
    print('  E:',{m.group(0) for m in re.finditer(r'[\w.+-]+@[\w-]+\.\w+(?:\.\w+)?',s)} , 'P:',set(re.findall(r'\(\d{3}\) \d{3}-\d{4}',s)))
    ts=sorted({int(x) for x in re.findall(r'"(?:creation_time|publish_time)":(\d{10})',s)})
    print('  T:',[datetime.date.fromtimestamp(x).isoformat() for x in ts][-4:], 'closed' if 'ermanently closed' in s else '')
    for x in list(dict.fromkeys(re.findall(r'"text":"((?:[^"\\]|\\.){25,400})"',s)))[:9]: print('   -',x[:300])
    time.sleep(1)
