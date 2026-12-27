# Module 02: Origin of Replication

Method: GC-skew analysis (G-C)/(G+C) in 500bp sliding windows
Output: figures/gc_skew_origin.png

Findings:
- OH origin: ~14,000 bp peak in D-loop/control region (1.1 kb)
- OL origin: ~5,800 bp in WANCY tRNA cluster
- Heavy strand G-rich, Light strand C-rich (asymmetric skew)

Mechanism: Asynchronous strand-displacement replication. Leading strand synthesis initiates at OH, displaces H-strand. Lagging strand starts at OL when exposed as single-stranded.

Conclusion: Replication initiates in D-loop, strand asymmetry drives nucleotide bias.