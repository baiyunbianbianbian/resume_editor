import json
from pathlib import Path

import pytest

from src.models import Resume
from src.generator import generate_html, generate_md

DATA_PATH = Path(__file__).parent.parent / "data" / "sample.json"


@pytest.fixture
def resume():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    return Resume.from_dict(data)


def test_models_from_dict(resume):
    assert resume.name == "张三"
    assert resume.title == "全栈开发工程师"
    assert len(resume.skills) == 4
    assert resume.skills[0].category == "语言"
    assert resume.skills[0].items == ["Python", "TypeScript", "Go", "Rust"]
    assert len(resume.experiences) == 2
    assert resume.experiences[0].company == "字节跳动"
    assert len(resume.education) == 2
    assert len(resume.projects) == 2


def test_generate_html(resume):
    html = generate_html(resume)
    assert "<!DOCTYPE html>" in html
    assert resume.name in html
    assert resume.title in html
    assert resume.email in html
    assert "字节跳动" in html
    assert "浙江大学" in html
    assert "AI Code Reviewer" in html
    assert "</html>" in html


def test_generate_md(resume):
    md = generate_md(resume)
    assert resume.name in md
    assert resume.title in md
    assert "## 个人简介" in md
    assert "## 技能" in md
    assert "## 工作经历" in md
    assert "## 教育背景" in md
    assert "## 项目" in md
