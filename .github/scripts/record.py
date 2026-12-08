import json, os, re, datetime
author = os.environ["AUTHOR"]; title = os.environ["TITLE"].strip()
allowed = [a.strip().lower() for a in os.environ["ALLOWED"].split(",") if a.strip()]
def reject(msg):
    open(".reject", "w").write(msg); raise SystemExit(0)
if author.lower() not in allowed:
    reject(f"{author} is not on the confirmer list.")
m = re.fullmatch(r"(confirm|unconfirm) t(\d+) b(\d+)(?: (\d{6,12}))?", title)
if not m:
    reject("title format not recognized.")
kind, t, b, lid = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
if kind == "confirm" and not lid:
    reject("missing location ID.")
path = "az/confirm.json"
data = json.load(open(path)) if os.path.exists(path) else []
data = [c for c in data if not (c["t"] == t and c["b"] == b)]
if kind == "confirm":
    data.append({"t": t, "b": b, "id": lid, "by": author, "at": datetime.date.today().isoformat()})
json.dump(data, open(path, "w"), indent=0)
open(".result", "w").write(f"{kind} t{t} b{b} {lid or ''} by {author}".strip())
