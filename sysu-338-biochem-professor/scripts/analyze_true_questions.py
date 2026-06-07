#!/usr/bin/env python3
"""Build a searchable SYSU 338 true-question index and summary statistics.

The parser is intentionally conservative: it preserves every extracted item in
the TSV and marks topic/module tags as keyword-based hints, not authoritative
answers. Re-run this script whenever the cleaned true-question Markdown changes.
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path


YEAR_RE = re.compile(
    r"^\s*(?:#{1,3}\s*)?(?![-*])(?:中山大学\s*)?((?:19|20)\d{2})\s*年.*(?:生物化学|338|入学考试|考研真题|试题|真题)"
)
ALT_YEAR_RE = re.compile(
    r"^\s*(?:#{1,3}\s*)?(?![-*])中山大学\s*((?:19|20)\d{2})\s*年.*"
)
SECTION_RE = re.compile(r"^\s*#{2,4}\s*([一二三四五六七八九十0-9]+[、.．]?\s*.+?)\s*$")
QUESTION_RE = re.compile(r"^\s*(\d{1,3})\s*[、.．)]\s*(.*)$")
QUESTION_SPACE_RE = re.compile(r"^\s*(\d{1,3})\s+(.{4,})$")
SUBPART_RE = re.compile(r"^\s*[（(]\d+[）)]")
DATA_ROW_RE = re.compile(r"^\s*\d+(?:\.\d+)?\s+[-+0-9.？?]+\s+[-+0-9.？?]+")


MODULE_PATTERNS: dict[str, list[str]] = {
    "模块①人体组成物质/大分子": ["生物大分子", "蛋白质", "核酸", "多糖", "脂质", "氨基酸", "胶原", "血红蛋白", "DNA", "RNA"],
    "模块②小分子/维生素/辅酶": ["维生素", "辅酶", "辅基", "生物素", "叶酸", "FH4", "THF", "NAD", "FAD", "TPP", "磷酸吡哆醛", "PLP", "SAM"],
    "模块③核酸结构/合成/遗传": ["DNA", "RNA", "核酸", "复制", "转录", "翻译", "密码子", "tRNA", "mRNA", "rRNA", "端粒", "拓扑", "聚合酶", "内含子", "外显子"],
    "模块④蛋白质结构/合成/应用": ["蛋白", "氨基酸", "肽", "血红蛋白", "肌红蛋白", "胶原", "二硫键", "折叠", "伴侣", "泛素", "核糖体", "信号肽"],
    "模块⑤免疫识别": ["免疫", "抗体", "抗原", "Ig", "补体", "单克隆", "纳米抗体"],
    "模块⑥酶性质/功能/应用": ["酶", "Km", "Vmax", "Kcat", "抑制", "激酶", "活化能", "米氏", "Lineweaver", "底物", "催化"],
    "模块⑦核酸和蛋白质摄入及代谢": ["嘌呤", "嘧啶", "核苷酸", "IMP", "AMP", "GMP", "dTMP", "PRPP", "尿酸", "痛风", "氨基酸代谢", "尿素", "脱氨", "转氨"],
    "模块⑧糖类摄入及代谢": ["糖", "葡萄糖", "糖酵解", "糖异生", "糖原", "TCA", "三羧酸", "柠檬酸循环", "丙酮酸", "乳酸", "磷酸戊糖", "PPP"],
    "模块⑨脂类摄入及代谢": ["脂", "脂肪酸", "胆固醇", "酮体", "肉碱", "HMG", "ACC", "乙酰 CoA 羧化酶", "乙酰CoA羧化酶", "软脂", "棕榈", "前列腺素", "磷脂", "VLDL", "LDL", "HDL"],
    "模块⑩生物氧化": ["生物氧化", "氧化磷酸化", "呼吸链", "电子传递", "ATP 合酶", "ATP合酶", "NADH", "FADH", "解偶联", "化学渗透", "Q 循环", "细胞色素", "CO 抑制"],
    "模块⑪生物界面/细胞膜": ["生物膜", "细胞膜", "膜", "受体", "G 蛋白", "G蛋白", "cAMP", "PKA", "信号转导", "磷脂酰丝氨酸", "膜流动性"],
    "模块⑫研究手段": ["SDS", "电泳", "层析", "PCR", "测序", "Western", "Southern", "Northern", "质谱", "核磁", "NMR", "晶体", "AlphaFold", "凝胶", "等电聚焦", "Edman", "Sanger"],
}

TOPIC_PATTERNS: dict[str, list[str]] = {
    "protein-structure": ["蛋白", "氨基酸", "胶原", "血红蛋白", "肌红蛋白", "二硫键", "α-螺旋", "四级结构", "等电点", "茚三酮", "双缩脲"],
    "enzyme-kinetics": ["Km", "Vmax", "Kcat", "米氏", "抑制剂", "竞争性", "非竞争性", "活化能", "Lineweaver", "底物浓度"],
    "nucleic-acids": ["DNA", "RNA", "tRNA", "mRNA", "rRNA", "复制", "转录", "翻译", "密码子", "聚合酶", "端粒", "拓扑", "内含子"],
    "nucleotide-metabolism": ["嘌呤", "嘧啶", "IMP", "AMP", "GMP", "dTMP", "PRPP", "核苷酸", "尿酸", "痛风", "HGPRT"],
    "carbohydrate-metabolism": ["葡萄糖", "糖酵解", "糖异生", "糖原", "乳酸", "丙酮酸", "磷酸戊糖", "PPP", "TCA", "三羧酸", "柠檬酸循环"],
    "lipid-metabolism": ["脂肪酸", "脂", "胆固醇", "酮体", "肉碱", "HMG", "ACC", "乙酰 CoA 羧化酶", "软脂", "前列腺素", "磷脂", "脂蛋白"],
    "amino-nitrogen": ["氨基酸", "尿素", "脱氨", "转氨", "谷氨酸", "天冬氨酸", "GABA", "一碳", "叶酸", "SAM"],
    "biooxidation": ["氧化磷酸化", "呼吸链", "电子传递", "ATP 合酶", "NADH", "FADH", "解偶联", "化学渗透", "细胞色素"],
    "membrane-signal": ["生物膜", "细胞膜", "受体", "G 蛋白", "cAMP", "PKA", "信号", "磷脂酰丝氨酸", "RAC1", "DOCK180"],
    "methods": ["SDS", "电泳", "层析", "PCR", "测序", "Western", "Southern", "Northern", "质谱", "核磁", "晶体", "Edman", "Sanger"],
    "immunology": ["免疫", "抗体", "抗原", "Ig", "补体", "单克隆", "纳米抗体"],
    "vitamins-coenzymes": ["维生素", "辅酶", "生物素", "叶酸", "FH4", "THF", "NAD", "FAD", "TPP", "PLP", "SAM"],
}

ANCHORS: dict[str, list[str]] = {
    "SAM/活性甲基供体": ["SAM", "S.?腺苷.?甲硫氨酸", "腺苷甲硫氨酸", "活性甲基", "甲基.*供体", "甲基.*载体"],
    "HMG-CoA还原酶/胆固醇": ["HMG.?CoA.?还原酶", "HMG.?CoA.?合成酶", "胆固醇.*限速", "胆固醇.*合成", "他汀"],
    "tRNA 3' CCA/腺苷": ["tRNA.*CCA", "tRNA.*3.?末端", "3.?末端.*tRNA", "末端.*腺苷", "腺苷三磷酸"],
    "ACC/脂肪酸合成限速酶": ["乙酰.?CoA.?羧化酶", "乙酰.?辅酶.?A.?羧化酶", "ACC", "脂肪酸.*限速酶", "脂肪酸.*关键酶"],
    "蛋白质280nm吸收": ["280nm", "色氨酸", "酪氨酸", "苯丙氨酸", "紫外"],
    "糖酵解不可逆/限速酶": ["糖酵解.*限速", "糖酵解.*不可逆", "PFK", "磷酸果糖激酶"],
    "尿素循环两个N": ["尿素循环.*两个氮", "尿素.*两个氮", "尿素.*两个.*N", "天冬氨酸.*尿素", "游离.*氨.*尿素", "尿素.*天冬氨酸", "尿素.*游离氨"],
    "IMP到AMP/GMP能量交叉": ["IMP", "次黄苷", "次黄嘌呤核苷酸", "AMP.*GTP", "GMP.*ATP"],
    "PRPP": ["PRPP", "5-磷酸核糖焦磷酸", "磷酸核糖"],
    "FH4/一碳单位": ["FH4", "THF", "四氢叶酸", "一碳单位", "N5-CH3"],
    "嘌呤终产物/痛风": ["痛风", "尿酸", "黄嘌呤氧化酶", "别嘌呤醇"],
    "dTMP/5-FU": ["dTMP", "脱氧胸苷", "5-氟尿嘧啶", "胸苷酸"],
    "GSH": ["GSH", "谷胱甘肽", "谷胱苷肽"],
    "生物氧化/解偶联": ["解偶联", "化学渗透", "氧化磷酸化", "ATP 合酶", "ATP合酶"],
    "蛋白分离纯化/层析": ["层析", "SDS", "电泳", "等电聚焦", "凝胶过滤", "亲和"],
}


@dataclass
class Question:
    year: str
    paper_title: str
    section: str
    qtype: str
    number: str
    start_line: int
    end_line: int
    text_lines: list[str] = field(default_factory=list)

    @property
    def text(self) -> str:
        return " ".join(s.strip() for s in self.text_lines if s.strip())


def clean_heading(line: str) -> str:
    return re.sub(r"^\s*#+\s*", "", line).strip()


def classify_section(section: str) -> str:
    s = section.replace(" ", "")
    if "填空" in s:
        return "fill_blank"
    if "判断" in s or "是非" in s:
        return "true_false"
    if "选择" in s:
        return "choice"
    if "名词" in s:
        return "term_explanation"
    if "简述" in s or "简答" in s:
        return "short_answer"
    if "论述" in s or "问答" in s:
        return "essay"
    if "计算" in s:
        return "calculation"
    return "other"


def matches_any(text: str, patterns: list[str]) -> bool:
    return any(re.search(p, text, flags=re.I) for p in patterns)


def tags_for(text: str, patterns: dict[str, list[str]]) -> list[str]:
    return [label for label, pats in patterns.items() if matches_any(text, pats)]


def parse_questions(source: Path) -> list[Question]:
    lines = source.read_text(encoding="utf-8").splitlines()
    questions: list[Question] = []
    current_year = ""
    current_paper = ""
    current_section = ""
    current_type = ""
    current: Question | None = None
    unnumbered_counter = 0

    def flush(end_line: int) -> None:
        nonlocal current
        if current and current.text.strip():
            current.end_line = max(current.start_line, end_line)
            questions.append(current)
        current = None

    for idx, raw in enumerate(lines, start=1):
        line = raw.rstrip()
        stripped = line.strip()

        year_match = YEAR_RE.match(stripped) or ALT_YEAR_RE.match(stripped)
        if year_match and not stripped.startswith("-"):
            flush(idx - 1)
            current_year = year_match.group(1)
            current_paper = clean_heading(stripped)
            current_section = ""
            current_type = ""
            unnumbered_counter = 0
            continue

        if not current_year:
            continue

        section_match = SECTION_RE.match(stripped)
        if section_match:
            flush(idx - 1)
            current_section = section_match.group(1).strip()
            current_type = classify_section(current_section)
            unnumbered_counter = 0
            continue

        if not current_section or not stripped:
            if current and not stripped:
                current.text_lines.append("")
            continue

        is_data_row = bool(DATA_ROW_RE.match(stripped))
        qmatch = None if is_data_row else QUESTION_RE.match(stripped)
        if not qmatch and not is_data_row:
            qmatch = QUESTION_SPACE_RE.match(stripped)

        if qmatch and not SUBPART_RE.match(stripped):
            flush(idx - 1)
            current = Question(
                year=current_year,
                paper_title=current_paper,
                section=current_section,
                qtype=current_type,
                number=qmatch.group(1),
                start_line=idx,
                end_line=idx,
                text_lines=[qmatch.group(2).strip()],
            )
            continue

        if current_type == "true_false" and not current and stripped and current_year == "2025":
            unnumbered_counter += 1
            current = Question(
                year=current_year,
                paper_title=current_paper,
                section=current_section,
                qtype=current_type,
                number=f"unnumbered-{unnumbered_counter}",
                start_line=idx,
                end_line=idx,
                text_lines=[stripped],
            )
            flush(idx)
            continue

        if current_type == "true_false" and current_year == "2025" and stripped:
            flush(idx - 1)
            unnumbered_counter += 1
            current = Question(
                year=current_year,
                paper_title=current_paper,
                section=current_section,
                qtype=current_type,
                number=f"unnumbered-{unnumbered_counter}",
                start_line=idx,
                end_line=idx,
                text_lines=[stripped],
            )
            flush(idx)
            continue

        if current:
            current.text_lines.append(stripped)

    flush(len(lines))
    return questions


def write_index(questions: list[Question], out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(
            [
                "id",
                "year",
                "paper_title",
                "section",
                "question_type",
                "number",
                "source_line_start",
                "source_line_end",
                "module_tags",
                "topic_tags",
                "anchor_tags",
                "question_text",
            ]
        )
        for i, q in enumerate(questions, start=1):
            text = q.text
            qid = f"{q.year}-{i:04d}"
            writer.writerow(
                [
                    qid,
                    q.year,
                    q.paper_title,
                    q.section,
                    q.qtype,
                    q.number,
                    q.start_line,
                    q.end_line,
                    ";".join(tags_for(text, MODULE_PATTERNS)),
                    ";".join(tags_for(text, TOPIC_PATTERNS)),
                    ";".join(tags_for(text, ANCHORS)),
                    text,
                ]
            )


def count_by_question_tags(questions: list[Question], patterns: dict[str, list[str]]) -> dict[str, list[Question]]:
    hits: dict[str, list[Question]] = defaultdict(list)
    for q in questions:
        text = q.text
        for label, pats in patterns.items():
            if matches_any(text, pats):
                hits[label].append(q)
    return hits


def write_stats(questions: list[Question], source: Path, index_path: Path, out_path: Path) -> None:
    by_year = Counter(q.year for q in questions)
    by_type = Counter(q.qtype for q in questions)
    by_year_type = Counter((q.year, q.qtype) for q in questions)
    module_hits = count_by_question_tags(questions, MODULE_PATTERNS)
    topic_hits = count_by_question_tags(questions, TOPIC_PATTERNS)
    anchor_hits = count_by_question_tags(questions, ANCHORS)

    years = sorted(by_year)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        f.write("# SYSU 338 True-Question Statistics\n\n")
        f.write(f"- Source: `{source}`\n")
        f.write(f"- Question index: `{index_path.name}`\n")
        f.write(f"- Extracted questions: {len(questions)}\n")
        f.write(f"- Covered years: {', '.join(years)}\n")
        f.write("- Scope note: 2023 contains multiple recalled versions when present in the source; 2025 is a recalled paper. Counts are item-level matches from the cleaned Markdown, not official answer-key validation.\n")
        f.write("- Tag note: module/topic/anchor counts are keyword-based retrieval aids. Before stating exact years or wording to a student, search `true-question-index.tsv` and verify the source line.\n\n")

        f.write("## Extraction Counts By Year And Type\n\n")
        f.write("| Year | Total | Fill | TF | Choice | Term | Short | Essay | Calc | Other |\n")
        f.write("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n")
        type_cols = ["fill_blank", "true_false", "choice", "term_explanation", "short_answer", "essay", "calculation", "other"]
        for year in years:
            cells = [str(by_year[year])] + [str(by_year_type[(year, t)]) for t in type_cols]
            f.write(f"| {year} | " + " | ".join(cells) + " |\n")

        f.write("\n## Question Type Totals\n\n")
        for label, count in by_type.most_common():
            f.write(f"- `{label}`: {count}\n")

        f.write("\n## Official Module Keyword Hits\n\n")
        f.write("| Module | Item Hits | Years |\n")
        f.write("|---|---:|---|\n")
        for label, qs in sorted(module_hits.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            ys = ",".join(sorted({q.year for q in qs}))
            f.write(f"| {label} | {len(qs)} | {ys} |\n")

        f.write("\n## Topic Keyword Hits\n\n")
        f.write("| Topic | Item Hits | Years |\n")
        f.write("|---|---:|---|\n")
        for label, qs in sorted(topic_hits.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            ys = ",".join(sorted({q.year for q in qs}))
            f.write(f"| {label} | {len(qs)} | {ys} |\n")

        f.write("\n## High-Frequency Anchor Hits\n\n")
        f.write("| Anchor | Item Hits | Years | Example Question IDs |\n")
        f.write("|---|---:|---|---|\n")
        for label, qs in sorted(anchor_hits.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            ys = ",".join(sorted({q.year for q in qs}))
            ids = []
            for q in qs[:12]:
                ids.append(f"{q.year}:L{q.start_line}")
            f.write(f"| {label} | {len(qs)} | {ys} | {', '.join(ids)} |\n")

        f.write("\n## How To Verify An Exact Claim\n\n")
        f.write("1. Search `true-question-index.tsv` by anchor/topic term.\n")
        f.write("2. Open the source Markdown at `source_line_start` and read the full question wording.\n")
        f.write("3. State exact years only after the wording is found in the index/source. Otherwise say `根据索引关键词初筛`.\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()

    questions = parse_questions(args.source)
    index_path = args.out_dir / "true-question-index.tsv"
    stats_path = args.out_dir / "true-question-statistics.md"
    write_index(questions, index_path)
    write_stats(questions, args.source, index_path, stats_path)
    print(f"Extracted {len(questions)} questions")
    print(index_path)
    print(stats_path)


if __name__ == "__main__":
    main()
