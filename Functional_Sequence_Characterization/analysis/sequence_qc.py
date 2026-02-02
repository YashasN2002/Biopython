from Bio import SeqIO
from collections import Counter

record = SeqIO.read("hypothetical_protein.fasta", "fasta")
sequence = record.seq

length = len(sequence)
aa_counts = Counter(sequence)

print(f"Sequence ID: {record.id}")
print(f"Sequence Length: {length}")

print("\nAmino Acid Composition:")
for aa, count in aa_counts.items():
    print(f"{aa}: {count}")
