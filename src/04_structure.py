from Bio import SeqIO
from pathlib import Path

record = SeqIO.read("data/NC_012920.1.gb", "genbank")

found = False
for feat in record.features:
    if feat.type == "tRNA" and feat.qualifiers.get("gene", [""])[0] == "TRNL1":
        found = True
        start = int(feat.location.start)
        end = int(feat.location.end)
        seq = str(record.seq[start:end]).upper()
        print(f"TRNL1 (MT-TL1) WT: {start+1}-{end} len {len(seq)}")

        mut_pos_genome = 3242  # m.3243, 0-based
        mut_pos_trna = mut_pos_genome - start
        wt_base = str(record.seq[mut_pos_genome]).upper()
        print(f"m.3243A>G: genome pos {mut_pos_genome+1} base {wt_base} -> G")
        print(f"Position in tRNA (1-based): {mut_pos_trna+1}")

        gc_wt = (seq.count('G') + seq.count('C')) / len(seq) * 100
        seq_mut = seq[:mut_pos_trna] + "G" + seq[mut_pos_trna+1:]
        gc_mut = (seq_mut.count('G') + seq_mut.count('C')) / len(seq_mut) * 100
        print(f"GC% WT {gc_wt:.1f} -> MUT {gc_mut:.1f}")
        print("Note: GC% alone does not prove destabilization.")
        print("m.3243A>G lies in the D-loop and affects tRNA structure and processing.")

        Path("results").mkdir(exist_ok=True)
        with open("results/melas_mutation.txt", "w") as out:
            out.write(f"WT {seq}\nMUT {seq_mut}\nGC {gc_wt:.1f}->{gc_mut:.1f}\n")
        print("Saved -> results/melas_mutation.txt")
        break

if not found:
    print("TRNL1 not found. Check gene names in the GenBank file.")