# axiom-debt-dashboard — 公理债务仪表盘（research-os S9 · 编号 19）

> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 来源猜想：**C-002 占位公理可清偿为定理**（research-os 登记册）·
> 上游：TOE-SYLVA `DEVELOPMENT_DIRECTIONS.md` §1.4 / §2.1（公理审计与分层）
> 状态：`RUNNING`（零硬件，纯审计工具）· 2026-12-23
> 纪律：不申请专利、不持权益；结论限于账面审计，不构成对上游理论正确性的判断。

## 一句话

把「478 条 axiom + 149 个 postulate、其中多少是占位/可清偿」从口头焦虑变成**可机判的债务台账 + 仪表盘**：
每条公理标类别/层级/清偿状态，输出债务率、真实证明率、清偿候选，并直接检验猜想 C-002。

## 背景数字（上游自述，已入台账脚注）

| 量 | 值 | 出处 |
|---|---|---|
| axiom 总数（README 诚实口径） | 478 | TOE README / DEV_DIR §1.4 |
| Agda postulate | 149（全部 CLAIM，Windows OOM 未编译） | DEV_DIR §1.4 |
| 批量平凡「定理」估算 | ~6×10⁷ 条声明，人工非平凡 <0.1% | DEV_DIR §1 |
| 四分类 | primitive / definitional extension / schema / placeholder(`True`) | DEV_DIR §2.1 |
| Metamath set.mm 先例 | 原始公理模式 20–30% 可降级为定理 | Megill & Wheeler 2019 |
| 已知反模式 | vacuous theorem（结论 `True` / 前提永假 / `rfl` 命名「定理」） | TOE AGENTS.md |

## 一键复现

```bash
python tools/debt_dashboard.py --ledger ledger/axioms_sample.csv --out docs/DASHBOARD.md
python tools/sweep_candidates.py --ledger ledger/axioms_sample.csv   # C-002 检验
python -m unittest discover tests                                     # 全部测试
```

## 输出（docs/DASHBOARD.md 由脚本生成，禁止手改）

- 债务总览：总数 / 四分类占比 / 分层占比
- 清偿状态：CLEARED / CANDIDATE / OPEN / BLOCKED
- **真实证明率** = 零公理、零 postulate 的独立推导数 ÷ 声称定理总数（上游唯一口径）
- C-002 判定：可清偿数 ≥ 5 且不引入新公理 → 本样本级 SUPPORTED；否则按 falsifier

## C-002 检验口径（预注册）

| 项 | 阈值 | 来源 |
|---|---|---|
| 可清偿数（sample） | ≥ 5 | research-os falsifier |
| 清偿是否引入新公理 | 必须为 0 | research-os falsifier |
| 样本性质 | **样本级**，不得外推为全库 478 条的结论 | 本仓口径 |

## 目录

- `tools/debt_dashboard.py` — 台账 → 仪表盘生成器（零依赖）
- `tools/sweep_candidates.py` — 可清偿候选扫描 + C-002 判定
- `ledger/axioms_sample.csv` — 样本台账（30 条，含负对照）
- `docs/方法.md` — 分类学与字段口径
- `docs/RESULTS.md` — 本次样本审计结果
- `tests/` — 单元测试（含负对照）

## 边界

- 样本台账为**结构化样例**（字段与分类学对齐上游），不是 TOE 全库导出；全库扫描需上游 `.lean` 文件树，列为后续扩展。
- 「可清偿」是账面判定（证明模式匹配 rfl/trivial/definitional），不等于已完成形式化清偿。
