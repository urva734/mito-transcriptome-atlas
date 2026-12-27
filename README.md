# 🧬 Human Mitochondrial Genome Atlas

A Python pipeline that annotates the human mitochondrial genome, from genome architecture to a disease variant.

**Approach:** Outputs were checked against the NCBI reference sequence NC_012920.1 for length, gene count, and coding density before reporting.

## ✅ Reference
**NCBI Reference: NC_012920.1** — Length 16,569 bp | 37 genes | 92.7% coding

## 👤 Author
**Urva Sohail**

## ✨ Modules
Five modules, implemented in four scripts. `03_rna_logic.py` covers both Module 03 and Module 04.

- **Module 01**: Genome architecture — `src/01_parse.py`
- **Module 02**: Circular map and GC-skew — `src/02_visualize.py`
- **Module 03**: Mitochondrial genetic code — `src/03_rna_logic.py`
- **Module 04**: tRNA punctuation — `src/03_rna_logic.py`
- **Module 05**: MELAS variant m.3243A>G — `src/04_structure.py`

Module notes are in `workflow/module_01` to `module_05`.

## 💻 Technologies Used
- **Python 3+**
- **Biopython**: GenBank parsing and codon tables
- **pandas**: Gene table
- **numpy + matplotlib**: GC-skew windows and plots
- **pathlib**: File handling

## 🚀 How to Run
1. Clone repo `git clone https://github.com/urva734/mito-transcriptome-atlas.git`
2. Install deps `pip install -r requirements.txt`
3. Run:
```
python src/01_parse.py
python src/02_visualize.py
python src/03_rna_logic.py
python src/04_structure.py
```

## 📥 Sample Input
**Input:** `data/NC_012920.1.gb`, human mitochondrial reference sequence, 16,569 bp
**Also included:** `data/mito.fasta`, same reference in FASTA format

## 📥 Sample Output

**Module 01:**
```
Length: 16569 bp
N at 3107: N (validation)
Coding %: 92.7% via set() coverage
Genes: 37 (13 CDS + 22 tRNA + 2 rRNA)
```
**Module 02:**
```
GC-skew minimum window ~ 14000 bp
Saved -> figures/circular_map.png
Saved -> figures/gc_skew_origin.png
```
**Module 03:**
```
Universal stops: ['TAA', 'TAG', 'TGA']
Mito stops: ['TAA', 'TAG', 'AGA', 'AGG']
TGA in universal: Stop
TGA in mito: W
CDS genes counted: 13
In-frame TGA codons in CDS: 93
In-frame AGA codons in CDS: 1
In-frame AGG codons in CDS: 1
tRNAs found: 22
The 93 in-frame TGA codons would be stops under the universal code but code for tryptophan in mitochondria. 
Codons were counted only inside CDS features and only in frame.
```
**Module 04:**
```
tRNAs found: 22
TRNF: 576-647
TRNV: 1601-1670
TRNL1: 3229-3304
tRNAs sit between CDS and rRNA genes, which is the arrangement the tRNA punctuation model predicts.
```
**Module 05:**
```
TRNL1 (MT-TL1) WT: 3230-3304 len 75
m.3243A>G: genome pos 3243 base A -> G
Position in tRNA (1-based): 14
GC% WT 38.7 -> MUT 40.0
Saved -> results/melas_mutation.txt
m.3243A>G lies in the D-loop of tRNA-Leu(UUR). GC% alone does not prove destabilization; 
the variant is known to affect tRNA structure and processing.
```
## 📊 Figures

### figures/circular_map.png
Circular map of NC_012920.1. Green = CDS, orange = tRNA, blue = rRNA. The gap near 0 degrees is the non-coding D-loop.

![Circular Map](figures/circular_map.png)

### figures/gc_skew_origin.png
GC-skew, (G-C)/(G+C), in 500 bp windows. The dashed line marks the minimum window near 14000 bp.

![GC Skew](figures/gc_skew_origin.png)

## 📁 Files
```
src/01_parse.py - GenBank parsing, gene table, coding density
src/02_visualize.py - Circular map and GC-skew plot
src/03_rna_logic.py - Mitochondrial code, in-frame codon counts, tRNA positions
src/04_structure.py - MELAS m.3243A>G mapping
figures/circular_map.png - Circular genome map
figures/gc_skew_origin.png - GC-skew plot
results/gene_table.csv - 37 genes with coordinates
results/melas_mutation.txt - Wild type and mutant tRNA sequence
workflow/module_01 to 05 - Module notes
```
## 📊 Result Summary
- Length: 16569 bp
- Genes: 37 (13 CDS, 22 tRNA, 2 rRNA)
- Coding density: 92.7%
- In-frame TGA codons in CDS: 93, coding for Trp in mitochondria
- MELAS m.3243A>G mapped to position 14 of TRNL1

## 🔮 Future Improvements
- [ ] Add gene labels to the circular map
- [ ] Add AT-skew analysis
- [ ] Add more disease variants (LHON, MERRF)
- [ ] Add tRNA secondary structure prediction
