import subprocess,concurrent.futures as cf
S={"later/fi":"age mosavi bodan b oni k dirtar to list omade","later/fa":"اگه مساوی بودن، به اونی که دیرتر تو لیست اومده","last/fi":"age emtiaz ha mosavi bod, oni k akhar az hame to log omade aval biad","at once/fi":"age az qabl chizi montazer bod, 'out' jadidi k mojodish hast baz ham hamon moqe anjam mishe","at once/fa":"اگه از قبل چیزی منتظر بود، 'out' جدیدی که موجودیش هست باز هم همون موقع انجام میشه","at once/tb":"age az ghabl chizi montazer bood, 'out'-e jadidi ke mojoodish hast baz ham hamoon moghe anjam mishe"}
def q(a):
    m,k=a; r=subprocess.run(["claude","-p","--model",m,"--setting-sources","","--tools","","--no-session-persistence","--system-prompt","Translate the Persian sentence to English. Answer with the translation only."],input=S[k],capture_output=True,text=True); return m[7:13],k,r.stdout.strip()
with cf.ThreadPoolExecutor(2) as ex:
    for x in ex.map(q,[(m,k) for k in S for m in("claude-haiku-5-5",)*4+("claude-sonnet-5-5",)]): print(*x,sep=" | ")
