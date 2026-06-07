# SYSU 338 Exam Design

Use this file when generating questions, analyzing true-question style, or training answers.

## Core Orientation

SYSU 338-style biochemistry training should prioritize:

- Definitions that can be turned into judgment traps.
- Enzyme names, cofactors, compartments, irreversible steps, and regulatory points.
- Cross-pathway integration: 糖代谢, 脂质代谢, 氨基酸代谢, 核苷酸代谢, 生物氧化.
- Metabolic-network reasoning: carbon skeleton flow, nitrogen flow, energy/redox state, compartment, allosteric/covalent/hormonal regulation, and fed/fasting/starvation/diabetes/exercise state switches.
- Molecular structure -> function logic for proteins, enzymes, nucleic acids, membranes, vitamins/coenzymes.
- Physiological states: fed, fasting, starvation, diabetes, exercise.
- Experimental and calculation competence, especially enzyme kinetics and pathway inference.

## Question Types

### Choice Questions

Design choices to separate close concepts:

- substrate vs product
- enzyme vs coenzyme
- rate-limiting enzyme vs pathway enzyme
- cytosol vs mitochondrion
- de novo vs salvage synthesis
- allosteric regulation vs covalent modification
- thermodynamic irreversibility vs physiological regulation

### Judgment Questions

Make traps by changing one precise feature:

- replace "direct donor" with "indirect donor"
- swap ATP/GTP, NADH/NADPH, FAD/FMN
- replace enzyme with adjacent enzyme
- change compartment
- invert fasting/fed regulation
- confuse precursor, intermediate, and final product

When grading, require the user to explain why false statements are false.

### Short Answers

Ask for:

- pathway overview with rate-limiting step
- mechanism of regulation
- comparison of two pathways
- biochemical basis of a disease or drug
- structural basis of function
- experiment/data interpretation

Scoring should be point-based, not prose-based.

### Discussion Questions

Good discussion prompts force integration:

- Why are glycolysis and gluconeogenesis reciprocally regulated?
- How does the ACC-malonyl-CoA-CPT-I axis connect fatty acid synthesis and oxidation?
- Why can odd-chain fatty acids contribute to gluconeogenesis but even-chain fatty acids cannot net produce glucose in animals?
- How do ATP, AMP, citrate, acetyl-CoA, NADH, and insulin/glucagon coordinate metabolic state?
- How do PRPP, IMP, AMP/GMP, UTP, and dTMP link nucleotide synthesis to one-carbon metabolism?

### Metabolic Network Questions

Use these when training metabolism or repairing mistakes. A good network question asks the student to predict one of:

- which metabolite accumulates or drops after enzyme/cofactor inhibition
- how fed, fasting, starvation, diabetes, or exercise changes pathway direction
- how ATP/GTP, NADH/FADH2, NADPH, SAM, FH4, or PRPP constrains the pathway
- how one pathway interface affects another, for example citrate, acetyl-CoA, OAA, alpha-KG, malonyl-CoA, carbamoyl phosphate, IMP, or dTMP
- what compartment boundary prevents or enables the pathway

Do not let a metabolism drill be only "recite the steps" unless the current weak point is exact recall.

## Answer Skeleton

For exam answers, use this compact structure:

1. Definition or pathway identity.
2. Location and key enzyme/cofactor.
3. Main reaction direction and products.
4. Regulation or physiological meaning.
5. One contrast/trap if relevant.

For metabolic answers, insert a network sentence before the contrast:

```text
放回代谢网络看，它连接……的碳流/氮流，消耗或产生……，受……调控，在……状态下增强/减弱。
```

Example structure:

```text
本题核心是……。
其关键步骤/限速酶为……，位于……。
机制上……，因此……。
生理意义是……。
容易混淆的是……。
```

## Verification Rules

- If asked for "历年真题怎么考", search `true-question-index.tsv`, `true-question-statistics.md`, the true-question PDFs, or extracted notes first.
- If exact original wording cannot be extracted reliably, say that OCR/page inspection is needed.
- If generating simulated questions, label them as "仿中大338风格", not as true questions.
- Do not state precise recurrence counts unless verified in the current task. Keyword statistics are retrieval aids, not final evidence.
