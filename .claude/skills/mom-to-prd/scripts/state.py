#!/usr/bin/env python3
"""State file helper for the mom-to-prd skill.

State lives in ../state.json: {"version":1,"last_run":<ISO|null>,"processed":{<mom_id>:{...}}}
A MoM id is stable per source, e.g. slack:C0CNLKCQH6X:1797237857.889089,
gdoc:<fileId>, claudedoc:<id>, confluence:<pageId>:<commentId>, text:<sha1>.

Commands (all print JSON):
  show                         full state
  last-run                     last_run timestamp or null
  check ID [ID ...]            which ids are new / already processed
  mark ID [--title T] [--source S] [--applied N] [--skipped N]
                               record an id as processed (ONLY after the apply step)
  finish [--when ISO]          set last_run (default: now, UTC)
Dry runs must never call `mark` or `finish`.
Override the file with MOM_STATE=/path/to/state.json.
"""
import argparse, json, os, sys, tempfile
from datetime import datetime, timezone

DEFAULT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "state.json")
PATH = os.path.abspath(os.environ.get("MOM_STATE", DEFAULT))


def load():
    try:
        with open(PATH) as f:
            s = json.load(f)
    except FileNotFoundError:
        s = {}
    s.setdefault("version", 1)
    s.setdefault("last_run", None)
    s.setdefault("processed", {})
    return s


def save(s):
    d = os.path.dirname(PATH)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(s, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, PATH)  # atomic


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show")
    sub.add_parser("last-run")
    c = sub.add_parser("check"); c.add_argument("ids", nargs="+")
    m = sub.add_parser("mark"); m.add_argument("id")
    m.add_argument("--title", default=""); m.add_argument("--source", default="")
    m.add_argument("--applied", type=int, default=0); m.add_argument("--skipped", type=int, default=0)
    f = sub.add_parser("finish"); f.add_argument("--when")
    a = p.parse_args()
    s = load()
    if a.cmd == "show":
        out = s
    elif a.cmd == "last-run":
        out = {"last_run": s["last_run"]}
    elif a.cmd == "check":
        out = {"new": [i for i in a.ids if i not in s["processed"]],
               "already_processed": [i for i in a.ids if i in s["processed"]]}
    elif a.cmd == "mark":
        s["processed"][a.id] = {"title": a.title, "source": a.source, "processed_at": now(),
                                "applied": a.applied, "skipped": a.skipped}
        save(s); out = {"marked": a.id}
    else:
        s["last_run"] = a.when or now()
        save(s); out = {"last_run": s["last_run"]}
    json.dump(out, sys.stdout, indent=2, ensure_ascii=False); print()


if __name__ == "__main__":
    main()
