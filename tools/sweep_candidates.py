#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sweep_candidates.py — 可清偿候选扫描 + C-002 检验（零第三方依赖）。

判定规则 (预注册):
  CANDIDATE := status in {CLEARED, CANDIDATE} AND needs_new_axiom == 0
  C-002 样本级: count(CANDIDATE) >= 5  -> SUPPORTED else REFUTED
  虚假定理负对照必须被识别 (REFUTED_AS_THEOREM 不计入 CANDIDATE)
"""
from __future__ import annotations

import argparse
import csv
import json
import sys

CLEARABLE = ("CLEARED", "CANDIDATE")


def load(path: str):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{k.strip(): (v or "").strip() for k, v in r.items()}
                for r in csv.DictReader(f) if r.get("id")]


def sweep(rows):
    cand, blocked_new, vacuous = [], [], []
    for r in rows:
        st = r.get("status", "OPEN")
        if st == "REFUTED_AS_THEOREM":
            vacuous.append(r["id"])
            continue
        if st in CLEARABLE:
            if r.get("needs_new_axiom", "0") in ("1", "true", "True"):
                blocked_new.append(r["id"])
            else:
                cand.append(r["id"])
    return cand, blocked_new, vacuous


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--ledger", required=True)
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    rows = load(args.ledger)
    cand, blocked_new, vacuous = sweep(rows)
    verdict = "SUPPORTED" if len(cand) >= 5 else "REFUTED"
    out = {
        "sample_size": len(rows),
        "candidates": cand,
        "candidate_count": len(cand),
        "blocked_by_new_axiom": blocked_new,
        "vacuous_refuted": vacuous,
        "threshold": 5,
        "verdict_sample_level": verdict,
        "scope": "sample ledger only; do NOT extrapolate to full 478",
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"C-002 sample verdict: {verdict} "
              f"({len(cand)} clearable >= 5; new-axiom blocked {len(blocked_new)}; "
              f"vacuous neg-control caught {len(vacuous)})")
        print(f"candidates: {', '.join(cand) if cand else '(none)'}")
    return 0 if verdict == "SUPPORTED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
