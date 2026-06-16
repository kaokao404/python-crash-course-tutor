# Python Crash Course Tutor Skill

一个面向 **VS Code + Kimi Code / 任意 AI Code 插件** 的 Python 一对一学习教练 Skill。

基于 Eric Matthes 的经典教材 [《Python编程：从入门到实践（第 3 版）》](https://nostarch.com/python-crash-course-3rd-edition) 设计，遵循 **20% 讲解 + 80% 演练** 的原则，引导学习者在 VS Code 中写代码、运行程序、调试错误。

> **教材声明**：本仓库不包含教材原文。学习者需自行购买或持有正版教材。`scripts/extract_chapter.py` 仅用于读取用户本地已有的合法 EPUB 副本。

---

## 功能特点

- **自适应学习**：根据掌握度动态调整计划，学得快就加速加挑战，学得慢就补基础。
- **动手优先**：每个知识点最多 2-3 句话 + 一个类比，然后立刻进入编码任务。
- **引导式纠错**：卡住时先提问定位问题，再给出最小提示，不直接贴完整答案。
- **进度追踪**：自动生成学习计划、进度追踪和学习日志。
- **分难度练习**：每个练习提供 L1（基础）、L2（标准）、L3（挑战）三个难度版本。

---

## 文件结构

```
python-crash-course-tutor/
├── SKILL.md                      # Skill 主文件（Prompt 与流程）
├── scripts/
│   └── extract_chapter.py        # 从 EPUB 提取目录或章节文本
├── references/
│   ├── syllabus.md               # 学习大纲
│   ├── adaptive_plan.md          # 自适应调整规则
│   └── exercise_templates.md     # 各章练习模板
└── assets/
    └── vscode_snippets.md        # VS Code 推荐配置
```

---

## 安装使用

### 在 Kimi Code 插件中使用

1. 将本仓库克隆到 Kimi Code 的 skill 目录，例如：
   ```bash
   git clone https://github.com/<你的用户名>/python-crash-course-tutor.git
   ```
2. 将 `SKILL.md` 所在目录放入 Kimi Code 的 skill 扫描路径。
3. 在对话中触发：
   - `/学Python`
   - `/python 教练`
   - `我想学 Python`
   - `继续学 Python`

### 在其他 AI Code 工具中使用

`SKILL.md` 的内容是标准的 Markdown + YAML frontmatter，可迁移到支持自定义 Skill 的任意插件。只需根据目标平台的规范调整文件结构和触发方式。

---

## 快速开始

1. **准备工作区**：在本地创建一个目录，例如 `E:\python-crash-course\`。
2. **准备教材**：确保你已持有《Python编程：从入门到实践（第 3 版）》的合法 EPUB 副本。
3. **配置路径**：将 `SKILL.md` 和 `references/syllabus.md` 中的 `<YOUR_WORKSPACE_DIR>` 和 `<YOUR_TEXTBOOK_EPUB_PATH>` 替换为你的实际路径。
4. **开始学习**：触发 Skill 后，它会读取进度、讲解知识点、给出练习任务。

---

## 依赖

- Python 3.8+
- `lxml`（用于 EPUB 解析）

安装依赖：

```bash
pip install lxml
```

---

## 许可证

[MIT License](./LICENSE)

---

## 致谢

- 本 Skill 的练习设计参考了 Eric Matthes 的《Python编程：从入门到实践（第 3 版）》。
- 感谢所有使用、反馈和改进本仓库的学习者与贡献者。
