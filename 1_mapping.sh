#!/bin/bash

ref=/data/wangshichun/reference/S288C_reference_genome_R64-3-1_20210421/R64-3-1.fasta
list=/data/wangshichun/environments/constant12/env_anc/env_anc.list
path=/data/chenpp/environments/constant12/env_anc
cd env_anc
while read -r line; do
    header="$line"
    cd $header
    a=1
    for file in $path/$header/*.gz; do
        gunzip -c "$file" | fastx_trimmer -Q33 -f 5 -l 145 -z -o "${a}.trimmed.gz"
        a=$(($a+1))
        echo "$a"
    done
    bwa mem -t 10 -R '@RG\tID:foo\tPL:Illumina\tSM:example' $ref *.gz > ${header}_sample.sam
    rm *.gz
    samtools view -bS ${header}_sample.sam -o ${header}_sample.bam
    rm ${header}_sample.sam
    samtools sort -@ 5 ${header}_sample.bam > ${header}.sort.bam
    rm ${header}_sample.bam
    picard MarkDuplicates -I ${header}.sort.bam -O ${header}_markdup.bam -METRICS_FILE ${header}_markdup.bwa.txt -REMOVE_DUPLICATES true -VALIDATION_STRINGENCY LENIENT -CREATE_INDEX true -ASSUME_SORTED true
    rm ${header}.bam
    samtools view -@ 1 -b -h -f 3 -F 4 -F 8 -F 256 -F 1024 -F 2048 -F 0x100 -q 30 ${header}_markdup.bam > ${header}_filter.bam
    samtools view -h ${header}_filter.bam > ${header}_filter.sam
    awk '
                BEGIN { OFS = "\\t"; }
                NR <= 25 { print; next; }
                {n = split($NF, xa, ":");
                    if (xa[3] < 50) {print;}
                }
            ' ${header}_filter.sam > ${header}_filterXS.sam
   rm ${header}_filter.bam
    samtools view -@ 10 -bS -h ${header}_filterXS.sam > ${header}_filterXS.bam
   rm ${header}_filterXS.sam
    samtools index ${header}_filterXS.bam
    gatk HaplotypeCaller \
        -R $ref -I ${header}_filterXS.bam \
        -O ${header}.vcf
    rm ${header}_markdup.bam
    rm ${header}_markdup.bam.mat
    rm ${header}_markdup.bam.bai
    echo "$header done"
    cd ..
done < $list