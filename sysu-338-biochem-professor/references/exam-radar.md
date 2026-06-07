# SYSU 338 Exam Radar

Use this file when prioritizing review, building high-yield drills, forecasting risk areas, or turning true-question patterns into practice.

## Verification First

Do not present the old frequency table or remembered years as fact. Use:

- `true-question-statistics.md` for generated item-level counts and anchor hits.
- `true-question-index.tsv` for every extracted question item with year, type, source lines, tags, and full question text.
- `scripts/analyze_true_questions.py` to regenerate both files from the cleaned Markdown source.

When stating exact years, verify the item text in `true-question-index.tsv` and, if useful, open the source Markdown at `source_line_start`.

Allowed wording:

- Verified: `在索引中检到：2005/2018/2019...`
- Not fully verified: `根据索引关键词初筛，这一类题反复出现，但需回看原题确认精确年份。`

## How To Search The Index

Prefer `rg` or structured TSV filtering.

Examples:

```powershell
rg -n "HMG|胆固醇|还原酶" "C:\Users\jz\.codex\skills\sysu-338-biochem-professor\references\true-question-index.tsv"
rg -n "ACC|乙酰.?CoA.?羧化酶|脂肪酸.*限速" "C:\Users\jz\.codex\skills\sysu-338-biochem-professor\references\true-question-index.tsv"
rg -n "PRPP|5-磷酸核糖|嘌呤|嘧啶" "C:\Users\jz\.codex\skills\sysu-338-biochem-professor\references\true-question-index.tsv"
```

## High-Yield Anchor Families

Use these as retrieval anchors, then verify in the generated statistics/index:

- SAM / active methyl donor / one-carbon metabolism
- HMG-CoA reductase / cholesterol synthesis / statins
- tRNA 3' end / CCA / terminal adenosine
- acetyl-CoA carboxylase (ACC) / biotin / malonyl-CoA / citrate / palmitoyl-CoA
- protein UV absorption at 280 nm: Trp, Tyr, Phe
- irreversible glycolysis steps and gluconeogenesis bypasses
- urea cycle: two nitrogen sources
- IMP branching to AMP/GMP and ATP/GTP cross-use
- PRPP in purine, pyrimidine, salvage, and amino acid pathways
- THF/FH4 one-carbon units and dTMP synthesis
- purine degradation, uric acid, gout, xanthine oxidase
- glutathione (GSH), gamma peptide bond, redox protection
- oxidative phosphorylation, uncouplers, ATP synthase, Q cycle
- protein purification: salting out, dialysis, ion exchange, affinity, gel filtration, SDS-PAGE, isoelectric focusing

## Metabolic Network Anchors

Use these whenever teaching or drilling metabolism. They are the scaffold that prevents isolated memorization:

- **Carbon flow hubs**: glucose-6-P, pyruvate, acetyl-CoA, citrate, oxaloacetate, alpha-ketoglutarate, succinyl-CoA, glycerol-3-P, malonyl-CoA.
- **Nitrogen flow hubs**: glutamate, glutamine, alanine, aspartate, carbamoyl phosphate, urea-cycle intermediates.
- **Energy/redox hubs**: ATP/GTP, NADH/FADH2, NADPH, CoA, SAM, FH4/THF.
- **Nucleotide interfaces**: PRPP, IMP, AMP/GMP, UMP/UTP/CTP, dUMP/dTMP.
- **State switches**: insulin vs glucagon/epinephrine, AMP/ATP, NADH/NAD+, citrate, acetyl-CoA, malonyl-CoA.
- **Compartment gates**: mitochondrial matrix, cytosol, ER, peroxisome; pyruvate/acetyl-CoA/citrate/malate shuttles where relevant.

When a topic touches one of these hubs, ask at least one question that changes a state, blocks a step, or follows metabolite flow.

## Blind-Spot Radar

Treat these as high-risk review candidates, not verified "never tested" claims unless checked against the index.

- **Immune recognition**: antibody structure, Fab/Fc, antigen-antibody specificity, complement, monoclonal antibody logic.
- **Lipoprotein metabolism**: chylomicron, VLDL -> IDL -> LDL, HDL reverse cholesterol transport, LDL receptor, atherosclerosis.
- **Photosynthesis dark reaction**: Calvin cycle ATP/NADPH accounting, C3/C4 contrast.
- **DNA repair comparison**: BER, NER, MMR, direct repair; connect to Nobel-prize style prompts.
- **Signal transduction beyond GPCR**: RTK -> RAS -> MAPK; Gs/Gi; small GTPases such as RAC1.
- **Post-translational modification**: N-linked vs O-linked glycosylation, phosphorylation, ubiquitination.
- **Muscle contraction**: actin, myosin, tropomyosin, troponin, Ca2+, ATP and rigor.

## Short-Answer Framework Drawer

### Protein Separation And Purification

Use when asked to design or compare purification methods.

Answer skeleton:

1. Crude extraction and centrifugation: remove cells/debris.
2. Ammonium sulfate precipitation: solubility difference.
3. Dialysis or desalting: remove salts/small molecules.
4. Ion exchange chromatography: net charge/pI.
5. Affinity chromatography: specific ligand binding; usually highest purification power.
6. Gel filtration: molecular size; also buffer exchange.
7. SDS-PAGE/isoelectric focusing/activity assay: purity and identity checks.

Key scoring logic: total protein decreases, total activity usually decreases, specific activity and purification fold rise.

### Glycolysis And Gluconeogenesis Coordination

Use reciprocal regulation:

- AMP/ADP: activate PFK-1, inhibit FBPase-1.
- ATP/citrate: inhibit PFK-1, favor gluconeogenic/lipogenic state.
- F-2,6-BP: activates PFK-1 and inhibits FBPase-1.
- Insulin: fed state, glycolysis/glycogen/lipogenesis.
- Glucagon: fasting state, gluconeogenesis/glycogenolysis/lipolysis.

### DNA Repair Comparison

BER: small base damage -> DNA glycosylase -> AP site -> AP endonuclease -> polymerase -> ligase.

NER: bulky helix-distorting damage -> dual incision around lesion -> gap filling -> ligation.

MMR: replication mismatch -> wrong strand recognition -> excision -> resynthesis -> ligation.

Add direct repair or photoreactivation only if the question asks.

### Amino Acid And Nucleotide Metabolism Link

Core links:

- Purine N sources: N1 Asp; N3/N9 Gln; N7 Gly.
- Pyrimidine N sources: N1 Asp; N3 carbamoyl phosphate.
- THF one-carbon units contribute purine C2/C8 and dTMP methyl.
- PRPP provides ribose phosphate for purine, pyrimidine, salvage, and related pathways.
- Asp/Gln/Gly/one-carbon metabolism connect nitrogen metabolism to nucleotide synthesis.

### Lipid Metabolism State Switch

Fed state:

`insulin/citrate/ATP high -> ACC active -> malonyl-CoA high -> CPT-I inhibited -> beta-oxidation down -> fatty acid synthesis up`

Fasting state:

`glucagon/epinephrine/AMP high -> PKA/AMPK -> ACC phosphorylated inactive -> malonyl-CoA low -> CPT-I released -> beta-oxidation up -> ketogenesis may rise`

Trap: malonyl-CoA inhibits CPT-I; citrate activates ACC; palmitoyl-CoA inhibits ACC.

## Drill Design

Build drills from three layers:

1. **Exact recall**: names, numbers, cofactors, compartments.
2. **Judgment trap**: one-word substitution from a true or high-yield false statement.
3. **Network question**: pathway state, metabolite flow, regulation, clinical or experimental readout.

For user mistakes, generate the next drill only from wrong, guessed, half-known, and fake-known points.

For metabolism-heavy topics, never stop at layer 1. Include layer 2 or 3 so the student practices exam reasoning, not only memorization.
