# RESULTS — 样本级公理债务审计（2026-12-23）

> 数据：`ledger/axioms_sample.csv`（30 条样本台账，含 2 条负对照）。
> 复现：`python tools/debt_dashboard.py --ledger ledger/axioms_sample.csv --out docs/DASHBOARD.md`
> 生成体：`docs/DASHBOARD.md`（禁止手改）。

## 1. 样本总览

| 指标 | 值 |
|---|---|
| 台账条数 | 30 |
| 可清偿（不引入新公理） | **15** |
| 占位公理（placeholder） | 8 |
| 虚假定理负对照被识别 | 2/2 |
| 真实证明率 | UNKNOWN（未提供 proved/claimed 计数，不编造） |

## 2. C-002 样本级判定

| 项 | 结果 |
|---|---|
| 可清偿数 | 15 ≥ 5 |
| 引入新公理的候选 | 0 |
| **判定** | **SUPPORTED（样本级）** |

- 15 条可清偿中：5 条 `rfl` 级（A-001~005）、3 条 `trivial`/`False.elim` 级占位（A-006~008）、3 条定义性扩展（A-009/024/025/030）、3 条模式实例（A-010/011/012）。
- 负对照 A-026（Cramér–Rao `True` 冒充定理）与 A-027（前提永假）均被判 `REFUTED_AS_THEOREM`，**未混入候选**——扫描器无假阳性漏洞。

## 3. 与上游数字的对照（仅脚注，不做外推）

- 上游抽样称「存在 rfl 级可证公理」（DEV_DIR §2.1/§3），本样本以 5 条 `rfl` 级复现该定性判断。
- Metamath set.mm 先例 20–30% 可降级：样本 15/30 = 50% 可清偿，**高于** set.mm 先例——但样本是结构化样例（刻意高密度放了 trivial/definitional 项），**不得**解读为「TOE 全库一半可清偿」。

## 4. 局限

1. 样本非全库抽样，是字段/分类学对齐的结构化样例；
2. 「可清偿」= 账面模式匹配，不等于已完成形式化清偿（需 Lean/Agda 端验证）；
3. 真实证明率依赖上游 proved/claimed 计数输入，本工具拒绝估算；
4. 物理核心占位（A-021~023）按上游边界保持 OPEN，137 不得当推导结果。

## 5. 下一步

- 全库扫描：上游 `.lean` 文件树 → 批量分类（需克隆全库或上游导出清单）；
- 与 S9-20 claim-proof-graph 对接：清偿动作写入主张—证明血缘；
- C-002 状态回写 research-os：`sample-level SUPPORTED`，全库检验仍 OPEN。
