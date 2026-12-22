#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""debt_dashboard.py — 公理债务台账 -> 仪表盘生成器（零第三方依赖）。

用法:
  python tools/debt_dashboard.py --ledger ledger/axioms_sample.csv --out docs/DASHBOARD.md

口径 (预注册, 不许事后挪):
  - 四分类: primitive / definitional / schema / placeholder
  - 清偿状态: CLEARED / CANDIDATE / OPEN / BLOCKED / REFUTED_AS_THEOREM
  - 真实证明率 = 独立推导数 / 声称定理总数 (上游 DEV_DIR §5 唯一口径;
    本工具接受 --proved 与 --claimed, 缺省输出 UNKNOWN 不编造)
  - C-002 样本级判定: CANDIDATE+CLEARED 中 needs_new_axiom==0 的条数 >= 5
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict

CATEGORIES = ("primitive", "definitional", "schema", "placeholder", "other")
STATUSES = ("CLEARED", "CANDIDATE", "OPEN", "BLOCKED", "REFUTED_AS_THEOREM")
CLEARABLE = ("CLEARED", "CANDIDATE")


def load_ledger(path: str) -> list[dict]:
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            r = {k.strip(): (v or "").strip() for k, v in r.items()}
            if not r.get("id"):
                continue
            rows.append(r)
    return rows


def summarize(rows: list[dict]) -> dict:
    total = len(rows)
    by_cat = Counter(r.get("category", "other") for r in rows)
    by_status = Counter(r.get("status", "OPEN") for r in rows)
    by_layer = Counter(r.get("layer", "?") for r in rows)
    clearable = [r for r in rows
                 if r.get("status") in CLEARABLE
                 and r.get("needs_new_axiom", "0") in ("0", "", "false", "False")]
    needs_new = [r for r in clearable if r.get("needs_new_axiom") in ("1", "true", "True")]
    clearable_ok = [r for r in clearable if r not in needs_new]
    placeholder = [r for r in rows if r.get("category") == "placeholder"]
    vacuous = [r for r in rows if r.get("status") == "REFUTED_AS_THEOREM"]
    return {
        "total": total,
        "by_cat": by_cat,
        "by_status": by_status,
        "by_layer": by_layer,
        "clearable_ok": clearable_ok,
        "needs_new": needs_new,
        "placeholder": placeholder,
        "vacuous": vacuous,
    }


def render_dashboard(rows: list[dict], proved: str, claimed: str) -> str:
    s = summarize(rows)
    lines = []
    lines.append("# 公理债务仪表盘（生成体 · 禁止手改）")
    lines.append("")
    lines.append("> 由 `tools/debt_dashboard.py` 生成。改数据请改 ledger CSV 后重跑。")
    lines.append("")
    lines.append("## 1. 债务总览")
    lines.append("")
    lines.append(f"- 台账条数：**{s['total']}**")
    lines.append(f"- 真实证明率：**{proved}** / {claimed}"
                 + ("（UNKNOWN：未提供计数，不编造）" if proved == "UNKNOWN" else "（输入值，非本工具计算）"))
    lines.append("")
    lines.append("### 四分类")
    lines.append("")
    lines.append("| 类别 | 条数 | 占比 |")
    lines.append("|---|---:|---:|")
    for c in CATEGORIES:
        n = s["by_cat"].get(c, 0)
        if n or c != "other":
            pct = 100.0 * n / s["total"] if s["total"] else 0.0
            lines.append(f"| {c} | {n} | {pct:.1f}% |")
    lines.append("")
    lines.append("### 清偿状态")
    lines.append("")
    lines.append("| 状态 | 条数 |")
    lines.append("|---|---:|")
    for st in STATUSES:
        lines.append(f"| {st} | {s['by_status'].get(st, 0)} |")
    lines.append("")
    lines.append("### 分层")
    lines.append("")
    lines.append("| 层 | 条数 |")
    lines.append("|---|---:|")
    for layer, n in sorted(s["by_layer"].items(), key=lambda x: -x[1]):
        lines.append(f"| {layer} | {n} |")
    lines.append("")
    lines.append("## 2. 清偿候选（needs_new_axiom==0）")
    lines.append("")
    if s["clearable_ok"]:
        lines.append("| id | name | category | status | proof_pattern |")
        lines.append("|---|---|---|---|---|")
        for r in s["clearable_ok"]:
            lines.append(f"| {r['id']} | {r['name']} | {r['category']} | {r['status']} | {r.get('proof_pattern','')} |")
    else:
        lines.append("（无）")
    lines.append("")
    lines.append("## 3. 占位公理清单")
    lines.append("")
    if s["placeholder"]:
        lines.append("| id | name | status | notes |")
        lines.append("|---|---|---|---|")
        for r in s["placeholder"]:
            lines.append(f"| {r['id']} | {r['name']} | {r['status']} | {r.get('notes','')} |")
    else:
        lines.append("（无）")
    lines.append("")
    lines.append("## 4. 虚假定理负对照（REFUTED_AS_THEOREM）")
    lines.append("")
    for r in s["vacuous"]:
        lines.append(f"- `{r['id']}` {r['name']} — {r.get('notes','')}")
    if not s["vacuous"]:
        lines.append("（无）")
    lines.append("")
    lines.append("## 5. C-002 样本级判定")
    lines.append("")
    n_clear = len(s["clearable_ok"])
    verdict = "SUPPORTED" if n_clear >= 5 else "REFUTED"
    lines.append(f"- 可清偿数（不引入新公理）：**{n_clear}**")
    lines.append(f"- 阈值：≥5 → 样本级 **{verdict}**")
    lines.append(f"- 引入新公理的候选：{len(s['needs_new'])} 条（不计入可清偿）")
    lines.append("- **口径**：仅样本台账，不得外推为上游全库 478 条结论。")
    lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="公理债务台账 -> 仪表盘")
    p.add_argument("--ledger", required=True)
    p.add_argument("--out", default="docs/DASHBOARD.md")
    p.add_argument("--proved", default="UNKNOWN", help="零公理独立推导数")
    p.add_argument("--claimed", default="UNKNOWN", help="声称定理总数")
    args = p.parse_args(argv)

    rows = load_ledger(args.ledger)
    if not rows:
        print("EMPTY_LEDGER", file=sys.stderr)
        return 2
    text = render_dashboard(rows, args.proved, args.claimed)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    s = summarize(rows)
    print(f"OK total={s['total']} clearable={len(s['clearable_ok'])} "
          f"placeholder={len(s['placeholder'])} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
