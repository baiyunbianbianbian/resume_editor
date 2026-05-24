# Promptfolio — 终端简历生成器

将 JSON 个人数据一键生成**漂亮的 HTML 简历**和 **Markdown 简历**。

## 特点

- **零依赖** — 纯 Python 标准库，无需安装任何第三方包
- 响应式 HTML 设计，适合打印和在线展示
- Markdown 输出可直接用于 GitHub Profile README
- JSON 数据结构清晰，易于版本控制和协作

## 快速开始

```bash
# 使用示例数据生成简历
python -m src.cli

# 使用自定义 JSON
python -m src.cli my-resume.json

# 只生成 HTML
python -m src.cli data/sample.json -f html

# 自定义输出文件名
python -m src.cli data/sample.json -o zhang-san
```

## 文件结构

```
demo14/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── cli.py          # CLI 入口
│   ├── models.py       # 数据模型 (dataclass)
│   └── generator.py    # HTML/Markdown 生成器
├── data/
│   └── sample.json     # 示例数据
├── output/             # 生成文件输出目录
│   └── .gitkeep
└── tests/
    ├── __init__.py
    └── test_generator.py
```

## JSON 数据格式

参考 [data/sample.json](data/sample.json)：

```json
{
  "name": "姓名",
  "title": "职位/目标",
  "email": "邮箱",
  "phone": "电话",
  "github": "GitHub 用户名或链接",
  "website": "个人网站",
  "summary": "一句话简介",
  "skills": [
    {"category": "分类名", "items": ["技能1", "技能2"]}
  ],
  "experiences": [
    {"company": "公司", "title": "职位", "start": "开始", "end": "结束", "highlights": ["亮点1"]}
  ],
  "education": [
    {"school": "学校", "degree": "学位·专业", "start": "开始", "end": "结束"}
  ],
  "projects": [
    {"name": "项目名", "url": "链接", "description": "描述"}
  ]
}
```

## 运行测试

```bash
pytest tests/ -v
```
