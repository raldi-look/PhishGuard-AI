"""Offline lexical URL triage."""
import argparse, ipaddress, json, re
from pathlib import Path
from urllib.parse import urlsplit
from sklearn.linear_model import LogisticRegression

FEATURES=["long_url","ip_host","many_subdomains","userinfo","suspicious_words","non_https","many_hyphens"]
def features(url):
    p=urlsplit(url)
    if p.scheme not in ("http","https") or not p.hostname:
        raise ValueError("Provide an absolute HTTP or HTTPS URL")
    hostname=p.hostname
    try: ipaddress.ip_address(hostname); is_ip=1
    except ValueError: is_ip=0
    return [int(len(url)>100),is_ip,int(hostname.count(".")>=3),int(p.username is not None),
            int(bool(re.search(r"(?:verify|password|wallet|urgent|login-update|account-reset)",url.lower()))),
            int(p.scheme!="https"),int(hostname.count("-")>=3)]

def train():
    # Synthetic feature vectors, intended only to demonstrate model mechanics.
    negatives=[[0,0,0,0,0,0,0],[0,0,1,0,0,0,0],[1,0,0,0,0,0,0],[0,0,0,0,0,1,0],[0,0,0,0,1,0,0]]
    positives=[[1,0,1,0,1,0,1],[0,1,0,0,1,1,0],[1,0,0,1,1,0,0],[0,0,1,1,1,1,0],[0,0,1,0,1,0,1]]
    return LogisticRegression(random_state=7).fit(negatives+positives,[0]*len(negatives)+[1]*len(positives))
def inspect(url, model=None):
    f=features(url); model=model if model is not None else train()
    score=float(model.predict_proba([f])[0][1])
    return {"url":url,"demo_score":round(score,3),"indicators":[k for k,v in zip(FEATURES,f) if v],"triage":"review" if score>=.5 else "lower priority"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("url",nargs="?");p.add_argument("--batch",type=Path)
    a=p.parse_args()
    if bool(a.url)==bool(a.batch): p.error("provide a URL or --batch")
    urls=[a.url] if a.url else a.batch.read_text().splitlines()
    model=train(); out=[]
    for url in urls:
        if not url.strip(): continue
        try: out.append(inspect(url.strip(),model))
        except ValueError as ex: out.append({"url":url,"error":str(ex)})
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
