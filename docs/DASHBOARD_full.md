# 公理债务仪表盘（生成体 · 禁止手改）

> 由 `tools/debt_dashboard.py` 生成。改数据请改 ledger CSV 后重跑。

## 1. 债务总览

- 台账条数：**349**
- 真实证明率：**UNKNOWN** / UNKNOWN（UNKNOWN：未提供计数，不编造）

### 四分类

| 类别 | 条数 | 占比 |
|---|---:|---:|
| primitive | 0 | 0.0% |
| definitional | 0 | 0.0% |
| schema | 0 | 0.0% |
| placeholder | 3 | 0.9% |

### 清偿状态

| 状态 | 条数 |
|---|---:|
| CLEARED | 111 |
| CANDIDATE | 0 |
| OPEN | 235 |
| BLOCKED | 0 |
| REFUTED_AS_THEOREM | 0 |

### 分层

| 层 | 条数 |
|---|---:|
| lean | 272 |
| agda | 77 |

## 2. 清偿候选（needs_new_axiom==0）

| id | name | category | status | proof_pattern |
|---|---|---|---|---|
| A-0001 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0002 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0003 | strong_solution_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0004 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0005 | leray_hopf_existence | axiom | CLEARED | CLEARABLE |
| A-0006 | energy_dissipation_bound | axiom | CLEARED | CLEARABLE |
| A-0007 | sylva_ns_regularity | axiom | CLEARED | CLEARABLE |
| A-0008 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0009 | couplingHierarchy | axiom | CLEARED | CLEARABLE |
| A-0010 | emergentEinsteinEquation | axiom | CLEARED | CLEARABLE |
| A-0011 | chargeQuantization | axiom | CLEARED | CLEARABLE |
| A-0012 | emergentBlackHoleEntropy | axiom | CLEARED | CLEARABLE |
| A-0013 | protonLifetimePrediction | axiom | CLEARED | CLEARABLE |
| A-0014 | alphaRunningDeviation | axiom | CLEARED | CLEARABLE |
| A-0015 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0016 | sylva_ns_regularity | axiom | CLEARED | CLEARABLE |
| A-0017 | global_existence_small_data | axiom | CLEARED | CLEARABLE |
| A-0018 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0019 | strong_solution_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0020 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0021 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0022 | leray_hopf_existence | axiom | CLEARED | CLEARABLE |
| A-0023 | local_regularity_holds | axiom | CLEARED | CLEARABLE |
| A-0024 | global_weak_existence | axiom | CLEARED | CLEARABLE |
| A-0025 | error_bound_axiom | axiom | CLEARED | CLEARABLE |
| A-0059 | V | postulate | CLEARED | CLEARABLE |
| A-0060 | V | postulate | CLEARED | CLEARABLE |
| A-0091 | BerryConnection_GaugeTransformationLaw | axiom | CLEARED | CLEARABLE |
| A-0092 | exteriorDerivativeOfBerryConnection | axiom | CLEARED | CLEARABLE |
| A-0093 | BerryPhase_GaugeInvariance | axiom | CLEARED | CLEARABLE |
| A-0095 | NonAbelBerryConnection_AbelLimit | axiom | CLEARED | CLEARABLE |
| A-0102 | CNFEncoding_soundness | axiom | CLEARED | CLEARABLE |
| A-0103 | CNFEncoding_completeness | axiom | CLEARED | CLEARABLE |
| A-0113 | SAT_in_NP | axiom | CLEARED | CLEARABLE |
| A-0115 | SAT_in_P_implies_P_eq_NP | axiom | CLEARED | CLEARABLE |
| A-0116 | mono | axiom | CLEARED | CLEARABLE |
| A-0117 | complement_closed | axiom | CLEARED | CLEARABLE |
| A-0118 | union_closed | axiom | CLEARED | CLEARABLE |
| A-0120 | P_subset_NP | axiom | CLEARED | CLEARABLE |
| A-0121 | union_closed | axiom | CLEARED | CLEARABLE |
| A-0122 | SAT_in_NP | axiom | CLEARED | CLEARABLE |
| A-0136 | couplingHierarchy | axiom | CLEARED | CLEARABLE |
| A-0137 | emergentEinsteinEquation | axiom | CLEARED | CLEARABLE |
| A-0138 | couplingHierarchy | axiom | CLEARED | CLEARABLE |
| A-0139 | emergentEinsteinEquation | axiom | CLEARED | CLEARABLE |
| A-0140 | couplingHierarchy | axiom | CLEARED | CLEARABLE |
| A-0141 | emergentEinsteinEquation | axiom | CLEARED | CLEARABLE |
| A-0142 | chargeQuantization | axiom | CLEARED | CLEARABLE |
| A-0144 | InstantonModuliDimension | axiom | CLEARED | CLEARABLE |
| A-0150 | KLDivergenceNonNegative | axiom | CLEARED | CLEARABLE |
| A-0166 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0168 | global_existence_small_data | axiom | CLEARED | CLEARABLE |
| A-0169 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0170 | strong_solution_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0171 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0172 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0174 | comp | axiom | CLEARED | CLEARABLE |
| A-0175 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0176 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0177 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0178 | leray_hopf_existence | axiom | CLEARED | CLEARABLE |
| A-0181 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0182 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0183 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0184 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0185 | leray_hopf_existence | axiom | CLEARED | CLEARABLE |
| A-0188 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0189 | beale_kato_majda_criterion | axiom | CLEARED | CLEARABLE |
| A-0190 | weak_strong_uniqueness | axiom | CLEARED | CLEARABLE |
| A-0191 | regularity_criterion | axiom | CLEARED | CLEARABLE |
| A-0192 | leray_hopf_existence | axiom | CLEARED | CLEARABLE |
| A-0195 | ns_energy_debt_analogy | axiom | CLEARED | CLEARABLE |
| A-0208 | RH_statement | axiom | CLEARED | CLEARABLE |
| A-0210 | zero_conjugate_symmetry | axiom | CLEARED | CLEARABLE |
| A-0211 | hardys_theorem_infinitely_many_zeros_on_line | axiom | CLEARED | CLEARABLE |
| A-0212 | zero_density_lower_bound_critical_line | axiom | CLEARED | CLEARABLE |
| A-0213 | SAT_is_NPComplete | axiom | CLEARED | CLEARABLE |
| A-0214 | ThreeSAT_is_NPComplete | axiom | CLEARED | CLEARABLE |
| A-0215 | CircuitSAT_is_NPComplete | axiom | CLEARED | CLEARABLE |
| A-0216 | SAT_CircuitSAT_equivalent | axiom | CLEARED | CLEARABLE |
| A-0217 | planar_3sat_np_complete | axiom | CLEARED | CLEARABLE |
| A-0228 | is | constant | CLEARED | CLEARABLE |
| A-0249 | P_neq_NP | axiom | CLEARED | CLEARABLE |
| A-0250 | shannon_entropy_maximum | axiom | CLEARED | CLEARABLE |
| A-0254 | value_iteration_convergence | axiom | CLEARED | CLEARABLE |
| A-0255 | ramsey_golden_rule | axiom | CLEARED | CLEARABLE |
| A-0256 | metabolic_control_summation | axiom | CLEARED | CLEARABLE |
| A-0259 | quantum_information_unity | axiom | CLEARED | CLEARABLE |
| A-0289 | TKNN_Formula | axiom | CLEARED | CLEARABLE |
| A-0290 | ChernNumberInteger | axiom | CLEARED | CLEARABLE |
| A-0291 | BulkBoundaryCorrespondence2D | axiom | CLEARED | CLEARABLE |
| A-0300 | BSD_known_rank_0 | axiom | CLEARED | CLEARABLE |
| A-0301 | BSD_known_rank_1 | axiom | CLEARED | CLEARABLE |
| A-0302 | Gross_Zagier_formula | axiom | CLEARED | CLEARABLE |
| A-0303 | couplingHierarchy | axiom | CLEARED | CLEARABLE |
| A-0304 | emergentEinsteinEquation | axiom | CLEARED | CLEARABLE |
| A-0305 | chargeQuantization | axiom | CLEARED | CLEARABLE |
| A-0306 | error_bound_axiom | axiom | CLEARED | CLEARABLE |
| A-0316 | partialTraceB_PosSemidef | axiom | CLEARED | CLEARABLE |
| A-0317 | partialTraceB_trace | axiom | CLEARED | CLEARABLE |
| A-0318 | partialTraceA_PosSemidef | axiom | CLEARED | CLEARABLE |
| A-0319 | partialTraceA_trace | axiom | CLEARED | CLEARABLE |
| A-0322 | planar_3sat_np_complete | axiom | CLEARED | CLEARABLE |
| A-0323 | P_neq_NP | axiom | CLEARED | CLEARABLE |
| A-0325 | BerryConnection_GaugeTransformationLaw | axiom | CLEARED | CLEARABLE |
| A-0327 | causal_precedence_transitive_axiom | axiom | CLEARED | CLEARABLE |
| A-0328 | H_theorem | axiom | CLEARED | CLEARABLE |
| A-0331 | arrow_of_time_from_past_hypothesis_axiom | axiom | CLEARED | CLEARABLE |
| A-0332 | hjb_satisfaction | axiom | CLEARED | CLEARABLE |
| A-0333 | q_learning_convergence | axiom | CLEARED | CLEARABLE |
| A-0334 | metabolic_control_summation | axiom | CLEARED | CLEARABLE |

## 3. 占位公理清单

| id | name | status | notes |
|---|---|---|---|
| A-0209 | nontrivial_zero_in_critical_strip | PLACEHOLDER | PLACEHOLDER @ sylva_formalization/SylvaFormalization/RiemannHypothesis.lean:208 |
| A-0224 | GaltonOxAccuracy | PLACEHOLDER | 结论为 True 的空公理 @ sylva_formalization/SylvaFormalization/SYLVA_CollectiveIntelligence.lean:973 |
| A-0340 | trivialZerosFromGammaPoles | PLACEHOLDER | PLACEHOLDER @ sylva_formalization/SylvaFormalization/archive/v5_4x/SelbergZeta_SpectralTheory_v5_42.lean:433 |

## 4. 虚假定理负对照（REFUTED_AS_THEOREM）

（无）

## 5. C-002 样本级判定

- 可清偿数（不引入新公理）：**111**
- 阈值：≥5 → 样本级 **SUPPORTED**
- 引入新公理的候选：0 条（不计入可清偿）
- **口径**：仅样本台账，不得外推为上游全库 478 条结论。
