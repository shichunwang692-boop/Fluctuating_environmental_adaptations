#!/bin/bash
#SBATCH --job-name=test_prot
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --partition=gpu4
#SBATCH --cpus-per-task=4 
#SBATCH --gres=gpu:1
#SBATCH -o testprot2.o
#SBATCH -e testprot2.e 

### load conda env ###
#conda activate prot
### run python ###

date
input="/share/home/zhanglab/user/wangshichun/yeast/protein/score/test.fasta"

basename=$(basename "$input")
filename="${basename%.*}"
output="${filename}.csv"

python3 /share/home/zhanglab/user/wangshichun/yeast/protein/score/esm-variants-main/esm_score_missense_mutations.py \
--input-fasta-file ${input} \
--output-csv-file ${output} --model-path ~/.cache/torch/hub/checkpoints/esm1b_t33_650M_UR50S.pt

date