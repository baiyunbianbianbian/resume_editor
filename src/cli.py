from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .models import Resume
from .generator import generate_html, generate_md

OUTPUT = Path("output")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="promptfolio",
        description="从 JSON 数据生成 HTML / Markdown 简历",
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="data/sample.json",
        help="JSON 数据文件路径（默认: data/sample.json）",
    )
    parser.add_argument(
        "-f", "--format",
        choices=["html", "md", "both"],
        default="both",
        help="输出格式（默认: both）",
    )
    parser.add_argument(
        "-o", "--output",
        help="输出文件名（不含扩展名，默认: resume）",
        default="resume",
    )
    args = parser.parse_args(argv)

    data_path = Path(args.input)
    if not data_path.exists():
        print(f"错误: 找不到文件 {data_path}")
        sys.exit(1)

    with open(data_path, encoding="utf-8") as f:
        data = json.load(f)

    resume = Resume.from_dict(data)
    OUTPUT.mkdir(parents=True, exist_ok=True)

    if args.format in ("html", "both"):
        html = generate_html(resume)
        html_path = OUTPUT / f"{args.output}.html"
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"HTML 简历已生成: {html_path}")

    if args.format in ("md", "both"):
        md = generate_md(resume)
        md_path = OUTPUT / f"{args.output}.md"
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"Markdown 简历已生成: {md_path}")


if __name__ == "__main__":
    main()
