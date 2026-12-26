"""Tables of the README, from results/*.jsonl. usage: python3 score.py"""
import json,collections,random
NOT_COUNTED={("order_total",9),("username",6),("top_errors",5)}  # checks with more than one fair answer
R=[json.loads(l) for f in("claude_code","opencode") for l in open(f"results/{f}.jsonl")]
R=[r for r in R if not(r["model"]=="claude-haiku-4-5" and r["rep"]>2)]  # four extra runs from a first plan with five repeats
wrong=lambda r:[i for i,o in enumerate(r["ok"]) if not o and (r["task"],i) not in NOT_COUNTED]
C=collections.defaultdict(list)
for r in R: C[r["model"],r["lang"]].append(r)
M=sorted({r["model"] for r in R},key=lambda m:(-sum(not wrong(r) for r in C[m,"fi"])/len(C[m,"fi"]),m))
cell=lambda m,l:f"{sum(not wrong(r) for r in C[m,l])}/{len(C[m,l])}"
print("| Model | English | Persian script | Finglish |\n| :-- | --: | --: | --: |")
for m in M: print(f"| {m.split('/')[-1]} | "+" | ".join(cell(m,l) for l in("en","fa","fi"))+" |")
print("\nRepairs, claude-haiku-5-5, first ten tasks: textbook spelling",cell("claude-haiku-5-5","tb"),"| translate first",cell("claude-haiku-5-5","tr"))
S=[r for r in R if "mistral" not in r["model"]]
for l in("en","fa","fi"):
    v=[r for r in S if r["lang"]==l]; w=[r for r in v if wrong(r)]
    print(f"\n{l}: {len(w)} wrong of {len(v)} (without Mistral)",dict(collections.Counter(r["task"] for r in w).most_common()))
bill=[r for r in S if r["task"]=="split_bill" and r["lang"]=="fi"]; same=[r for r in bill if wrong(r)==[1,2,6,8]]
print(f"\nsplit_bill in Finglish: {len(same)} of {len(bill)} runs give ties to the earlier person, {len({r['model'] for r in same})} models")
T=sorted({r["task"] for r in S}); MM=[m for m in M if "mistral" not in m]
def rate(t,l,m): v=[bool(wrong(r)) for r in C[m,l] if r["task"]==t]; return sum(v)/len(v)
d=[sum(rate(t,"fi",m)-rate(t,"fa",m) for m in MM)/len(MM) for t in T]; random.seed(1)
b=sorted(sum(random.choices(d,k=len(d)))/len(d) for _ in range(20000))
print(f"\nFinglish minus Persian script, share of wrong runs, equal weight per model: {100*sum(d)/len(d):.0f} points, 95% interval over tasks {100*b[500]:.0f} to {100*b[19499]:.0f}")
