# 律师 skill · 法律 AI 技能集

法律实务场景的 AI 技能集合，覆盖案例论证、评估报告、备忘录生成、法学期刊论文写作、数据合规等方向。所有 skill 均为自创，可导入 OpenClaw / Claude Code 等 AI Agent 平台使用。

## 技能目录

| 名称 | 功能 |
|------|------|
| **legal-case-analysis** | 民商诉讼高级合伙人模拟，偏建设工程/合同纠纷/再审策略 |
| **legal-case-analysis-template** | 可引用案例论证模板，适合论文/代理意见/法律备忘录 |
| **legal-assessment-report-skill** | 基于案件材料生成法律评估报告、诉讼可行性分析 |
| **legal-memo-generator** | 专业法律备忘录生成，AIRAC 写作法，支持类案检索 |
| **legal-paper-anti-ai-traces** | 法学论文/正式文本去 AI 痕迹，规避机械文风与逻辑漂移 |
| **legal-source-verifier** | 法条链接、引用来源、附件真实性的自动化核验 |
| **legal-thesis-ideation** | 法学论文一体化（选题→开题→文献→BibTeX→去重） |
| **data-compliance-ai-rd** | AI 数据合规研报：项目梳理、技术规则、工作流设计 |
| **presidio-data-compliance** | 基于 Presidio 的 PII 检测与数据合规扫描流水线 |
| **wps-case-file-organizer** | 律师卷宗文件整理与归档辅助 |
| **creator-rights-assistant** | 创作者权益保护（知识产权相关） |
| **lawcase-search** | 法律案例检索 |

## 使用方式

每个 skill 包含 `SKILL.md`（主定义文件），部分 skill 附带 `references/`（参考文档）和 `scripts/`（辅助脚本）。

在 OpenClaw 中：

```bash
openclaw skill install ./skills/<skill-name>
```

或直接复制到 `~/.openclaw/skills/` 目录。

## 项目结构

```
律师skill/
├── README.md
├── skills/
│   ├── legal-case-analysis/
│   ├── legal-case-analysis-template/
│   ├── legal-assessment-report-skill/
│   ├── legal-memo-generator/
│   ├── legal-paper-anti-ai-traces/
│   ├── legal-source-verifier/
│   ├── legal-thesis-ideation/
│   ├── data-compliance-ai-rd/
│   ├── presidio-data-compliance/
│   ├── wps-case-file-organizer/
│   ├── creator-rights-assistant/
│   └── lawcase-search/
```

## License

MIT
