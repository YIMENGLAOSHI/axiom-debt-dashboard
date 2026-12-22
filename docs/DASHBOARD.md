# 公理债务仪表盘（生成体 · 禁止手改）

> 由 `tools/debt_dashboard.py` 生成。改数据请改 ledger CSV 后重跑。

## 1. 债务总览

- 台账条数：**30**
- 真实证明率：**UNKNOWN** / UNKNOWN（UNKNOWN：未提供计数，不编造）

### 四分类

| 类别 | 条数 | 占比 |
|---|---:|---:|
| primitive | 10 | 33.3% |
| definitional | 4 | 13.3% |
| schema | 8 | 26.7% |
| placeholder | 8 | 26.7% |

### 清偿状态

| 状态 | 条数 |
|---|---:|
| CLEARED | 9 |
| CANDIDATE | 6 |
| OPEN | 13 |
| BLOCKED | 0 |
| REFUTED_AS_THEOREM | 2 |

### 分层

| 层 | 条数 |
|---|---:|
| algebra | 9 |
| logic | 7 |
| set | 6 |
| physics_core | 3 |
| order | 2 |
| schema | 1 |
| analysis | 1 |
| info_geometry | 1 |

## 2. 清偿候选（needs_new_axiom==0）

| id | name | category | status | proof_pattern |
|---|---|---|---|---|
| A-001 | add_zero | schema | CLEARED | rfl |
| A-002 | mul_one | schema | CLEARED | rfl |
| A-003 | zero_add | schema | CLEARED | rfl |
| A-004 | one_mul | schema | CLEARED | rfl |
| A-005 | sub_self | schema | CLEARED | rfl |
| A-006 | True_intro | placeholder | CANDIDATE | trivial |
| A-007 | and_true | placeholder | CANDIDATE | trivial |
| A-008 | not_false | placeholder | CANDIDATE | False.elim |
| A-009 | eq_refl_def | definitional | CLEARED | definition |
| A-010 | add_comm_schema | schema | CANDIDATE | induction |
| A-011 | mul_comm_schema | schema | CANDIDATE | induction |
| A-012 | le_refl | schema | CLEARED | rfl |
| A-024 | dirichlet_char_def | definitional | CLEARED | definition |
| A-025 | dedekind_int_def | definitional | CLEARED | definition |
| A-030 | definition_dummy | definitional | CANDIDATE | definition |

## 3. 占位公理清单

| id | name | status | notes |
|---|---|---|---|
| A-006 | True_intro | CANDIDATE | 结论 True 的空公理 |
| A-007 | and_true | CANDIDATE | vacuous 形态 |
| A-008 | not_false | CANDIDATE | vacuous 形态 |
| A-021 | chern_simons_level | OPEN | 物理核心占位 137 相关禁止当结果 |
| A-022 | einstein_cartan_ax | OPEN | 物理核心占位 |
| A-023 | spectral_action_ax | OPEN | 物理核心占位 |
| A-026 | cramér_rao_true | REFUTED_AS_THEOREM | 负对照：结论 True 冒充定理（上游教训 T-待1） |
| A-027 | dummy_vacuous | REFUTED_AS_THEOREM | 负对照：前提永假 |

## 4. 虚假定理负对照（REFUTED_AS_THEOREM）

- `A-026` cramér_rao_true — 负对照：结论 True 冒充定理（上游教训 T-待1）
- `A-027` dummy_vacuous — 负对照：前提永假

## 5. C-002 样本级判定

- 可清偿数（不引入新公理）：**15**
- 阈值：≥5 → 样本级 **SUPPORTED**
- 引入新公理的候选：0 条（不计入可清偿）
- **口径**：仅样本台账，不得外推为上游全库 478 条结论。
