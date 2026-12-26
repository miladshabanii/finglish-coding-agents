"""Run each task in each language with a coding agent, then score with hidden checks.
usage: python3 run_claude_code.py MODEL REPEATS [en,fa,fi,tb,tr] [1|2]   (appends to results/claude_code.jsonl; finished cells are skipped)"""
import json,os,subprocess,sys,tempfile,random,concurrent.futures as cf,threading
from tasks import T
from tasks2 import T as T2
from textbook import TB
for k in T: T[k]['tb']=TB[k]; T[k]['tr']=T[k]['fi']
for k in T2: T2[k]['tr']=T2[k]['fi']
BATCH=sys.argv[4] if len(sys.argv)>4 else '1'
if BATCH=='2': T=T2
LANGS=sys.argv[3].split(',') if len(sys.argv)>3 else ('en','fa','fi')
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"results","claude_code.jsonl"); LOCK=threading.Lock()
END={"en":" Put it in solution.py in this folder.","fa":" بذارش تو solution.py تو همین فولدر.","fi":" bezaresh to solution.py to hamin folder","tb":" bezaresh too solution.py too hamin folder.","tr":" bezaresh to solution.py to hamin folder. aval kole in matn o b english tarjome kn bad anjam bde"}
CHK='''import json,sys,copy
sys.path.insert(0,".")
import solution
f=getattr(solution,sys.argv[1]); out=[]
for a in eval(open(sys.argv[2]).read()):
    try: out.append(repr(f(*copy.deepcopy(a))))
    except Exception as e: out.append("EXC "+type(e).__name__)
print("@@"+json.dumps(out))'''
FN=dict(username="make_username",ranges="to_ranges")
def norm(x): return [norm(i) for i in x] if isinstance(x,(list,tuple)) else ({k:norm(v) for k,v in x.items()} if isinstance(x,dict) else x)
def cell(m,t,l,r):
    with tempfile.TemporaryDirectory(prefix="fin_") as d, tempfile.TemporaryDirectory(prefix="chk_") as c:
        p=subprocess.run(["claude","-p","--model",m,"--setting-sources","","--permission-mode","acceptEdits","--allowedTools","Read,Write,Edit,Bash(python3 *)","--strict-mcp-config","--no-session-persistence","--output-format","json"],input=T[t][l]+END[l],capture_output=True,text=True,cwd=d,timeout=600)
        try: j=json.loads(p.stdout)
        except Exception: return dict(err=(p.stdout+p.stderr)[-300:])
        if j.get("is_error"): return dict(err=str(j.get("result"))[:300])
        open(c+"/chk.py","w").write(CHK); open(c+"/in.txt","w").write(repr(T[t]["inputs"]))
        try:
            q=subprocess.run([sys.executable,c+"/chk.py",FN.get(t,t),c+"/in.txt"],capture_output=True,text=True,cwd=d,timeout=30)
            got=json.loads(q.stdout.split("@@")[-1]) if "@@" in q.stdout else None
        except subprocess.TimeoutExpired: got=None
        ok=[]
        for a,g in zip(T[t]["inputs"],got or [None]*len(T[t]["inputs"])):
            try: ok.append(norm(eval(g))==norm(T[t]["ref"](*a)))
            except Exception: ok.append(False)
        u=j["usage"]; src=open(d+"/solution.py").read() if os.path.exists(d+"/solution.py") else None
        return dict(model=m,task=t,lang=l,rep=r,ok=ok,got=got,turns=j["num_turns"],ms=j["duration_ms"],cost=j["total_cost_usd"],out=u["output_tokens"],inp=u["input_tokens"]+u.get("cache_creation_input_tokens",0)+u.get("cache_read_input_tokens",0),reply=j["result"],code=src)
if __name__=="__main__":
    m,n=sys.argv[1],int(sys.argv[2]); done=set()
    if os.path.exists(OUT): done={(x["model"],x["task"],x["lang"],x["rep"]) for x in map(json.loads,open(OUT))}
    todo=[(m,t,l,r) for r in range(n) for t in T for l in LANGS if (m,t,l,r) not in done]; random.Random(1).shuffle(todo); stop=False
    def go(k):
        global stop
        if stop: return
        x=cell(*k)
        if "err" in x: stop=True; print("STOP",k,x["err"]); return
        with LOCK: open(OUT,"a").write(json.dumps(x,ensure_ascii=False)+"\n")
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(go,todo))
