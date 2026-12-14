#!/usr/bin/env python3
"""thread_dump.py - save this week's "Research log" thread from #marketing-cmo to a text file (read-only).

  thread_dump.py --out FILE [--week-of YYYY-MM-DD] [--channel C0CJRL8KDRS]

Same text layout as the Slack read tools ("=== Message from NAME (UID) at DATE TIME TZ ===", "Message TS: ..."), so the Health and
Marketing Ops scripts parse it the same way. Reads only the Research log thread the bot itself started, through the bot token
(the network proxy adds it). Writes {"ok": true, "replies": N} on success. If the log post or its replies cannot be read it
writes an empty file, prints {"ok": false, ...} and exits 0: callers treat that as "no thread to compare with" and say so.
"""
import sys, json, argparse, datetime as dt
from zoneinfo import ZoneInfo
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import slack_post as sp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--week-of")
    ap.add_argument("--channel", default=sp.CH_DEFAULT)
    a = ap.parse_args()
    open(a.out, "w").close()
    try:
        mon = sp.week_monday(a.week_of)
        ts = sp.find_log(a.channel, mon)
        if not ts:
            print(json.dumps({"ok": True, "replies": 0, "note": "no Research log post yet this week"})); return 0
        msgs, cursor = [], None
        while True:
            form = {"channel": a.channel, "ts": ts, "limit": "200"}
            if cursor: form["cursor"] = cursor
            r = sp.api("conversations.replies", form=form)
            if not r.get("ok"): raise RuntimeError(r.get("error", "unknown"))
            msgs += r.get("messages", [])
            cursor = (r.get("response_metadata") or {}).get("next_cursor")
            if not cursor: break
    except Exception as e:
        print(json.dumps({"ok": False, "error": f"{type(e).__name__}: {e}"})); return 0
    out = []
    for m in msgs:
        when = dt.datetime.fromtimestamp(float(m["ts"]), sp.TZ)
        out.append(f"=== Message from {m.get('username') or m.get('user')} ({m.get('user') or 'U0'}) at "
                   f"{when:%Y-%m-%d %H:%M:%S} {when.tzname()} ===\nMessage TS: {m['ts']}\n{m.get('text', '')}\n")
    open(a.out, "w", encoding="utf-8").write("\n".join(out))
    print(json.dumps({"ok": True, "replies": max(len(msgs) - 1, 0)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
