"""
三书阅读器 — 读取大体积 PDF 和 DOCX 的任意章节内容。

使用方法 (命令行):
  python book_reader.py <file_path> <action> [args]

Actions:
  toc          — 提取目录/大纲
  pages N M    — 提取第 N 到 M 页的文本
  search <kw>  — 搜索关键词，返回所在页码和上下文
  chapter <N>  — 尝试按章节提取 (基于 PDF 书签/outline)
  info         — 显示文件基本信息 (页数、大小、有无书签)

依赖: pip install pymupdf python-docx
"""

import sys
import os


def read_pdf(filepath, action, *args):
    import fitz  # PyMuPDF

    doc = fitz.open(filepath)
    total_pages = doc.page_count

    if action == "info":
        print(f"文件: {os.path.basename(filepath)}")
        print(f"页数: {total_pages}")
        print(f"文件大小: {os.path.getsize(filepath) / 1024 / 1024:.1f} MB")

        toc = doc.get_toc(simple=True)
        if toc:
            print(f"\n目录 / 书签 ({len(toc)} 条):")
            current_chapter = ""
            for level, title, page in toc:
                if level == 1:
                    print(f"\n  [{page:>4}] {title}")
                else:
                    indent = "    " * (level - 1)
                    print(f"  [{page:>4}] {indent}{title}")
        else:
            print("\n无书签/目录信息。")
        return

    if action == "toc":
        toc = doc.get_toc(simple=True)
        if toc:
            for level, title, page in toc:
                indent = "  " * (level - 1)
                print(f"[p{page:>4}] {indent}{title}")
        else:
            print("该 PDF 没有嵌入书签。")
        return

    if action == "pages":
        start = int(args[0]) - 1
        end = min(int(args[1]), total_pages)
        for i in range(start, end):
            page = doc[i]
            text = page.get_text("text")
            print(f"\n{'='*60}")
            print(f"=== 第 {i+1} 页 / 共 {total_pages} 页 ===")
            print(f"{'='*60}\n")
            print(text)
        return

    if action == "search":
        keyword = args[0]
        found = []
        for i in range(total_pages):
            page = doc[i]
            text = page.get_text("text")
            if keyword.lower() in text.lower():
                # 提取前后各一行做上下文
                lines = text.split("\n")
                context_lines = []
                for j, line in enumerate(lines):
                    if keyword.lower() in line.lower():
                        start = max(0, j - 1)
                        end = min(len(lines), j + 2)
                        context_lines.append(" | ".join(lines[start:end]))
                found.append((i + 1, context_lines))

        if found:
            print(f"找到 {len(found)} 页包含 '{keyword}':\n")
            for page_num, contexts in found:
                print(f"--- 第 {page_num} 页 ---")
                for ctx in contexts[:3]:
                    print(f"  {ctx}")
                print()
        else:
            print(f"未找到 '{keyword}'。")
        return

    if action == "chapter":
        toc = doc.get_toc(simple=True)
        if not toc:
            print("该 PDF 没有嵌入书签，无法按章节提取。请使用 pages 命令按页码提取。")
            return
        try:
            idx = int(args[0]) - 1
        except ValueError:
            # 按章节名搜索
            keyword = args[0]
            for i, (level, title, page) in enumerate(toc):
                if keyword in title:
                    start = page
                    if i + 1 < len(toc):
                        end = toc[i + 1][2] - 1
                    else:
                        end = total_pages
                    print(f"匹配章节: [{level}] {title} (第 {start}-{end} 页)\n")
                    for p in range(start - 1, end):
                        page_obj = doc[p]
                        text = page_obj.get_text("text")
                        print(f"\n--- 第 {p+1} 页 ---\n{text}")
                    return
            print(f"未找到包含 '{keyword}' 的章节。可用章节列表:")
            for i, (level, title, page) in enumerate(toc):
                print(f"  [{i+1}] {title}")
            return

        # 按序号提取
        level, title, start_page = toc[idx]
        if idx + 1 < len(toc):
            end_page = toc[idx + 1][2] - 1
        else:
            end_page = total_pages

        print(f"章节: {title} (第 {start_page}-{end_page} 页)\n")
        for p in range(start_page - 1, end_page):
            page_obj = doc[p]
            text = page_obj.get_text("text")
            print(f"\n--- 第 {p+1} 页 ---\n{text}")
        return

    doc.close()


def read_docx(filepath, action, *args):
    from docx import Document

    doc = Document(filepath)

    if action == "info":
        print(f"文件: {os.path.basename(filepath)}")
        print(f"段落数: {len(doc.paragraphs)}")
        print(f"文件大小: {os.path.getsize(filepath) / 1024 / 1024:.1f} MB")
        return

    if action == "search":
        keyword = args[0]
        for i, para in enumerate(doc.paragraphs):
            if keyword.lower() in para.text.lower():
                print(f"[段{i}] {para.text.strip()[:300]}")
                print()
        return

    if action == "all":
        for para in doc.paragraphs:
            if para.style.name.startswith("Heading"):
                print(f"\n{'#' * int(para.style.name[-1]) if para.style.name[-1].isdigit() else '# '} {para.text}")
            else:
                print(para.text)
        return

    print("DOCX 支持的行动: info, search <kw>, all")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        print("示例:")
        print("  python book_reader.py '朱圣庚上册.pdf' chapter '糖酵解'")
        print("  python book_reader.py 'Biochemistry.pdf' search 'glycolysis'")
        print("  python book_reader.py 'Biochemistry.pdf' pages 150 180")
        print("  python book_reader.py 'Biochemistry.pdf' info")
        sys.exit(1)

    filepath = sys.argv[1]
    action = sys.argv[2]
    args = sys.argv[3:]

    if not os.path.exists(filepath):
        print(f"错误: 文件不存在 — {filepath}")
        sys.exit(1)

    ext = os.path.splitext(filepath)[1].lower()
    if ext == ".pdf":
        read_pdf(filepath, action, *args)
    elif ext == ".docx":
        read_docx(filepath, action, *args)
    else:
        print(f"不支持的文件格式: {ext}")
        sys.exit(1)


if __name__ == "__main__":
    main()
