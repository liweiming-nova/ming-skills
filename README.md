# ming-skills

一个用于沉淀和管理多个 Codex/OpenAI skill 的仓库骨架。

## 目录结构

- `skills/`：正式可用的 skill，每个子目录对应一个独立 skill
- `templates/skill-template/`：新建 skill 时可复制的标准模板
- `scripts/`：仓库级初始化、校验、批量处理脚本
- `examples/`：示例提示词、测试素材或演示数据

## 单个 Skill 推荐结构

```text
my-skill/
├─ SKILL.md
├─ agents/
│  └─ openai.yaml
├─ scripts/
├─ references/
└─ assets/
```

## 建议用法

1. 复制 `templates/skill-template/` 为新的 skill 目录
2. 修改 `SKILL.md` frontmatter 中的 `name` 和 `description`
3. 按需补充 `agents/`、`scripts/`、`references/`、`assets/`
4. 完成后再移动到 `skills/` 下作为正式 skill
