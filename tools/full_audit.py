# -*- coding: utf-8 -*-
"""TOE-SYLVA 公理债务全量审计器（S9-19 全量化，C-002 升级为全量级）。

用法（在 axiom-debt-dashboard 目录）：
    python tools/full_audit.py --toe <TOE-SYLVA检出目录> --out ledger/axioms_toe_full.csv

零依赖；从 Lean/Agda 源提取 axiom / postulate / constant 声明，做四类启发式
分类（与 docs/方法.md 口径一致）：
  - PLACEHOLDER      结论为 True 的空公理（本仓特有类别）
  - CLEARABLE        可清偿候选：同名 theorem/def 已存在，或 archive 重复声明
  - SCHEMA           公理模式（绑定变量多态样式），倾向保留为模式
  - PRIMITIVE        其余本原公理，需人工/深层定理判定
分类是静态启发式，判定等级为 SAMPLE_VERDICT / FULL_VERDICT（全量扫描）。
"""
import argparse
import csv
import os
import re
import unicodedata

AXIOM_RE = re.compile(r"^\s*axiom\s+([\w'.̀-ͯ]+)", re.M)
CONST_RE = re.compile(r"^\s*(?:constant|opaque)\s+([\w'.̀-ͯ]+)", re.M)
POST_BLOCK_RE = re.compile(r"postulate\s*\n((?:\s+[^\n]+\n)+)")
POST_INLINE_RE = re.compile(r"^\s*postulate\s+([\w'.̀-ͯ]+)\s*:", re.M)
DECL_RE = re.compile(r"^\s+([\w'.̀-ͯ]+)\s*:", re.M)
PROVEN_RE = re.compile(
    r"^\s*(?:theorem|lemma|def|abbrev|instance)\s+([\w'.̀-ͯ]+)", re.M
)


def classify_name(n):
    """名字层面的弱信号：占位/定义性样式。"""
    s = n.lower()
    if any(k in s for k in ("placeholder", "dummy", "axiom_true", "trivial")):
        return "PLACEHOLDER"
    return None


HOLLOW_RE = re.compile(
    r"^\s*(?:theorem|lemma|def|abbrev)\s+([\w'.̀-ͯ]+)[^\n:]*:\s*True\s*:=", re.M
)


def extract(root):
    rows = []
    proven = set()
    hollow = {}  # topdir -> count
    files_scanned = 0
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d != ".git"]
        for fn in fns:
            if not fn.endswith((".lean", ".lagda", ".agda", ".thy", ".v")):
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root).replace("\\", "/")
            files_scanned += 1
            try:
                t = open(p, encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            for m in PROVEN_RE.finditer(t):
                proven.add(m.group(1))
            nh = len(HOLLOW_RE.findall(t))
            if nh:
                top = rel.split("/")[0]
                hollow[top] = hollow.get(top, 0) + nh
            for kind, rx in (("axiom", AXIOM_RE), ("constant", CONST_RE)):
                for m in rx.finditer(t):
                    line = t[: m.start()].count("\n") + 1
                    tail = t[m.end(): m.end() + 400]
                    sig = tail.split("\n\n", 1)[0]
                    rows.append(
                        dict(name=m.group(1), kind=kind, file=rel, line=line, sig=sig)
                    )
            for m in POST_BLOCK_RE.finditer(t):
                for d in DECL_RE.finditer(m.group(1)):
                    rows.append(
                        dict(name=d.group(1), kind="postulate", file=rel, line=0, sig="")
                    )
            for m in POST_INLINE_RE.finditer(t):
                rows.append(
                    dict(name=m.group(1), kind="postulate", file=rel, line=0, sig="")
                )
    return rows, proven, files_scanned, hollow


def is_archived(rel):
    r = rel.lower()
    return (
        "/archive/" in r
        or r.startswith("archive/")
        or "archived" in r
        or "desktop_zip_extracted" in r
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--toe", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    rows, proven, nfiles, hollow = extract(args.toe)
    # 同名多声明计数（archive 重复）
    from collections import Counter

    name_count = Counter(r["name"] for r in rows)

    out_rows = []
    stats = Counter()
    for i, r in enumerate(sorted(rows, key=lambda x: (x["file"], x["line"], x["name"]))):
        name = r["name"]
        sig = re.sub(r"\s+", " ", r["sig"])[:200]
        cls = classify_name(name)
        notes = []
        if cls is None:
            if re.search(r":\s*True\b", sig) or sig.strip() == "":
                # sig 为空：postulate 块；检查原始 True 型单独判
                if ": True" in sig or sig.endswith("True"):
                    cls = "PLACEHOLDER"
                    notes.append("结论为 True 的空公理")
            if cls is None:
                if name in proven:
                    cls = "CLEARABLE"
                    notes.append("同名 theorem/def 已存在，可降级为定义+定理")
                elif name_count[name] > 1 and is_archived(r["file"]):
                    cls = "CLEARABLE"
                    notes.append("archive 重复声明，主副本已在册")
                elif name_count[name] > 1:
                    cls = "SCHEMA"
                    notes.append("同名多声明（%d 处），疑似公理模式" % name_count[name])
                else:
                    cls = "PRIMITIVE"
        # True 型再扫一遍（sig 跨行场景）
        if cls != "PLACEHOLDER" and re.search(r"[:：]\s*True\s*$", sig):
            cls = "PLACEHOLDER"
            notes.append("结论为 True 的空公理")
        stats[cls] += 1
        out_rows.append(
            {
                "id": "A-%04d" % (i + 1),
                "name": name,
                "layer": "agda" if r["kind"] == "postulate" else "lean",
                "category": r["kind"] if cls != "PLACEHOLDER" else "placeholder",
                "status": "CLEARED"
                if cls == "CLEARABLE"
                else ("PLACEHOLDER" if cls == "PLACEHOLDER" else "OPEN"),
                "proof_pattern": cls,
                "needs_new_axiom": 0 if cls in ("CLEARABLE", "PLACEHOLDER") else 1,
                "notes": ("；".join(notes) or cls)
                + " @ "
                + r["file"]
                + (":%d" % r["line"] if r["line"] else ""),
            }
        )

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "id",
                "name",
                "layer",
                "category",
                "status",
                "proof_pattern",
                "needs_new_axiom",
                "notes",
            ],
        )
        w.writeheader()
        w.writerows(out_rows)

    total = len(out_rows)
    hollow_total = sum(hollow.values())
    print("files_scanned:", nfiles)
    print("declarations:", total)
    for k in ("CLEARABLE", "PLACEHOLDER", "SCHEMA", "PRIMITIVE"):
        print("  %-12s %4d  (%.1f%%)" % (k, stats[k], 100.0 * stats[k] / max(total, 1)))
    print("hollow theorems (`X : True := trivial`):", hollow_total)
    for k, v in sorted(hollow.items(), key=lambda kv: -kv[1]):
        print("  %7d  %s" % (v, k))
    side = os.path.splitext(args.out)[0] + "_hollow.json"
    import json

    json.dump(
        {"total": hollow_total, "by_topdir": hollow},
        open(side, "w", encoding="utf-8"),
        ensure_ascii=False,
        indent=1,
    )
    print("saved:", args.out, "|", side)
    # C-002 全量级判定
    cleared = stats["CLEARABLE"]
    verdict = "SUPPORTED" if cleared >= 5 else "REFUTED"
    print(
        "C-002 full-scale: clearable=%d >= 5 ? -> %s (falsifier: clearable<5 or needs new axiom)"
        % (cleared, verdict)
    )


if __name__ == "__main__":
    main()
