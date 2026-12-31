import csv, hashlib, io, json, random, re
PII=[(re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),"[EMAIL]"),
     (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),"[SSN]"),
     (re.compile(r"\b(?:\d[ -]?){13,16}\b"),"[CARD]"),
     (re.compile(r"\b(?:\+?\d{1,3}[ -]?)?(?:\(?\d{3}\)?[ -]?)\d{3}[ -]?\d{4}\b"),"[PHONE]"),
     (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),"[IP]")]
def redact(text):
    for pat,repl in PII: text=pat.sub(repl,str(text))
    return text
def load_rows(path):
    text=open(path).read()
    if path.endswith(".csv"): return list(csv.DictReader(io.StringIO(text))),"csv"
    return [json.loads(l) for l in text.splitlines() if l.strip()],"jsonl"
def dump_rows(rows,path,fmt):
    if fmt=="csv":
        fields=list(rows[0].keys()) if rows else []
        with open(path,"w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    else:
        with open(path,"w") as f:
            for r in rows: f.write(json.dumps(r,ensure_ascii=False)+"\n")
def clean(rows, dedupe_fields=None, redact_pii=False, min_length=0, max_length=None, text_field="text"):
    seen=set(); out=[]; stats={"input":len(rows),"duplicates":0,"filtered":0,"output":0}
    for row in rows:
        row=dict(row)
        if redact_pii:
            row={k:(redact(v) if isinstance(v,str) else v) for k,v in row.items()}
        text=str(row.get(text_field,"") or "")
        if min_length and len(text)<min_length: stats["filtered"]+=1; continue
        if max_length and len(text)>max_length: stats["filtered"]+=1; continue
        key_src={k:row.get(k) for k in dedupe_fields} if dedupe_fields else row
        key=hashlib.sha256(json.dumps(key_src,sort_keys=True,default=str).encode()).hexdigest()
        if key in seen: stats["duplicates"]+=1; continue
        seen.add(key); out.append(row)
    stats["output"]=len(out); return out,stats
def split(rows,test_ratio=0.2,seed=42):
    rows=list(rows); random.Random(seed).shuffle(rows)
    n=int(round(len(rows)*test_ratio)); return rows[n:],rows[:n]
