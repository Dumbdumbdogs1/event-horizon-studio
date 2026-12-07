"""Apply a "Studio save" issue to data/studio.json (run by .github/workflows/save.yml).

Prints one of: applied / not-a-save / needs-approval / invalid:<reason>
"""
import json, os, re, sys

COLLECTIONS = {"notes", "journal", "diary", "tree", "skills", "materials", "upgrades", "lore", "ideas", "levels",   # Studio
               "rooms", "tuning", "story",                                                             # Room Lab
               "cards", "custom"}                                                                      # Bestiary
ID_RE = re.compile(r"^[A-Za-z0-9_.\-]{1,120}$")
TRUSTED = {"OWNER", "MEMBER", "COLLABORATOR"}
DATA = "data/studio.json"


def main():
    ev = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
    issue = ev["issue"]
    if "comment" in ev:                      # a save posted to the save-log issue
        c = ev["comment"]
        body, author, assoc, labels = c.get("body") or "", c["user"]["login"], c.get("author_association"), set()
        if "studio-save" not in body:
            return print("not-a-save")
    else:                                    # a one-off save issue
        body, author, assoc = issue.get("body") or "", issue["user"]["login"], issue.get("author_association")
        labels = {l["name"] for l in issue.get("labels", [])}
        if "studio-save" not in body and not issue.get("title", "").startswith("Studio save"):
            return print("not-a-save")
    if assoc not in TRUSTED and "approved" not in labels:
        return print("needs-approval")
    m = re.search(r"```json\s*(\{.*\})\s*```", body, re.S) or re.search(r"(\{.*\})", body, re.S)
    if not m:
        return print("invalid:no JSON found")
    try:
        p = json.loads(m.group(1))
    except Exception as e:
        return print(f"invalid:bad JSON ({e})")
    data = json.load(open(DATA, encoding="utf-8"))
    n = 0
    for c in p.get("changes", [])[:500]:
        col, did, doc = c.get("collection"), str(c.get("id", "")), c.get("doc")
        if col not in COLLECTIONS or not ID_RE.match(did):
            continue
        bucket = data.setdefault(col, {})
        if doc is None:
            bucket.pop(did, None)
        elif isinstance(doc, dict) and len(json.dumps(doc)) < 256_000:
            old = bucket.get(did)
            if old and str(old.get("updated", "")) > str(doc.get("updated", "")):
                continue   # never overwrite a newer save with an older one
            doc["id"] = did
            bucket[did] = doc
        else:
            continue
        n += 1
    ob = data.setdefault("outbox", [])
    for o in p.get("outbox", [])[:50]:
        if isinstance(o, dict) and o.get("text"):
            ob.append({"key": str(o.get("key", ""))[:40], "at": str(o.get("at", ""))[:40], "by": str(o.get("by", ""))[:80],
                       "text": str(o["text"])[:4000], "issue": issue["number"], "user": author})
            n += 1
    if not n:
        return print("invalid:nothing to apply")
    with open(DATA, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
    print("applied")


if __name__ == "__main__":
    main()
