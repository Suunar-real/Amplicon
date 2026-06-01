import csv
with open('manifest_v2.tsv', 'w', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['sample-id', 'forward-absolute-filepath', 'reverse-absolute-filepath'])
    w.writerow(['Sample1', '/home/suunar/projects/Helloworld/MetagenomeProj2/Raw/SRR31788807_R1.fastq.gz', '/home/suunar/projects/Helloworld/MetagenomeProj2/Raw/SRR31788807_R2.fastq.gz'])