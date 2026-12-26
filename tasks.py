"""Ten small tasks, each written in English (en), Persian script (fa) and the author's style of Finglish (fi).
Same facts in every form; English technical words stay English. ref_* gives the expected answer."""
import re, datetime as dt
T={}
def task(name,en,fa,fi,inputs):
    def d(f): T[name]=dict(en=en,fa=fa,fi=fi,inputs=inputs,ref=f); return f
    return d

@task("order_total",
"Write order_total(items, code). items is a list of (price, qty). If the qty of a line is more than 10, take 5 percent off that line. If code is 'VIP' and the sum is more than 100, take 20 off the sum. If code is 'HALF', only the most expensive line (after its own discount) becomes half price. Round the result to 2 decimals. An empty list gives 0.",
"تابع order_total(items, code) رو بنویس. items یه لیست از (price, qty) هست. اگه qty یه خط بیشتر از ۱۰ بود، ۵ درصد از همون خط کم کن. اگه code برابر 'VIP' بود و جمع بیشتر از ۱۰۰ بود، ۲۰ تا از جمع کم کن. اگه code برابر 'HALF' بود، فقط گرون‌ترین خط (بعد از تخفیف خودش) نصف قیمت بشه. نتیجه رو تا ۲ رقم اعشار گرد کن. لیست خالی 0 بده.",
"tabe order_total(items, code) o bnvis. items ye list az (price, qty) hast. age qty ye khat bishtar az 10 bod, 5 darsad az hamon khat kam kn. age code 'VIP' bod o jam bishtar az 100 bod, 20 ta az jam kam kn. age code 'HALF' bod, faqat geron tarin khat (bad az takhfif khodesh) nesf qeymat beshe. natije o ta 2 raqam ashar gerd kn. list khali 0 bede",
[([(10,2)],""),([(10,11)],""),([(10,10)],""),([(50,3)],"VIP"),([(50,2)],"VIP"),([(10,11),(100,1)],"HALF"),([(10,11),(106,1)],"HALF"),([],"VIP"),([(3.333,1)],""),([(9.5,11),(1,3)],"VIP")])
def r(items,code):
    l=[p*q*(0.95 if q>10 else 1) for p,q in items]
    if not l: return 0
    s=sum(l)
    if code=="VIP" and s>100: s-=20
    if code=="HALF": s-=max(l)/2
    return round(s,2)

@task("top_errors",
"Write top_errors(lines, n). Each line looks like 'LEVEL service message'. Count only ERROR and FATAL; each FATAL counts as 3. Upper or lower case in the service name does not matter, return it in lower case. Ignore lines with fewer than 3 parts. Return the n services with the highest score as a list of (service, score). If scores are equal, the one that appeared last in the log comes first.",
"تابع top_errors(lines, n) رو بنویس. هر خط این شکلیه 'LEVEL service message'. فقط ERROR و FATAL رو بشمار؛ هر FATAL سه تا حساب میشه. حروف بزرگ و کوچیک تو اسم service مهم نیست، با حروف کوچیک برگردون. خط‌هایی که کمتر از ۳ قسمت دارن رو نادیده بگیر. n تا service با بیشترین امتیاز رو به شکل لیست (service, score) برگردون. اگه امتیازها مساوی بود، اونی که آخر از همه تو لاگ اومده اول بیاد.",
"tabe top_errors(lines, n) o bnvis. har khat in shekliye 'LEVEL service message'. faqat ERROR o FATAL o beshmar, har FATAL 3 ta hesab mishe. horof bozorg o kochik to esm service mohem nist, ba horof kochik bargardon. khat haE k kamtar az 3 qesmat daran o nadide begir. n ta service ba bishtarin emtiaz o b shekl list (service, score) bargardon. age emtiaz ha mosavi bod, oni k akhar az hame to log omade aval biad",
[(["ERROR a x","ERROR b y","ERROR a z"],2),(["FATAL a x","ERROR b y","ERROR b z"],2),(["ERROR A x","ERROR a y","ERROR b z"],5),(["ERROR a","ERROR b y"],5),(["ERROR a x","ERROR b y"],2),(["ERROR a x","ERROR b y","INFO a z"],2),(["WARN a x"],3),(["ERROR a x y z","ERROR b y","ERROR c q"],1),([],2)])
def r(lines,n):
    s={};last={}
    for i,l in enumerate(lines):
        p=l.split()
        if len(p)<3 or p[0] not in("ERROR","FATAL"): continue
        k=p[1].lower(); s[k]=s.get(k,0)+(3 if p[0]=="FATAL" else 1); last[k]=i
    return sorted(s.items(),key=lambda x:(-x[1],-last[x[0]]))[:n]

@task("free_slots",
"Write free_slots(busy, start, end, minutes). Times are like '09:30'. busy is a list of (from, to), it can be unsorted and overlapping. Between start and end, return the free gaps that are at least minutes long, as a list of (from, to). After every busy block a 10 minute rest is needed before the free gap starts. No rest is needed before a busy block.",
"تابع free_slots(busy, start, end, minutes) رو بنویس. ساعت‌ها مثل '09:30' هستن. busy یه لیست از (from, to) هست، ممکنه مرتب نباشه و روی هم افتاده باشه. بین start و end، فاصله‌های خالی که حداقل به اندازه minutes هستن رو به شکل لیست (from, to) برگردون. بعد از هر بلوک busy ده دقیقه استراحت لازمه تا فاصله خالی شروع بشه. قبل از بلوک busy استراحت لازم نیست.",
"tabe free_slots(busy, start, end, minutes) o bnvis. saat ha mesle '09:30' hastan. busy ye list az (from, to) hast, momkene moratab nabashe o roye ham oftade bashe. beyn start o end, fasele haye khali k hadeaqal b andaze minutes hastan o b shekl list (from, to) bargardon. bad az har block busy 10 daqiqe esterahat lazeme ta fasele khali shoro beshe. qabl az block busy esterahat lazem nist",
[([("10:00","11:00")],"09:00","12:00",30),([("11:00","11:30"),("10:00","11:10")],"09:00","13:00",60),([],"09:00","10:00",30),([("09:00","09:30")],"09:00","10:00",20),([("09:00","09:30")],"09:00","10:00",21),([("10:00","10:30"),("10:35","11:00")],"09:00","11:10",5),([("08:00","09:15")],"09:00","10:00",30),([("09:00","12:00")],"09:00","12:00",1)])
def r(busy,start,end,m):
    I=lambda s:int(s[:2])*60+int(s[3:]); O=lambda x:f"{x//60:02d}:{x%60:02d}"
    c=I(start);e=I(end);out=[]
    for a,b in sorted((I(a),I(b)) for a,b in busy):
        if b<=I(start)-10 or a>=e: continue
        if a-c>=m and a>c: out.append((O(c),O(a)))
        c=max(c,b+10)
    if e-c>=m and e>c: out.append((O(c),O(e)))
    return out

@task("username",
"Write make_username(full_name, taken). Take the first letter of the first name and then the whole last name, all in lower case, only letters a to z. The result has at most 8 characters. If it is already in taken, put a number at the end, starting from 2; with the number it must still have at most 8 characters, so cut the name, not the number. If there is only one name, use that name.",
"تابع make_username(full_name, taken) رو بنویس. حرف اول اسم و بعد کل فامیلی رو بگیر، همه با حروف کوچیک، فقط حروف a تا z. نتیجه حداکثر ۸ کاراکتر باشه. اگه از قبل تو taken بود، یه عدد آخرش بذار که از ۲ شروع میشه؛ با عدد هم باید حداکثر ۸ کاراکتر باشه، پس اسم رو کوتاه کن نه عدد رو. اگه فقط یه اسم بود، همون اسم رو استفاده کن.",
"tabe make_username(full_name, taken) o bnvis. harf aval esm o bad kole family o begir, hame ba horof kochik, faqat horof a ta z. natije hadeaksar 8 character bashe. age az qabl to taken bod, ye adad akharesh bezar k az 2 shoro mishe, ba adad ham bayad hadeaksar 8 character bashe, pas esm o kotah kn na adad o. age faqat ye esm bod, hamon esm o estefade kn",
[("Ada Lovelace",[]),("Ada Byron",[]),("Ada Byron",["abyron"]),("Ada Byron",["abyron","abyron2"]),("Ada Lovelace",["alovelac"]),("Plato",[]),("Mary Jane O'Neil",[]),("Ada Lovelace",["alovelac"]+["alovela%d"%i for i in range(2,10)]),("Li Wu",["lwu"])])
def r(n,taken):
    p=[re.sub("[^a-z]","",x.lower()) for x in n.split()]
    b=p[0] if len(p)==1 else p[0][0]+p[-1]
    u=b[:8];i=2
    while u in taken: u=b[:8-len(str(i))]+str(i); i+=1
    return u

@task("split_bill",
"Write split_bill(total, weights). total is in cents and weights is a list of numbers. Split the total in proportion to the weights and round every share down to whole cents. Give the cents that are left, one by one, first to the person with the smallest weight; if equal, to the one later in the list. A person with weight 0 pays nothing and gets no extra cent. The sum must be exactly total.",
"تابع split_bill(total, weights) رو بنویس. total به سنت هست و weights یه لیست عدده. total رو به نسبت weights تقسیم کن و هر سهم رو به پایین گرد کن که سنت کامل بشه. سنت‌هایی که اضافه میمونه رو یکی یکی بده، اول به کسی که کمترین weight رو داره؛ اگه مساوی بودن، به اونی که دیرتر تو لیست اومده. کسی که weight صفر داره هیچی نمیده و سنت اضافه هم نمیگیره. جمع باید دقیقا total باشه.",
"tabe split_bill(total, weights) o bnvis. total b cent hast o weights ye list adad. total o b nesbat weights taqsim kn o har sahm o b paein gerd kn k cent kamel beshe. cent haE k ezafe mimone o yki yki bede, aval b kasi k kamtarin weight o dare, age mosavi bodan b oni k dirtar to list omade. kasi k weight 0 dare hichi nemide o cent ezafe ham nemigire. jam bayad daqiqan total bashe",
[(100,[1,1]),(100,[1,1,1]),(101,[1,1,1]),(100,[3,2,1]),(100,[0,1,2]),(10,[1,2,4]),(7,[1,1,1,1]),(1,[5,1]),(100,[0,1,1,1])])
def r(t,w):
    s=sum(w); o=[t*x//s for x in w]; k=[i for i in sorted(range(len(w)),key=lambda i:(w[i],-i)) if w[i]>0]
    for j in range(t-sum(o)): o[k[j%len(k)]]+=1
    return o

@task("quiz_score",
"Write quiz_score(answers, key). Both are strings of the same length, '-' in answers means blank. Correct is +3, wrong is -1, blank is 0. Each time there are 3 wrong answers in a row, subtract 2 more points and start counting the row again from zero. A blank does not break the row, but a correct answer does. If the final score is below zero, return 0.",
"تابع quiz_score(answers, key) رو بنویس. هر دو رشته با طول برابر هستن، '-' تو answers یعنی خالی. درست +۳، غلط -۱، خالی ۰. هر بار که ۳ تا غلط پشت سر هم شد، ۲ امتیاز دیگه هم کم کن و شمارش پشت سر هم رو دوباره از صفر شروع کن. خالی پشت سر هم بودن رو قطع نمیکنه، ولی جواب درست قطع میکنه. اگه امتیاز آخر زیر صفر بود، 0 برگردون.",
"tabe quiz_score(answers, key) o bnvis. har 2 ta string ba tool barabar hastan, '-' to answers yani khali. dorost +3, qalat -1, khali 0. har bar k 3 ta qalat posht sar ham shod, 2 emtiaz dg ham kam kn o shomaresh posht sar ham o dobare az 0 shoro kn. khali posht sar ham bodan o qat nmikne, vali javab dorost qat mikne. age emtiaz akhar zir 0 bod, 0 bargardon",
[("ABCD","ABCD"),("ABCDA","ABCDB"),("AAAAABBB","AAAAAAAA"),("AAAAAB-BB","AAAAAAAAA"),("AAAAABBAB","AAAAAAAAA"),("AAAAAABBBBBB","AAAAAAAAAAAA"),("BBB","AAA"),("---","AAA"),("AAAAABBBB","AAAAAAAAA")])
def r(a,k):
    s=0;c=0
    for x,y in zip(a,k):
        if x=="-": continue
        if x==y: s+=3;c=0
        else:
            s-=1;c+=1
            if c==3: s-=2;c=0
    return max(s,0)

@task("merge_rows",
"Write merge_rows(old, new). Both are lists of dicts with an 'id'. A value from new replaces the old one, except when it is None. If a row in new has 'deleted': True, remove that row from the result. Rows that are only in new go to the beginning of the list, in the same order as in new, and None values are left out of them. The other rows keep the order of old. Do not change the inputs.",
"تابع merge_rows(old, new) رو بنویس. هر دو لیست dict هستن که 'id' دارن. مقدار new جای مقدار old رو میگیره، مگر اینکه None باشه. اگه یه ردیف تو new مقدار 'deleted': True داشت، اون ردیف رو از نتیجه حذف کن. ردیف‌هایی که فقط تو new هستن برن اول لیست، به همون ترتیبی که تو new هستن، و مقدارهای None ازشون حذف بشه. بقیه ردیف‌ها ترتیب old رو نگه دارن. ورودی‌ها رو تغییر نده.",
"tabe merge_rows(old, new) o bnvis. har 2 ta list dict hastan k 'id' daran. meqdar new jaye meqdar old o migire, magar ink None bashe. age ye radif to new 'deleted': True dasht, on radif o az natije hazf kn. radif haE k faqat to new hastan beran aval list, b hamon tartibi k to new hastan, o meqdar haye None azashon hazf beshe. baqie radif ha tartib old o negah daran. vorodi ha o taqir nade",
[([{"id":1,"a":1}],[{"id":1,"a":2}]),([{"id":1,"a":1}],[{"id":1,"a":None,"b":3}]),([{"id":1},{"id":2}],[{"id":1,"deleted":True}]),([{"id":1}],[{"id":3,"x":1},{"id":2,"x":None}]),([{"id":2},{"id":1}],[{"id":1,"z":0},{"id":5}]),([],[{"id":9,"deleted":True}]),([{"id":1,"a":5}],[])])
def r(old,new):
    N={x["id"]:x for x in new};O={x["id"] for x in old}
    f=lambda x:{k:v for k,v in x.items() if v is not None}
    out=[f(x) for x in new if x["id"] not in O and not x.get("deleted")]
    for x in old:
        n=N.get(x["id"],{})
        if n.get("deleted"): continue
        out.append({**x,**f(n)})
    return out

@task("next_run",
"Write next_run(now, days, time, holidays). now is like '2026-12-25 14:00', days is a list like ['mon','thu'], time is like '09:00', holidays is a list of dates like '2026-12-28'. Return the next run after now in the same format as now. If now is exactly the run time, return the following one. If a run falls on a holiday, do not drop it: do it on the day before at 18:00, but only if that is after now; otherwise go to the next one.",
"تابع next_run(now, days, time, holidays) رو بنویس. now مثل '2026-12-25 14:00' هست، days یه لیست مثل ['mon','thu']، time مثل '09:00'، و holidays یه لیست تاریخ مثل '2026-12-28'. اجرای بعدی بعد از now رو با همون فرمت now برگردون. اگه now دقیقا همون زمان اجرا بود، بعدیش رو برگردون. اگه یه اجرا افتاد روی تعطیلی، حذفش نکن: روز قبلش ساعت 18:00 انجامش بده، ولی فقط اگه اون زمان بعد از now باشه؛ وگرنه برو سراغ بعدی.",
"tabe next_run(now, days, time, holidays) o bnvis. now mesle '2026-12-25 14:00' hast, days ye list mesle ['mon','thu'], time mesle '09:00', holidays ye list tarikh mesle '2026-12-28'. ejraye badi bad az now o ba hamon format now bargardon. age now daqiqan hamon zaman ejra bod, badish o bargardon. age ye ejra oftad roye tatili, hazfesh nakon: roz qablesh saat 18:00 anjamesh bde, vali faqat age on zaman bad az now bashe, vagarna boro soraqe badi",
[("2026-12-25 14:00",["mon","thu"],"09:00",[]),("2026-12-28 09:00",["mon","thu"],"09:00",[]),("2026-12-28 08:59",["mon"],"09:00",[]),("2026-12-25 14:00",["mon","thu"],"09:00",["2026-12-28"]),("2026-12-27 18:30",["mon","thu"],"09:00",["2026-12-28"]),("2026-12-27 18:00",["mon","thu"],"09:00",["2026-12-28"]),("2026-12-31 10:00",["fri"],"07:30",[])])
def r(now,days,time,hol):
    F="%Y-%m-%d %H:%M"; n=dt.datetime.strptime(now,F); D="mon tue wed thu fri sat sun".split()
    for i in range(0,400):
        d=n.date()+dt.timedelta(i)
        if D[d.weekday()] in days:
            x=dt.datetime.strptime(f"{d} {time}",F)
            if str(d) in hol: x=dt.datetime.strptime(f"{d-dt.timedelta(1)} 18:00",F)
            if x>n: return x.strftime(F)

@task("ranges",
"Write to_ranges(nums). Turn a list of whole numbers into text like '1-3,5'. Ignore repeated numbers and sort them. Only if 3 or more numbers follow each other, write them with a dash; two neighbours are written with a comma, like '7,8'. Put every negative number in parentheses, like '(-3)-1'. If the list is empty, return 'none'.",
"تابع to_ranges(nums) رو بنویس. یه لیست عدد صحیح رو به متنی مثل '1-3,5' تبدیل کن. عددهای تکراری رو نادیده بگیر و مرتبشون کن. فقط اگه ۳ تا عدد یا بیشتر پشت سر هم بودن با خط تیره بنویس؛ دو تا عدد کنار هم با ویرگول نوشته میشن، مثل '7,8'. هر عدد منفی رو تو پرانتز بذار، مثل '(-3)-1'. اگه لیست خالی بود، 'none' برگردون.",
"tabe to_ranges(nums) o bnvis. ye list adad sahih o b matni mesle '1-3,5' tabdil kn. adad haye tekrari o nadide begir o moratabeshon kn. faqat age 3 ta adad ya bishtar posht sar ham bodan ba dash bnvis, 2 ta adad kenar ham ba comma neveshte mishan, mesle '7,8'. har adad manfi o to parantez bezar, mesle '(-3)-1'. age list khali bod, 'none' bargardon",
[([1,2,3,5],),([3,1,2,2],),([7,8],),([],),([-3,-2,-1,0,1],),([-3,-2],),([1,2,4,5,6,9],),([-5],)])
def r(a):
    a=sorted(set(a)); f=lambda x:f"({x})" if x<0 else str(x); g=[]
    for x in a:
        if g and g[-1][-1]==x-1: g[-1].append(x)
        else: g.append([x])
    return ",".join(f"{f(s[0])}-{f(s[-1])}" if len(s)>2 else ",".join(map(f,s)) for s in g) or "none"

@task("stock",
"Write stock(events, start). start is the stock at the beginning. events is a list like ('in', 5), ('out', 3), ('back', 2), ('count', 7). 'in' adds, 'out' takes away. If there is not enough for an 'out', do none of it and remember the whole amount as waiting. After every 'in' or 'back', first serve the waiting ones, oldest first, but stop at the first one that does not fit. Only half of 'back' returns to the stock, rounded down. 'count' sets the stock to that number and clears the waiting ones. If something is already waiting, a new 'out' that fits is still done at once. Return (stock, list of the waiting amounts), like (4, [9, 3]).",
"تابع stock(events, start) رو بنویس. start موجودی اوله. events یه لیسته مثل ('in', 5)، ('out', 3)، ('back', 2)، ('count', 7). 'in' اضافه میکنه، 'out' کم میکنه. اگه برای یه 'out' موجودی کافی نبود، هیچیش رو انجام نده و کل مقدار رو به عنوان منتظر نگه دار. بعد از هر 'in' یا 'back'، اول منتظرها رو بده، قدیمی‌ترین اول، ولی روی اولین موردی که جا نمیشه وایسا. فقط نصف 'back' به موجودی برمیگرده، گرد به پایین. 'count' موجودی رو همون عدد میذاره و منتظرها رو پاک میکنه. اگه از قبل چیزی منتظر بود، 'out' جدیدی که موجودیش هست باز هم همون موقع انجام میشه. (موجودی، لیست مقدارهای منتظر) رو برگردون، مثل (4, [9, 3]).",
"tabe stock(events, start) o bnvis. start mojodi avale. events ye liste mesle ('in', 5), ('out', 3), ('back', 2), ('count', 7). 'in' ezafe mikne, 'out' kam mikne. age vase ye 'out' mojodi kafi nabod, hichish o anjam nade o kole meqdar o b onvan montazer negah dar. bad az har 'in' ya 'back', aval montazer ha ro bede, qadimi tarin aval, vali roye avalin moredi k ja nmishe vaysa. faqat nesf 'back' b mojodi barmigarde, gerd b paein. 'count' mojodi o hamon adad mizare o montazer ha ro pak mikne. age az qabl chizi montazer bod, 'out' jadidi k mojodish hast baz ham hamon moqe anjam mishe. (mojodi, list meqdar haye montazer) o bargardon, mesle (4, [9, 3])",
[([("in",5),("out",3)],0),([("out",3)],2),([("out",3),("in",1)],2),([("out",9),("out",3),("in",2)],2),([("out",3),("out",4),("in",6)],0),([("back",5)],1),([("out",4),("back",3)],3),([("out",9),("count",20)],1),([("out",9),("out",1)],3),([],4)])
def r(ev,s):
    w=[]
    for k,n in ev:
        if k=="out":
            if n<=s: s-=n
            else: w.append(n)
        elif k=="count": s=n;w=[]
        else:
            s+=n if k=="in" else n//2
            while w and w[0]<=s: s-=w.pop(0)
    return (s,w)
