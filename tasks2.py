"""Second batch of ten tasks. All texts were written before any run of this batch."""
T={}
def task(name,en,fa,fi,inputs):
    def d(f): T[name]=dict(en=en,fa=fa,fi=fi,inputs=inputs,ref=f); return f
    return d

@task("parking",
"Write parking(minutes, day). The first 30 minutes are free. After that, every hour that has started costs 2. It costs at most 12. If day is 'sun', the price is half. If it is more than 24 hours (1440 minutes), add 5 at the end, and this 5 is not halved.",
"تابع parking(minutes, day) رو بنویس. ۳۰ دقیقه اول مجانیه. بعد از اون، هر ساعتی که شروع بشه ۲ میشه. حداکثر ۱۲ میشه. اگه day برابر 'sun' بود، قیمت نصف میشه. اگه بیشتر از ۲۴ ساعت (1440 دقیقه) بود، آخرش ۵ تا اضافه کن، و این ۵ تا نصف نمیشه.",
"tabe parking(minutes, day) o bnvis. 30 daqiqe aval majanie. bad az on, har saati k shoro beshe 2 mishe. hadeaksar 12 mishe. age day 'sun' bod, qeymat nesf mishe. age bishtar az 24 saat (1440 daqiqe) bod, akharesh 5 ta ezafe kn, o in 5 ta nesf nmishe",
[(30,"mon"),(31,"mon"),(90,"mon"),(91,"mon"),(600,"mon"),(91,"sun"),(1441,"sun"),(1440,"mon"),(0,"sun")])
def r(m,d):
    p=0 if m<=30 else min(12,2*(-(-(m-30)//60)))
    if d=="sun": p=p/2
    return p+(5 if m>1440 else 0)

@task("dedupe",
"Write dedupe(emails). Upper and lower case are the same. Whatever comes after + and before @ does not count. From repeated ones keep only the last one, exactly as it was written. The order is the order of the ones that were kept.",
"تابع dedupe(emails) رو بنویس. حروف بزرگ و کوچیک یکی هستن. هر چی بعد از + و قبل از @ هست حساب نیست. از تکراری‌ها فقط آخری رو نگه دار، دقیقا همونجوری که نوشته شده بود. ترتیب هم ترتیب همونایی باشه که نگه داشته شدن.",
"tabe dedupe(emails) o bnvis. horof bozorg o kochik yki hastan. har chi bad az + o qabl az @ hast hesab nist. az tekrari ha faqat akhari o negah dar, daqiqan hamonjori k neveshte shode bod. tartib ham tartib hamonaE bashe k negah dashte shodan",
[(["a@x","b@x","A@x"],),(["a+1@x","a@x"],),(["a@x","a+z@x","b@x"],),([],),(["C@x","b@x","c+q@X","B@x"],),(["a@x","a@y"],)])
def r(e):
    def k(s): u,d=s.lower().split("@"); return u.split("+")[0]+"@"+d
    l={k(s):i for i,s in enumerate(e)}; return [s for i,s in enumerate(e) if l[k(s)]==i]

@task("ranking",
"Write ranking(scores). scores is a dict of name to score. Return a list of (rank, name), highest score first. Equal scores get the same rank, and the next rank is skipped, like 1, 1, 3. Among names with equal scores, the longer name comes first; if the length is equal too, alphabetical order. Do not include anyone with a score below zero.",
"تابع ranking(scores) رو بنویس. scores یه dict از اسم به امتیاز هست. یه لیست از (rank, name) برگردون، بیشترین امتیاز اول. امتیازهای مساوی رتبه یکسان میگیرن و رتبه بعدی رد میشه، مثل 1, 1, 3. بین اسم‌هایی که امتیاز مساوی دارن، اسم بلندتر اول میاد؛ اگه طول هم مساوی بود، به ترتیب الفبا. کسی که امتیازش زیر صفره رو نیار.",
"tabe ranking(scores) o bnvis. scores ye dict az esm b emtiaz hast. ye list az (rank, name) bargardon, bishtarin emtiaz aval. emtiaz haye mosavi rotbe yeksan migiran o rotbe badi rad mishe, mesle 1, 1, 3. beyn esm haE k emtiaz mosavi daran, esm bolandtar aval miad, age tool ham mosavi bod, b tartib alefba. kasi k emtiazesh zir 0 hast o nayar",
[({"al":3,"bob":3,"cy":1},),({"bo":2,"al":2,"cyd":5},),({"a":-1,"b":0},),({"zed":4,"amy":4,"li":4,"q":1},),({},),({"a":1},)])
def r(s):
    l=sorted(((n,v) for n,v in s.items() if v>=0),key=lambda x:(-x[1],-len(x[0]),x[0]))
    return [(1+sum(v2>v for _,v2 in l),n) for n,v in l]

@task("password_ok",
"Write password_ok(p). It must have at least 8 characters, at least one digit, and no space. The same character must not come 3 times in a row. If it is longer than 15 characters, a digit is not needed any more, but the other rules stay. If it starts with a digit, there must be another digit somewhere else too. Return True or False.",
"تابع password_ok(p) رو بنویس. باید حداقل ۸ کاراکتر داشته باشه، حداقل یه عدد، و فاصله نداشته باشه. یه کاراکتر نباید ۳ بار پشت سر هم بیاد. اگه از ۱۵ کاراکتر بلندتر بود، دیگه عدد لازم نیست، ولی بقیه قانون‌ها سر جاشون هستن. اگه با عدد شروع شد، باید یه جای دیگه هم عدد داشته باشه. True یا False برگردون.",
"tabe password_ok(p) o bnvis. bayad hadeaqal 8 character dashte bashe, hadeaqal ye adad, o space nadashte bashe. ye character nabayad 3 bar posht sar ham biad. age az 15 character bolandtar bod, dg adad lazem nist, vali baqie qanon ha sar jashon hastan. age ba adad shoro shod, bayad ye jaye dg ham adad dashte bashe. True ya False bargardon",
[("abcdefg1",),("abcdefgh",),("abc defg1",),("aaabcde1",),("abcdefghijklmnop",),("abcdefghijklmno",),("1abcdefgh",),("1abcdefg2",),("abcdefghijklmnooop",),("abc12",),("1bcdefghijklmnopq",)])
def r(p):
    d=sum(c.isdigit() for c in p)
    if len(p)<8 or " " in p or any(p[i]==p[i+1]==p[i+2] for i in range(len(p)-2)): return False
    if p[0].isdigit() and d<2: return False
    return len(p)>15 or d>0

@task("next_version",
"Write next_version(v, changes). v is like '1.4.2'. changes is a list of 'fix', 'feature' and 'break'. Only the biggest change counts: break is bigger than feature and feature is bigger than fix. break raises the first number, feature the second and fix the third, and the numbers after it become zero. If the first number is 0, break raises the second number. If there are 3 or more fixes and nothing bigger, raise the second number. An empty list changes nothing.",
"تابع next_version(v, changes) رو بنویس. v مثل '1.4.2' هست. changes یه لیست از 'fix' و 'feature' و 'break' هست. فقط بزرگترین تغییر حساب میشه: break از feature بزرگتره و feature از fix. break عدد اول رو زیاد میکنه، feature دومی رو و fix سومی رو، و عددهای بعد از اون صفر میشن. اگه عدد اول 0 بود، break عدد دوم رو زیاد میکنه. اگه ۳ تا fix یا بیشتر بود و چیز بزرگتری نبود، عدد دوم رو زیاد کن. لیست خالی چیزی رو عوض نمیکنه.",
"tabe next_version(v, changes) o bnvis. v mesle '1.4.2' hast. changes ye list az 'fix' o 'feature' o 'break' hast. faqat bozorgtarin taqir hesab mishe: break az feature bozorgtare o feature az fix. break adad aval o ziad mikne, feature dovomi o o fix sevomi o, o adad haye bad az on 0 mishan. age adad aval 0 bod, break adad dovom o ziad mikne. age 3 ta fix ya bishtar bod o chize bozorgtari nabod, adad dovom o ziad kn. list khali chizi o avaz nmikne",
[("1.4.2",["fix"]),("1.4.2",["fix","feature"]),("1.4.2",["break","fix"]),("0.4.2",["break"]),("1.4.2",["fix"]*3),("1.4.2",["fix"]*3+["break"]),("1.4.2",[]),("0.9.9",["fix","fix"])])
def r(v,c):
    a,b,d=map(int,v.split("."))
    if "break" in c: a,b,d=(a+1,0,0) if a else (0,b+1,0)
    elif "feature" in c or c.count("fix")>=3: b,d=b+1,0
    elif c: d+=1
    return f"{a}.{b}.{d}"

@task("shifts",
"Write shifts(names, days, off). names is the queue. Every day the first person in the queue works and then goes to the end of the queue. off is a dict of name to a list of day numbers (days start from 1). If the first person is off that day, the next person who is not off works instead of them, but the one who was off stays at the front of the queue. If everybody is off, put None and the queue does not change. Return the list of the names, one for each day.",
"تابع shifts(names, days, off) رو بنویس. names صف هست. هر روز نفر اول صف کار میکنه و بعد میره ته صف. off یه dict از اسم به لیست شماره روزها هست (روزها از ۱ شروع میشن). اگه نفر اول اون روز off بود، نفر بعدی که off نیست به جاش کار میکنه، ولی اونی که off بود همون اول صف میمونه. اگه همه off بودن، None بذار و صف عوض نمیشه. لیست اسم‌ها رو برگردون، یکی برای هر روز.",
"tabe shifts(names, days, off) o bnvis. names saf hast. har roz nafar aval saf kar mikne o bad mire tah saf. off ye dict az esm b list shomare roz ha hast (roz ha az 1 shoro mishan). age nafar aval on roz off bod, nafar badi k off nist b jash kar mikne, vali oni k off bod hamon aval saf mimone. age hame off bodan, None bezar o saf avaz nmishe. list esm ha ro bargardon, yki vase har roz",
[(["a","b","c"],4,{}),(["a","b","c"],4,{"a":[1]}),(["a","b"],3,{"a":[1,2]}),(["a","b"],3,{"a":[2],"b":[2]}),(["a","b","c"],5,{"b":[2,3]}),(["a"],2,{"a":[1]})])
def r(n,d,off):
    q=list(n);o=[]
    for i in range(1,d+1):
        p=next((x for x in q if i not in off.get(x,[])),None); o.append(p)
        if p is not None: q.remove(p);q.append(p)
    return o

@task("low_battery",
"Write low_battery(readings). readings is a list of battery percentages. Return the indexes (from zero) where we must warn. Warn when it goes below 20. After a warning, do not warn again until it has gone above 50 at least once and come below 20 again. There is one exception: when it goes below 5 for the first time in the whole list, always warn.",
"تابع low_battery(readings) رو بنویس. readings یه لیست درصد باتری هست. index هایی (از صفر) که باید هشدار بدیم رو برگردون. وقتی زیر ۲۰ رفت هشدار بده. بعد از یه هشدار، دیگه هشدار نده تا وقتی که حداقل یه بار بالای ۵۰ رفته باشه و دوباره زیر ۲۰ بیاد. یه استثنا هست: وقتی برای اولین بار تو کل لیست زیر ۵ رفت، همیشه هشدار بده.",
"tabe low_battery(readings) o bnvis. readings ye list darsad battery hast. index haE (az 0) k bayad hoshdar bdim o bargardon. vaqti zir 20 raft hoshdar bde. bad az ye hoshdar, dg hoshdar nade ta vaqti k hadeaqal ye bar balaye 50 rafte bashe o dobare zir 20 biad. ye estesna hast: vaqti vase avalin bar to kole list zir 5 raft, hamishe hoshdar bde",
[([30,19,18],),([19,40,19],),([19,51,19],),([19,50,19],),([19,4,3],),([4,3],),([20,5,60,4],),([19,4,60,3],),([],)])
def r(x):
    a=True;f=True;o=[]
    for i,v in enumerate(x):
        if v>50: a=True
        w=False
        if v<20 and a: w=True
        if v<5 and f: w=True;f=False
        if w: o.append(i);a=False
    return o

@task("refund",
"Write refund(days, price, opened, member). Up to and including day 14, all of the price goes back; from day 15 to 30, half; after that, nothing. For a member, both limits are 7 days later. If the package was opened, take 10 off the refund, but the refund never goes below zero. If the price is under 5, give nothing back, except to a member.",
"تابع refund(days, price, opened, member) رو بنویس. تا خود روز ۱۴ کل قیمت برمیگرده؛ از روز ۱۵ تا ۳۰ نصفش؛ بعد از اون هیچی. برای member هر دو تا مهلت ۷ روز دیرتره. اگه بسته باز شده بود، ۱۰ تا از پولی که برمیگرده کم کن، ولی هیچوقت زیر صفر نره. اگه قیمت زیر ۵ بود، هیچی برنگردون، مگر به member.",
"tabe refund(days, price, opened, member) o bnvis. ta khode roz 14 kole qeymat barmigarde, az roz 15 ta 30 nesfesh, bad az on hichi. vase member har 2 ta mohlat 7 roz dirtare. age baste baz shode bod, 10 ta az poli k barmigarde kam kn, vali hichvaqt zir 0 nare. age qeymat zir 5 bod, hichi barnagardon, magar b member",
[(14,100,False,False),(15,100,False,False),(31,100,False,False),(21,100,False,True),(37,100,False,True),(38,100,False,True),(1,8,True,False),(20,100,True,False),(1,4,False,False),(1,4,False,True),(30,50,True,False)])
def r(d,p,o,m):
    e=7 if m else 0
    if p<5 and not m: return 0
    x=p if d<=14+e else p/2 if d<=30+e else 0
    return max(0,x-10) if o else x

@task("elevator",
"Write elevator(start, calls, direction). It returns the order of the floors where the lift stops. If start itself is in calls, it comes first. Then the lift goes in the direction ('up' or 'down') and stops at the floors on the way, and after the last one it turns and serves the others. It stops at every floor only once. But floor 0 is always left to the very end, unless start is 0.",
"تابع elevator(start, calls, direction) رو بنویس. ترتیب طبقه‌هایی که آسانسور وایمیسته رو برمیگردونه. اگه خود start تو calls بود، اول از همه میاد. بعد آسانسور به سمت direction ('up' یا 'down') میره و تو طبقه‌های سر راه وایمیسته، و بعد از آخریش برمیگرده و بقیه رو میره. تو هر طبقه فقط یه بار وایمیسته. ولی طبقه 0 همیشه میمونه برای آخر آخر، مگر اینکه start برابر 0 باشه.",
"tabe elevator(start, calls, direction) o bnvis. tartib tabaqe haE k asansor vaymiste o barmigardone. age khode start to calls bod, aval az hame miad. bad asansor b samt direction ('up' ya 'down') mire o to tabaqe haye sar rah vaymiste, o bad az akharish barmigarde o baqie ro mire. to har tabaqe faqat ye bar vaymiste. vali tabaqe 0 hamishe mimone vase akhar akhar, magar ink start 0 bashe",
[(3,[5,1,4],"up"),(3,[5,1,4],"down"),(3,[3,6,6,2],"up"),(3,[0,5,1],"down"),(0,[2,0,-1],"up"),(2,[0,-1,4],"down"),(3,[],"up"),(5,[1,2],"up")])
def r(s,c,d):
    c=set(c);o=[s] if s in c else [];c-={s};z=0 in c;c-={0}
    u=sorted(x for x in c if x>s);w=sorted((x for x in c if x<s),reverse=True)
    return o+(u+w if d=="up" else w+u)+([0] if z else [])

@task("clean_tags",
"Write clean_tags(text). Tags are separated by a comma. Remove spaces from both ends and make them lower case. Ignore empty ones. If a tag is repeated, keep the first one. If a tag starts with '!', remove the same tag without '!' from the result, wherever it is, and do not show the '!' tag itself. At most 5 tags stay: if there are more, drop from the beginning, not from the end.",
"تابع clean_tags(text) رو بنویس. تگ‌ها با ویرگول انگلیسی (,) جدا شدن. فاصله‌های دو طرفشون رو حذف کن و با حروف کوچیک بنویس. خالی‌ها رو نادیده بگیر. اگه یه تگ تکراری بود، اولی رو نگه دار. اگه یه تگ با '!' شروع شد، همون تگ بدون '!' رو از نتیجه حذف کن، هر جا که هست، و خود تگ '!' رو هم نشون نده. حداکثر ۵ تا تگ میمونه: اگه بیشتر بود، از اول حذف کن نه از آخر.",
"tabe clean_tags(text) o bnvis. tag ha ba comma joda shodan. space haye 2 tarafeshon o hazf kn o ba horof kochik bnvis. khali ha ro nadide begir. age ye tag tekrari bod, avali o negah dar. age ye tag ba '!' shoro shod, hamon tag bedon '!' o az natije hazf kn, har ja k hast, o khode tag '!' o ham neshon nade. hadeaksar 5 ta tag mimone: age bishtar bod, az aval hazf kn na az akhar. ye list bargardon",
[(" A, b ,,a",),("a,b,!a",),("!a,b,a",),("a,b,c,d,e,f",),("a,b,c,d,e,f,!b",),("",),("a,b,a,c",)])
def r(t):
    l=[x.strip().lower() for x in t.split(",")];n={x[1:].strip() for x in l if x.startswith("!")}
    return list(dict.fromkeys(x for x in l if x and not x.startswith("!") and x not in n))[-5:]
T["clean_tags"]["en"]+=" Return a list."; T["clean_tags"]["fa"]+=" یه لیست برگردون."
