#!/bin/bash

for maf_file in /data/wangshichun/reference/scer_spar/*.maf
do
    base_name=$(basename "$maf_file" .maf)
    output_wig="${base_name}.wig"
    nohup phyloP --method LRT --mode CONACC --msa-format MAF --wig-scores --base-by-base "sacCer3.7way.tree.mod" "$maf_file" > "$output_wig" &

done 
