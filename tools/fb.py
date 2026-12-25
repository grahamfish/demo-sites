import sys,subprocess,re,html
for u in sys.argv[1:]:
    fn='raw/'+re.sub(r'\W+','_',u.split('facebook.com/')[-1])[:80]+'.html'
    r=subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36','-H','Accept-Language: en-US,en;q=0.9','-H','Sec-Fetch-Mode: navigate','-H','Accept: text/html','-w','%{http_code} %{url_effective}','-o',fn,u],capture_output=True,text=True)
    t=open(fn,errors='replace').read()
    t=re.sub(r'\\u([0-9a-f]{4})',lambda m:chr(int(m[1],16)) if not 0xd800<=int(m[1],16)<0xe000 else '',html.unescape(t)).replace('\\/','/')
    if 'Log into Facebook' in t[:200000]: print('## LOGIN',u); continue
    print('##',u,r.stdout[:110],len(t))
    print(' title',re.findall(r'<title>(.*?)</title>',t)[:1]); print(' desc',re.findall(r'name="description" content="(.*?)" ?/>',t,re.S)[:1])
    print(' mails',[t[max(0,m.start()-50):m.end()+30].replace('\n',' ') for m in re.finditer(r'[\w.+-]+@[\w-]+\.(?:com|net|org)',t)][:4])
    print(' phones',sorted(set(re.findall(r'\(\d{3}\) \d{3}-\d{4}',t)))[:4],' sites',sorted(set(re.findall(r'"text":"((?:www\.)?[\w.-]+\.(?:com|net|site|co)[^"]{0,40})"',t)))[:4])
    import datetime
    print(' times',sorted({str(datetime.date.fromtimestamp(int(x))) for x in re.findall(r'"(?:creation_time|publish_time)":(\d{10})',t)})[-4:])
    print(' texts',list(dict.fromkeys(x for x in re.findall(r'"text":"([^"]{12,300})"',t)))[:14])
