import json, os, re, datetime
author = os.environ["AUTHOR"]
allowed = [a.strip().lower() for a in os.environ["ALLOWED"].split(",") if a.strip()]
def reject(msg):
    open(".reject", "w").write(msg); raise SystemExit(0)
if author.lower() not in allowed:
    reject(f"{author} is not on the confirmer list.")
text = os.environ.get("TITLE", "") + "\n" + (os.environ.get("BODY") or "")
ops = re.findall(r"^(confirm|unconfirm) t(\d+) b(\d+)(?: (\d{6,12}))?\s*$", text, re.M)
if not ops:
    reject("no confirmation lines found.")
path = "az/confirm.json"
data = json.load(open(path)) if os.path.exists(path) else []
today = datetime.date.today().isoformat()
done = []
for kind, t, b, lid in ops:
    t, b = int(t), int(b)
    if kind == "confirm" and not lid:
        continue
    data = [c for c in data if not (c["t"] == t and c["b"] == b)]
    if kind == "confirm":
        data.append({"t": t, "b": b, "id": lid, "by": author, "at": today})
    done.append(f"{kind} t{t} b{b} {lid}".strip())
json.dump(data, open(path, "w"), indent=0)
open(".result", "w").write(f"{len(done)} change(s) by {author}: " + "; ".join(done)[:900])
