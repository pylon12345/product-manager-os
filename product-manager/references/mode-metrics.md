# Mode: metrics

## 指标层级
1. **Outcome / North Star**：用户真正获得价值的结果。
2. **Input Metrics**：驱动结果的行为。
3. **Funnel**：访问 → 激活 → 核心价值 → 留存/复用 → 付费。
4. **Guardrails**：投诉、错误、成本、延迟、安全等不能恶化的指标。
5. **Counter-metrics**：防止通过作弊方式优化主指标。

每个关键指标写：定义、事件口径、基准、目标、观察窗口、Owner/数据源。未知则写 `TBD`。

诊断指标变化前，先确认埋点与定义是否变化。

模板：`templates/metrics.md`

诊断总指标时拆开群体占比与组内表现。以基线人群权重重算候选值，与实际总体变化对照。若分组本身由干预产生，不将重加权结果当因果效应。需要判断实验增量时读 `references/mode-experiment.md`。
