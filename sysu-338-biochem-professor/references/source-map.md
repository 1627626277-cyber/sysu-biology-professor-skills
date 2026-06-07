# Source Map

Use this file when the user asks to combine the reference textbooks and SYSU 338 true questions.

## Primary Textbook Sources

Use the current Obsidian vault cleaned Markdown first. PDF files are fallbacks for page/visual verification.

1. Zhu Shenggeng main source:
   - Primary cleaned Markdown:
     - `C:\Users\jz\Documents\Obsidian Vault\01_朱圣庚生物化学第4版\朱圣庚生物化学第4版_上册_清洗版.md`
     - `C:\Users\jz\Documents\Obsidian Vault\01_朱圣庚生物化学第4版\朱圣庚生物化学第4版_下册_清洗版.md`
     - `C:\Users\jz\Documents\Obsidian Vault\六本教材清洗MD\01_朱圣庚生物化学第4版\朱圣庚生物化学第4版_上册_清洗版.md`
     - `C:\Users\jz\Documents\Obsidian Vault\六本教材清洗MD\01_朱圣庚生物化学第4版\朱圣庚生物化学第4版_下册_清洗版.md`
   - PDF fallback:
     - `C:\Users\jz\Documents\Obsidian Vault\.朱圣庚《生物化学》（第4版）（上册） - 副本.pdf`
     - `C:\Users\jz\Documents\Obsidian Vault\.朱圣庚《生物化学》（第4版）（下册）.pdf`
   - Role: chapter framework, terminology, answer backbone, Chinese textbook framing.

2. Lehninger / L version:
   - Primary cleaned Markdown:
     - `C:\Users\jz\Documents\Obsidian Vault\02_Lehninger_Principles_of_Biochemistry\Lehninger_Principles_of_Biochemistry_清洗版.md`
     - `C:\Users\jz\Documents\Obsidian Vault\六本教材清洗MD\02_Lehninger_Principles_of_Biochemistry\Lehninger_Principles_of_Biochemistry_清洗版.md`
   - PDF fallback:
     - `C:\Users\jz\Documents\Obsidian Vault\Biochemistry..pdf`
   - Role: thermodynamics, mechanism depth, enzyme logic, clinical/frontier examples, English terminology.
   - If exact edition or page citation matters, verify from the PDF before citing.

3. Yang Rongwu supplement:
   - Primary cleaned Markdown:
     - `C:\Users\jz\Documents\Obsidian Vault\03_杨荣武生物化学原理第4版\杨荣武生物化学原理第4版_清洗版.md`
     - `C:\Users\jz\Documents\Obsidian Vault\六本教材清洗MD\03_杨荣武生物化学原理第4版\杨荣武生物化学原理第4版_清洗版.md`
   - PDF fallback:
     - `C:\Users\jz\Documents\Obsidian Vault\杨荣武生物化学原理（第四版）.pdf`
   - Role: Chinese mechanistic supplement, derivations, detailed pathway explanation, figure-style reasoning.

## SYSU 338 True Questions

Main folder:

`C:\Users\jz\Documents\Obsidian Vault\1、中山大学338生物化学真题+答案`

Cleaned all-year Markdown supplied for the current re-statistics pass:

- `C:\Users\jz\Desktop\1999-2025年中山大学338生物化学历年真题_清洗版.md`

Generated skill references from that cleaned Markdown:

- `references\true-question-index.tsv`: every extracted question item with year, type, source line, tags, and full text.
- `references\true-question-statistics.md`: generated counts by year/type/module/topic/anchor.
- `scripts\analyze_true_questions.py`: rerun when the cleaned Markdown changes.

Important files include:

- `1999~2025年中山大学338生物化学历年真题.pdf`
- `2025年中山大学338生物化学真题考生回忆版.pdf`
- `2026年中山大学338生物化学真题考生回忆版（部分题目缺失）.pdf`
- Yearly reference-answer PDFs from 1999 to 2024.
- Split PDFs under `1999~2025年中山大学338生物化学历年真题\`.

Rules:

- Use true-question files when asked for exact years, original wording, frequency, or trend.
- Use `true-question-statistics.md` as the default trend/frequency map for module/topic/anchor priority, then `true-question-index.tsv` for exact item verification.
- For teaching from textbooks, prefer the current vault cleaned Markdown over PDFs because it is searchable and matches the user's active study folder.
- If OCR/text extraction is poor, say so and use page screenshots or manual inspection when needed.
- Never invent exact recurrence counts. Mark unverified pattern statements as "根据题型倾向推断".
