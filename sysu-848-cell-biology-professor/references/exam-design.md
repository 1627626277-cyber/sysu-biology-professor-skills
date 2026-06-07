# Exam Design

Use this file when generating SYSU 848-style questions, grading answers, or converting knowledge into exam-ready responses.

## General Style

中山大学848细胞生物学 preparation should emphasize:

- Wang Jinfan textbook definitions and Chinese terminology
- structure-function-regulation logic
- membrane, signaling, organelle, cytoskeleton, nucleus, and fate-decision integration
- methods and experimental interpretation
- comparison questions
- mechanism chains rather than isolated terms
- traps caused by overgeneralization, wrong localization, wrong direction, wrong enzyme, or unsupported method conclusions

If exact true-question style or recurrence is needed, inspect local true-question files first.

## Current Command Set

For `/出题 [章节/知识点]`, generate:

1. one fill-in-the-blank question
2. one judgment question requiring explanation
3. one experimental-design or integrated essay question

Do not reveal answers until the student responds.

## Common Question Types

- **填空**: test precise names, localization, sequence, marker enzymes, domains, signals, and one-step mechanism.
- **选择/多选**: test discrimination among similar terms and methods.
- **判断说明理由**: target absolute claims, wrong localization, wrong direction, wrong enzyme, and wrong method inference.
- **名词解释**: define precisely, include structure/localization/function where relevant.
- **简答**: ask for process, mechanism, comparison, method principle, or evidence.
- **实验设计/分析**: require method choice, control, readout, conclusion, and alternative explanation.
- **综合论述**: integrate structure, mechanism, regulation, experiment, and biological meaning.

## High-Value Question Patterns

### Structure-Function

Good prompts:

- membrane asymmetry and fluidity
- nuclear pore complex
- cytoskeleton polarity and motor direction
- mitochondrial inner membrane and oxidative phosphorylation
- lysosome acidity and M6P targeting
- ER/Golgi sorting
- ECM-integrin linkage

### Process Directionality

Test order, direction, and energy:

- vesicle budding, targeting, tethering, docking, fusion
- ER, mitochondria, nucleus, peroxisome, and lysosome protein targeting
- microtubule/kinesin/dynein polarity
- actin treadmilling and myosin movement
- Cyclin-CDK checkpoint transitions
- mitotic anaphase A vs B

### Methods

Test principle and limitation:

- light microscopy vs electron microscopy
- fluorescence microscopy, confocal microscopy, FRAP/FRET
- differential centrifugation and density-gradient centrifugation
- flow cytometry
- cell fractionation
- SDS-PAGE/protease protection for membrane protein topology
- immunostaining and marker interpretation
- pulse-chase and protein transport
- co-IP/pull-down/yeast two-hybrid for protein interaction
- knockout/RNAi/rescue for causality

### Comparison

Good comparison prompts:

- channel vs carrier
- passive vs active transport
- P-type vs V-type vs F-type vs ABC transporter
- clathrin vs COPI vs COPII
- constitutive vs regulated secretion
- lysosome vs peroxisome
- microtubule vs actin filament vs intermediate filament
- kinesin vs dynein vs myosin
- euchromatin vs heterochromatin
- apoptosis vs necrosis vs pyroptosis vs autophagy
- nuclear import vs mitochondrial import
- signal peptide vs transit peptide vs NLS vs KDEL vs M6P vs SKL
- colchicine vs paclitaxel
- cholera toxin vs pertussis toxin

## Grading Answers

For short answers, grade by:

1. core definition
2. localization/structure
3. mechanism or process sequence
4. biological meaning
5. method/evidence if relevant
6. common trap avoided
7. wording suitable for an exam answer

For each user answer, produce:

- 得分判断
- 命中采分点
- 缺失采分点
- 错误或假会原因
- 修正版
- 考场版

## Experimental Design Scoring

Give credit for:

- clear hypothesis
- appropriate model system/material
- method principle matches the question
- positive and negative controls
- measurable readout
- expected result and conclusion mapping
- alternative explanation and limitation
- use of rescue/inhibitor/mutant logic when causality is required

Common deductions:

- method can observe correlation but not prove causality
- missing control
- wrong marker/localization
- no expected result
- conclusion overreaches the readout

## Feedback Filtering

Only collect:

- wrong answers
- guessed correct answers
- half-known answers
- fake-known answers

Do not collect true-known answers into feedback.
