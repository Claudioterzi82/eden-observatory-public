"""EDEN public audit — no LLM/API keys, no automatic scientific verdict."""
import datetime as dt
import hashlib
import json
import pathlib
import urllib.parse
import urllib.request
import sys

ROOT=pathlib.Path(__file__).resolve().parents[1]
HOSTS={"www.ilo.org","ilo.org","www.oecd.org","oecd.org","ec.europa.eu",
       "internationalaisafetyreport.org","www.internationalaisafetyreport.org"}
CAP=1024*1024

def digest(b):
    return hashlib.sha256(b).hexdigest()

def canonical(d):
    return json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode("utf-8")

def allowed(u):
    try:
        p=urllib.parse.urlsplit(u)
        return p.scheme=="https" and p.hostname in HOSTS and p.username is None and p.password is None and p.port in (443,None)
    except ValueError:
        return False

class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        if not allowed(newurl):
            raise ValueError("Redirect outside allowlist")
        return super().redirect_request(req,fp,code,msg,headers,newurl)

def verify(root=ROOT):
    manifest=json.loads((root/"MANIFEST.json").read_text(encoding="utf-8"))
    for name,hash_ in manifest.items():
        rel=pathlib.PurePosixPath(name)
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError("Unsafe manifest path")
        p=root/name
        if p.is_symlink() or not p.is_file() or digest(p.read_bytes())!=hash_:
            raise ValueError("Changed release file: "+name)
    return len(manifest)

def source(u):
    if not allowed(u):
        return {"url":u,"status":"BLOCKED"}
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"EDEN-Observatory/0.5"})
        with urllib.request.build_opener(Redirect()).open(req,timeout=8) as r:
            if not allowed(r.geturl()):
                raise ValueError("Unexpected destination")
            b=r.read(CAP+1)
            return {"url":u,"status":"FETCHED","http_status":r.status,
                    "complete":len(b)<=CAP,"bytes_hashed":min(CAP,len(b)),
                    "content_sha256":digest(b[:CAP])}
    except (ValueError,OSError):
        return {"url":u,"status":"UNVERIFIED"}

def audit(online=False):
    n=verify()
    reg=json.loads((ROOT/"docs/original/registro_fonti.json").read_text(encoding="utf-8"))
    urls=sorted({r["url"] for r in reg["records"]})
    report={"schema":"eden-public-audit/0.5","utc":dt.datetime.now(dt.timezone.utc).isoformat(),
            "files_verified":n,"scientific_status":"NO_AUTOMATIC_VERDICT",
            "sources":[source(u) if online else {"url":u,"status":"NOT_CHECKED_OFFLINE"} for u in urls],
            "limitations":"Availability and hashes do not establish truth. No forecast or score changed."}
    report["sha256"]=digest(canonical(report))
    return report

if __name__=="__main__":
    report=audit("--online" in sys.argv)
    output=ROOT/"docs/audit/latest.json"
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(report,ensure_ascii=True))
