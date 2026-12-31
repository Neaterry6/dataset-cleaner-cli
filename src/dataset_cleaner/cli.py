import argparse, json, sys
from .core import load_rows, dump_rows, clean, split
def main(argv=None):
    ap=argparse.ArgumentParser(prog="dataset-cleaner"); sub=ap.add_subparsers(dest="cmd",required=True)
    c=sub.add_parser("clean"); c.add_argument("input"); c.add_argument("-o","--output",required=True)
    c.add_argument("--redact-pii",action="store_true"); c.add_argument("--min-length",type=int,default=0)
    c.add_argument("--max-length",type=int); c.add_argument("--text-field",default="text")
    c.add_argument("--dedupe-fields")
    s=sub.add_parser("split"); s.add_argument("input"); s.add_argument("--test-ratio",type=float,default=0.2)
    s.add_argument("--seed",type=int,default=42); s.add_argument("--train-out",default="train.jsonl")
    s.add_argument("--test-out",default="test.jsonl")
    a=ap.parse_args(argv); rows,fmt=load_rows(a.input)
    if a.cmd=="clean":
        fields=a.dedupe_fields.split(",") if a.dedupe_fields else None
        out,stats=clean(rows,fields,a.redact_pii,a.min_length,a.max_length,a.text_field)
        dump_rows(out,a.output,"csv" if a.output.endswith(".csv") else "jsonl")
        print(json.dumps(stats))
    else:
        train,test=split(rows,a.test_ratio,a.seed)
        dump_rows(train,a.train_out,fmt); dump_rows(test,a.test_out,fmt)
        print(json.dumps({"train":len(train),"test":len(test)}))
    return 0
if __name__=="__main__": sys.exit(main())
