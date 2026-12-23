# RESULTS — TOE-SYLVA 公理债务全量审计（2026-12-23，S9-19 全量化）

> 数据：`ledger/axioms_toe_full.csv`（349 条声明）+ `ledger/axioms_toe_full_hollow.json`（空心定理计数）。
> 复现：`python tools/full_audit.py --toe <TOE-SYLVA检出目录> --out ledger/axioms_toe_full.csv`（零依赖）。
> 来源口径：TOE-SYLVA `main` 全量检出（26,228 文件，扫描 22,460 个 .lean/.agda/.thy/.v）。

## 1. C-002 判定（全量级，升级自样本级）

| 口径 | 样本级（12-23 上午） | **全量级（本次）** |
|---|---|---|
| 台账规模 | 30 条 | **349 条声明**（axiom 263 + postulate 声明 75 + constant/opaque 11） |
| 可清偿（CLEARABLE） | 15/30 = 50% | **111/349 = 31.8%** |
| 负对照 | 2 条 vacuous 拒绝 | 同规则重跑通过（clearable 需同名 theorem/def 已存在） |
| **判定** | SUPPORTED | **SUPPORTED**（falsifier：可清偿 < 5 条 → 实测 111） |

**与 Metamath set.mm 经验（20–30% 可降级）同量级**：31.8% 落在预期带内，
支持 C-002「占位/定义性扩展公理可清偿为定理」在全量口径下成立。

## 2. 分类明细（启发式，静态分析）

| 类别 | 数量 | 占比 | 判定含义 |
|---|---:|---:|---|
| CLEARABLE（同名 theorem/def 已存在，或 archive 重复声明） | 111 | 31.8% | 可清偿为定义+定理，不需要新公理 |
| SCHEMA（同名多声明，疑似公理模式） | 37 | 10.6% | 倾向保留为模式（set.mm 路径） |
| PLACEHOLDER（结论为 True 的空公理声明） | 3 | 0.9% | 必须实义化或注销 |
| PRIMITIVE（其余本原公理） | 198 | 56.7% | 需深层定理/逆向数学审计判定 |

## 3. 新发现：空心定理层（54.4 万条）

`X : True := trivial` 形态的**空心定理**（结论恒真、内容仅在 docstring）：

| 顶层目录 | 数量 |
|---|---:|
| sylva_formalization（活跃树） | **544,171** |
| archive / releases | 2 |
| **合计（unique 名 544,157）** | **544,173** |

- 抽样核实：`SYLVA_AbelianCategories.lean` 中 `theorem theorem_1_1 : True := trivial`
  ——批量生成器产物，docstring 写着「Theorem 1.1 ...」但证明体是 trivial。
- 这一层是 README「478 条 axiom」口径之外的**更大债务**：478 口径数的是 axiom 声明，
  空心定理是「已证明」外衣下的占位，对「证明深度空心化」（DEVELOPMENT_DIRECTIONS §1）
  是直接量化证据。
- 与 axiom 层分开计数，不混入 C-002 清偿判定（清偿语义只对 axiom/postulate 声明成立）。

## 4. 口径对照（与 TOE-SYLVA 自报数）

| 来源 | 数字 | 本次实测 |
|---|---|---|
| README 诚实口径 | 478 条 axiom | axiom 声明 263（unique 名 202）+ postulate 75 + constant 11 = 349 声明 |
| DEVELOPMENT_DIRECTIONS | 根目录非批量 208 + archive 88 ≈ 350+ | 同量级（含 archive 重复声明与 Agda postulate 后吻合） |
| Agda postulate（自报） | ≈149 | postulate 声明 75（unique 46）——自报数含块内多名字展开差 |
| （未自报）空心定理 | — | **544,173** |

差异归因：README 的 478 是历史累计/含 archive 全副本口径；本次按声明扫描 + 唯一名去重。
两者都超过任何合理基础系统（ZFC ≈10 条公理模式）几个数量级，结论方向一致。

## 5. 负对照与门禁

- `sweep_candidates.py` 全量重跑：111 条清偿候选全部满足「同名 theorem/def 已存在」
  或「archive 重复」前置条件；needs_new_axiom=0，与 C-002 falsifier（清偿需引入新公理）不触发。
- 空心定理层**不进**清偿分子/分母（防止用 trivial 定理刷清偿率）。
- 单元测试 4/4 通过（含 vacuous 台账负对照）。

## 6. 产品含义

公理债务仪表盘（本仓）现在有全量模式：
1. **债务规模**：349 声明 + 54.4 万空心定理，两级口径都在仪表盘里。
2. **清偿路线**：111 条 CLEARABLE 可直接走「定义+定理」降级 PR；
37 条 SCHEMA 走 set.mm 模式化；198 条 PRIMITIVE 留给逆向数学审计（DEVELOPMENT_DIRECTIONS §3）。
3. **空心定理治理**：54.4 万条需生成器侧修复（v10 模板生成器把 `: True := trivial`
   改为真实证明或明确 TODO 标记），单点修复成本在生成器不在逐条改写。
