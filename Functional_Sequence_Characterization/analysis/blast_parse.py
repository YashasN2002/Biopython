from Bio.Blast import NCBIXML


with open ("blast_result.xml") as y:
    blast_record = NCBIXML.read(y) 


print(len(blast_record.alignments))

print("Query:",blast_record.query)
for alignment in blast_record.alignments[:10]:
    for hsp in alignment.hsps:
        print("\nProtein:", alignment.title)
        print("Length:", alignment.length)
        print("E-Value:", hsp.expect)
        print("Identity:", hsp.identities, "/", hsp.align_length)
        print("Score:", hsp.score)
        print("Query range:", hsp.query_start, "-", hsp.query_end)
        print("Subject range:", hsp.sbjct_start, "-", hsp.sbjct_end)

