from Bio import SeqIO
from Bio.Data import CodonTable
from collections import Counter

record = SeqIO.read("data/NC_012920.1.gb", "genbank")

universal = CodonTable.unambiguous_dna_by_name["Standard"]
mito = CodonTable.unambiguous_dna_by_name["Vertebrate Mitochondrial"]
print(f"Universal stops: {universal.stop_codons}")
print(f"Mito stops: {mito.stop_codons}")
print(f"TGA in universal: {universal.forward_table.get('TGA', 'Stop')}")
print(f"TGA in mito: {mito.forward_table.get('TGA', 'Stop')}")

codons = Counter()
cds_list = [f for f in record.features if f.type == "CDS"]
for feat in cds_list:
    cds_seq = str(feat.extract(record.seq)).upper()
    for i in range(0, len(cds_seq) - 2, 3):
        codons[cds_seq[i:i+3]] += 1

print(f"\nCDS genes counted: {len(cds_list)}")
print(f"In-frame TGA codons in CDS: {codons['TGA']}")
print(f"In-frame AGA codons in CDS: {codons['AGA']}")
print(f"In-frame AGG codons in CDS: {codons['AGG']}")
print(f"In-frame TAA codons in CDS: {codons['TAA']}")
print(f"In-frame TAG codons in CDS: {codons['TAG']}")

trnas = [f for f in record.features if f.type == "tRNA"]
print(f"\ntRNAs found: {len(trnas)}")
for t in trnas:
    name = t.qualifiers.get("gene", [""])[0]
    print(f"{name}: {int(t.location.start)}-{int(t.location.end)}")

print("\ntRNA punctuation: long polycistronic RNA is cut at tRNAs")
