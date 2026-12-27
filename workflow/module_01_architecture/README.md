# Module 01: Genome Architecture

Input: data/mito.fasta (NC_012920.1)
Output: results/gene_table.csv, figures/circular_map.png

Architecture:
- Length: 16,569 bp circular, no introns
- 37 genes (13 CDS, 22 tRNA, 2 rRNA)
- Coding density: 92.7%, overlapping reading frames
- N at 3107: rCRS reference ambiguity (historical artifact)

Method: Custom GenBank parser in pure Python. Extracted locus coordinates, strand orientation, biotype classification. Generated circular map via polar coordinate transformation.

Conclusion: Highly compact genome demonstrating evolutionary pressure to minimize size, polycistronic organization.