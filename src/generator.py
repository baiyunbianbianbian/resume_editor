from __future__ import annotations

import textwrap
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .models import Resume

HTML_TEMPLATE = textwrap.dedent("""\
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name} - {title}</title>
<style>
  :root {{ --bg: #fafafa; --card: #fff; --text: #333; --muted: #666; --accent: #2563eb; --border: #e5e7eb; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{ font-family: "PingFang SC", "Microsoft YaHei", sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }}
  .container {{ max-width: 800px; margin: 40px auto; padding: 0 20px; }}
  .header {{ background: var(--card); border-radius: 12px; padding: 36px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(0,0,0,.08); }}
  .header h1 {{ font-size: 28px; margin-bottom: 4px; }}
  .header .title {{ font-size: 16px; color: var(--accent); margin-bottom: 12px; }}
  .header .contact {{ font-size: 14px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 16px; }}
  .header .contact span {{ white-space: nowrap; }}
  .section {{ background: var(--card); border-radius: 12px; padding: 28px 36px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,.08); }}
  .section h2 {{ font-size: 18px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid var(--accent); }}
  .skill-group {{ margin-bottom: 10px; }}
  .skill-group .cat {{ font-weight: 600; font-size: 14px; color: var(--accent); min-width: 60px; display: inline-block; }}
  .skill-group .items {{ font-size: 14px; color: var(--text); }}
  .exp-item, .edu-item, .proj-item {{ margin-bottom: 18px; }}
  .exp-item:last-child, .edu-item:last-child, .proj-item:last-child {{ margin-bottom: 0; }}
  .exp-header, .edu-header {{ display: flex; justify-content: space-between; align-items: baseline; }}
  .exp-header .org, .edu-header .org {{ font-weight: 600; font-size: 15px; }}
  .exp-header .role, .edu-header .degree {{ font-size: 14px; color: var(--muted); }}
  .exp-header .date {{ font-size: 13px; color: var(--muted); white-space: nowrap; }}
  .exp-item ul {{ margin-top: 6px; padding-left: 20px; }}
  .exp-item li {{ font-size: 14px; margin-bottom: 2px; }}
  .proj-item .proj-name {{ font-weight: 600; font-size: 15px; }}
  .proj-item .proj-url {{ font-size: 13px; color: var(--accent); margin-left: 8px; }}
  .proj-item .proj-desc {{ font-size: 14px; color: var(--muted); margin-top: 2px; }}
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>{name}</h1>
    <div class="title">{title}</div>
    <div class="contact">
      <span>📧 {email}</span><span>📱 {phone}</span>
      <span>🔗 {github}</span><span>🌐 {website}</span>
    </div>
  </div>

  <div class="section">
    <h2>个人简介</h2>
    <p style="font-size:14px">{summary}</p>
  </div>

  <div class="section">
    <h2>技能</h2>
    {skills_html}
  </div>

  <div class="section">
    <h2>工作经历</h2>
    {experiences_html}
  </div>

  <div class="section">
    <h2>教育背景</h2>
    {education_html}
  </div>

  <div class="section">
    <h2>项目</h2>
    {projects_html}
  </div>
</div>
</body>
</html>
""")

MD_TEMPLATE = """\
# {name}

**{title}**

{email} | {phone} | {github} | {website}

---

## 个人简介

{summary}

---

## 技能

{skills_md}

---

## 工作经历

{experiences_md}

---

## 教育背景

{education_md}

---

## 项目

{projects_md}
"""


def _format_date(start: str, end: str) -> str:
    return f"{start} - {end}"


def generate_html(resume: Resume) -> str:
    def build_skills() -> str:
        rows = []
        for sg in resume.skills:
            rows.append(
                f'<div class="skill-group">'
                f'<span class="cat">{sg.category}</span> '
                f'<span class="items">{", ".join(sg.items)}</span>'
                f"</div>"
            )
        return "\n".join(rows)

    def build_experiences() -> str:
        blocks = []
        for exp in resume.experiences:
            lis = "".join(f"<li>{h}</li>" for h in exp.highlights)
            blocks.append(
                f'<div class="exp-item">'
                f'<div class="exp-header">'
                f'<span class="org">{exp.company}</span>'
                f'<span class="date">{_format_date(exp.start, exp.end)}</span>'
                f"</div>"
                f'<div class="role">{exp.title}</div>'
                f"<ul>{lis}</ul>"
                f"</div>"
            )
        return "\n".join(blocks)

    def build_education() -> str:
        blocks = []
        for edu in resume.education:
            blocks.append(
                f'<div class="edu-item">'
                f'<div class="edu-header">'
                f'<span class="org">{edu.school}</span>'
                f'<span class="date">{_format_date(edu.start, edu.end)}</span>'
                f"</div>"
                f'<div class="degree">{edu.degree}</div>'
                f"</div>"
            )
        return "\n".join(blocks)

    def build_projects() -> str:
        blocks = []
        for proj in resume.projects:
            blocks.append(
                f'<div class="proj-item">'
                f'<span class="proj-name">{proj.name}</span>'
                f'<a class="proj-url" href="https://{proj.url}">{proj.url}</a>'
                f'<div class="proj-desc">{proj.description}</div>'
                f"</div>"
            )
        return "\n".join(blocks)

    return HTML_TEMPLATE.format(
        name=resume.name,
        title=resume.title,
        email=resume.email,
        phone=resume.phone,
        github=resume.github,
        website=resume.website,
        summary=resume.summary,
        skills_html=build_skills(),
        experiences_html=build_experiences(),
        education_html=build_education(),
        projects_html=build_projects(),
    )


def generate_md(resume: Resume) -> str:
    def build_skills() -> str:
        return "\n".join(
            f"- **{sg.category}**: {', '.join(sg.items)}" for sg in resume.skills
        )

    def build_experiences() -> str:
        blocks = []
        for exp in resume.experiences:
            blocks.append(
                f"### {exp.company} — {exp.title}\n"
                f"{_format_date(exp.start, exp.end)}\n\n"
                + "".join(f"- {h}\n" for h in exp.highlights)
            )
        return "\n".join(blocks)

    def build_education() -> str:
        return "\n".join(
            f"- **{edu.school}** — {edu.degree} ({_format_date(edu.start, edu.end)})"
            for edu in resume.education
        )

    def build_projects() -> str:
        return "\n".join(
            f"- **{proj.name}** — [{proj.url}](https://{proj.url})\n  {proj.description}"
            for proj in resume.projects
        )

    return MD_TEMPLATE.format(
        name=resume.name,
        title=resume.title,
        email=resume.email,
        phone=resume.phone,
        github=resume.github,
        website=resume.website,
        summary=resume.summary,
        skills_md=build_skills(),
        experiences_md=build_experiences(),
        education_md=build_education(),
        projects_md=build_projects(),
    )
