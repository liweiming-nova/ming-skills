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

## 同步到本机 Codex

Windows 直接执行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\move-codex.ps1
```

如果你本机安装了 `make`，也可以执行：

```bash
make move-codex
```

行为：

- 优先使用环境变量 `CODEX_HOME`
- 如果未设置，则回退到 `~/.codex/skills`
- 将当前项目 `skills/` 下的所有 skill 目录复制到本机 Codex 的 `skills` 目录

## 从 Codex 导入并规范化

执行：

```bash
make update
```

行为：

- 读取 [config/skills.toml](/C:/homework/ming-skills/config/skills.toml:1) 中配置的全部 skill
- 为每个 skill 执行自己的更新命令
- 默认可用的更新器会优先从当前项目的 `.codex/skills/` 导入
- 如果当前项目没有 `.codex/skills/`，则回退到 `CODEX_HOME/skills` 或 `~/.codex/skills`
- 导入时会规范化到当前仓库的 `skills/<skill-name>/` 结构

新增 skill 时：

1. 在 `config/skills.toml` 里增加一个 `[[skills]]` 条目
2. 为它配置独立的 `command`
3. 再执行 `make update`

## 查看当前 Skill

执行：

```bash
make list
```

行为：

- 展示 `config/skills.toml` 中所有已知的 skill
- 展示当前仓库 `skills/` 目录下已有的 skill
- 标记每个已知 skill 是否已安装到当前仓库
- 标记本地 skill 是否已纳入配置管理

## 安装已知 Skill

执行：

```bash
make add SKILL=ui-ux-pro-max
```

行为：

- 从 `config/skills.toml` 里找到对应 skill 的 `install_command`
- 执行一键安装脚本
- 安装成功后自动执行该 skill 的 `update_command`
- 将 skill 规范化导入到当前仓库的 `skills/<skill-name>/`
- 如果安装器把 skill 先落到当前项目的 `.codex/skills/` 作为中转目录，导入成功后会自动清理这份本地中转副本

## 删除 Skill

执行：

```bash
make delete SKILL=karpathy-coding-style
```

行为：

- 删除当前仓库 `skills/<skill-name>/`
- 同步从 `config/skills.toml` 中移除对应配置
