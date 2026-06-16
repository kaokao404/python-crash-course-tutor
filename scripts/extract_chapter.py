#!/usr/bin/env python3
"""从《Python编程：从入门到实践》EPUB 中提取目录或章节文本。

用法：
    python extract_chapter.py <epub路径> toc
    python extract_chapter.py <epub路径> chapter <章节标题关键字>

示例：
    python extract_chapter.py "<YOUR_TEXTBOOK_EPUB_PATH>" toc
    python extract_chapter.py "<YOUR_TEXTBOOK_EPUB_PATH>" chapter "第 2 章"
"""

import io
import json
import re
import sys
import zipfile
from pathlib import Path

from lxml import html

# 在 Windows GBK 终端下也尽量以 UTF-8 输出；无法输出时回退到替代符
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")
except AttributeError:
    pass

CONTENT_PATH = "OEBPS/Text/part0000.xhtml"


def _find_content_path(zf: zipfile.ZipFile) -> str:
    """在 EPUB 中定位主内容文件。"""
    candidates = [n for n in zf.namelist() if n.startswith("OEBPS/Text/") and n.endswith(".xhtml")]
    if CONTENT_PATH in candidates:
        return CONTENT_PATH
    if candidates:
        # 优先选择体积最大的 xhtml（通常就是正文合集）
        return max(candidates, key=lambda n: zf.getinfo(n).file_size)
    raise FileNotFoundError("EPUB 中未找到 xhtml 正文文件")


def _heading_level(tag: str) -> int:
    if tag and tag.startswith("h") and len(tag) == 2 and tag[1].isdigit():
        return int(tag[1])
    return 0


def _clean_text(text: str) -> str:
    # 压缩空白、移除空行
    lines = [line.strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def extract_toc(zf: zipfile.ZipFile):
    content_path = _find_content_path(zf)
    tree = html.fromstring(zf.read(content_path))
    toc = []
    for elem in tree.iter():
        lvl = _heading_level(elem.tag)
        if not lvl:
            continue
        text = "".join(elem.itertext()).strip()
        if text:
            toc.append({"level": lvl, "title": text})
    return toc


def extract_section(zf: zipfile.ZipFile, pattern: str):
    """提取标题匹配 pattern 的章节，直到下一个同级或更高级标题。"""
    content_path = _find_content_path(zf)
    raw = zf.read(content_path)
    tree = html.fromstring(raw)

    # 收集所有标题元素
    headings = []
    for elem in tree.iter():
        lvl = _heading_level(elem.tag)
        if not lvl:
            continue
        text = "".join(elem.itertext()).strip()
        if text:
            headings.append({"level": lvl, "title": text, "elem": elem})

    # 找到匹配的标题
    target = None
    pat = re.compile(pattern, re.IGNORECASE)
    for h in headings:
        if pat.search(h["title"]):
            target = h
            break
    if target is None:
        raise ValueError(f"未找到匹配 '{pattern}' 的章节")

    # 收集从该标题到下一个同级/更高级标题之间的所有文本
    collecting = False
    parts = []
    for elem in tree.iter():
        if elem is target["elem"]:
            collecting = True
            parts.append(target["title"])
            continue
        if collecting:
            lvl = _heading_level(elem.tag)
            if lvl and lvl <= target["level"]:
                break
            if elem.tag in ("p", "pre", "code", "li", "blockquote", "div"):
                txt = "".join(elem.itertext()).strip()
                if txt:
                    parts.append(txt)

    return "\n\n".join(parts)


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(1)

    epub_path = Path(sys.argv[1]).expanduser().resolve()
    command = sys.argv[2]

    if not epub_path.exists():
        print(f"文件不存在: {epub_path}", file=sys.stderr)
        sys.exit(1)

    with zipfile.ZipFile(epub_path, "r") as zf:
        if command == "toc":
            toc = extract_toc(zf)
            print(json.dumps(toc, ensure_ascii=False, indent=2))
        elif command == "chapter":
            if len(sys.argv) < 4:
                print("请提供章节标题关键字", file=sys.stderr)
                sys.exit(1)
            pattern = sys.argv[3]
            text = extract_section(zf, pattern)
            print(text)
        else:
            print(f"未知命令: {command}", file=sys.stderr)
            print(__doc__, file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
