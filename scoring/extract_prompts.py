#!/usr/bin/env python3
"""Pull the user's own prompts out of saved conversations.

Usage:
    python3 -I scoring/extract_prompts.py SOURCE [SOURCE ...] > prompts.jsonl

SOURCE can be:
  - a Claude Code transcript (*.jsonl, usually under ~/.claude/projects/,
    or %USERPROFILE%/.claude/projects on Windows)
  - a folder, searched for *.jsonl transcripts
  - a prompts file made by this script, or by hand from a chat timeline,
    session list or API log: one JSON object per line with at least "text"
    (and ideally "source" and "time"). Use this to merge prompts collected
    on several machines or from several apps.
  - conversations.json from a claude.ai data export
  - a plain .txt or .md file, one prompt per paragraph (blank-line separated;
    lines of ---, # headings and > notes are skipped)

Writes one JSON object per prompt: {"source", "time", "text", "words"},
sorted by time, with exact duplicates (same text, same time) dropped, so a
prompt collected from two places counts once. A per-source count goes to
stderr. Tool results, system notes and the assistant's own turns are skipped.
Nothing is sent anywhere; this only reads local files.
"""
import json
import sys
from pathlib import Path


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts)
    return ""


def from_claude_code(path):
    for line in path.open(encoding="utf-8", errors="replace"):
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(row, dict):
            continue
        # A prompts file (this script's own output, or one built by hand).
        if "text" in row and "type" not in row and "message" not in row:
            text = str(row.get("text") or "").strip()
            if text:
                yield {"source": row.get("source") or path.name, "time": row.get("time"), "text": text}
            continue
        if row.get("type") != "user" or row.get("isMeta"):
            continue
        msg = row.get("message") or {}
        content = msg.get("content")
        # Tool results arrive as user turns made only of tool_result blocks.
        if isinstance(content, list) and content and all(
            isinstance(b, dict) and b.get("type") == "tool_result" for b in content
        ):
            continue
        text = text_of(content).strip()
        if not text or text.startswith("<command-") or text.startswith("<local-command"):
            continue
        yield {"source": path.name, "time": row.get("timestamp"), "text": text}


def from_claude_export(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    for conv in data:
        for m in conv.get("chat_messages", []):
            if m.get("sender") != "human":
                continue
            text = (m.get("text") or text_of(m.get("content"))).strip()
            if text:
                yield {"source": conv.get("name") or "chat", "time": m.get("created_at"), "text": text}


def from_text(path):
    for para in path.read_text(encoding="utf-8").split("\n\n"):
        para = para.strip()
        # Skip separators and markdown headings; keep everything else.
        if para and para.strip("-*_ ") and not para.startswith(("#", ">")):
            yield {"source": path.name, "time": None, "text": para}


def sources(arg):
    p = Path(arg).expanduser()
    if p.is_dir():
        for f in sorted(p.rglob("*.jsonl")):
            yield from from_claude_code(f)
    elif p.suffix == ".jsonl":
        yield from from_claude_code(p)
    elif p.suffix == ".json":
        yield from from_claude_export(p)
    else:
        yield from from_text(p)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    seen, items, per_source = set(), [], {}
    for arg in argv[1:]:
        for item in sources(arg):
            key = (item["text"], item.get("time"))
            if key in seen:
                continue
            seen.add(key)
            item["words"] = len(item["text"].split())
            items.append(item)
            per_source[item["source"]] = per_source.get(item["source"], 0) + 1
    items.sort(key=lambda i: (i.get("time") is None, str(i.get("time") or "")))
    for item in items:
        print(json.dumps(item, ensure_ascii=False))
    times = sorted(str(i["time"])[:10] for i in items if i.get("time"))
    span = ""
    if times:
        from datetime import date
        try:
            d0, d1 = date.fromisoformat(times[0]), date.fromisoformat(times[-1])
            span = f", {times[0]} to {times[-1]} ({(d1 - d0).days + 1} days)"
        except ValueError:
            pass
    words = sum(i["words"] for i in items)
    print(f"{len(items)} prompts, {words} words{span}", file=sys.stderr)
    for src, n in sorted(per_source.items(), key=lambda x: -x[1])[:20]:
        print(f"  {n:5d}  {src}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
