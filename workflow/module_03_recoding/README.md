# Module 03: Genetic Recoding

Output: results/codon_recode_table.csv

Key differences from Universal Code:
- UGA: Stop -> Trp (W), reassigned to mitochondrial Trp-tRNA
- AUA: Ile -> Met (M), recognized by modified Met-tRNA
- AGA/AGG: Arg -> Stop, loss of mitochondrial Arg-tRNA
- UAG/UAA retained as Stop

Impact:
- Nuclear cytosolic translation of mitochondrial genes fails
- Requires mitochondria-specific translation (22 tRNAs only)
- Evidence of mitochondrial-nuclear co-evolution

Method: In silico translation comparison, codon usage analysis in src/03_rna_logic.py

Conclusion: Genetic code variation prevents functional transfer to nucleus.