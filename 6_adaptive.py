import random
from collections import defaultdict
bed="/data/wangshichun/environments/filter/orf_annotation.txt"
test_times=10000
with open(bed,'r')as file:
    bed_lines=file.readlines()
def simulation(integer):    
    count=defaultdict(int)
    seen_genes=set()
    for i in range(integer):
        random_line=random.choice(bed_lines)
        ref_parts=random_line.split('\t')        
        ref_genes=ref_parts[3].rstrip('\n').split('/')
        for ref_gene in ref_genes:
            if ref_gene not in seen_genes:
                count[ref_gene] += 1
                seen_genes.add(ref_gene)
    return count
def pvalue(mutation_number,test_dict):
    result=[]
    check_gene=defaultdict(int)
    for i in range(test_times):
        combined_sample=defaultdict(int)
        for name,number in mutation_number.items():
            sample=simulation(number)
            for gene,count in sample.items():
                combined_sample[gene]+=count
        for key,value in test_dict.items():
            if combined_sample[key]>=value:
                check_gene[key]+=1
    for gene_name,frequency in test_dict.items():
        p_num=float(check_gene[gene_name] / test_times)
        result.append(f"{gene_name}\t{frequency}\t{p_num}")
    return result

input_list = "constant12.txt"
gene_mutation = "gene_mutation.txt"
output_file="adaptation.txt"

env_data = defaultdict(list)

with open(input_list, 'r') as list_file:
    environments = [line.strip() for line in list_file]

with open(gene_mutation, 'r') as mutation_file:
    next(mutation_file)  
    for line in mutation_file:
        parts = line.strip().split('\t')
        env_name = parts[1]
        if env_name in environments:
            env_data[env_name].append(line)
with open (output_file,'w')as outfile:
    outfile.write("env\tgene\tfrequency\tpvalue\tFDR\tadaptive\n")
    for env, lines in env_data.items():
        combined_data = defaultdict(list)
        seen_genes = defaultdict(set)  
        mutation_data=defaultdict(int)
        for line in lines:
            env_parts = line.strip().split('\t')
            sample_name = env_parts[0]
            gene_info = env_parts[10]
            gene_names = gene_info.rstrip('\n').split('_')            
            for gene_name in gene_names:
                mutation_data[sample_name]+=1
                if gene_name not in seen_genes[sample_name]: 
                    combined_data[sample_name].append(gene_name)
                    seen_genes[sample_name].add(gene_name) 
        count_data = defaultdict(int)
        for key, values in combined_data.items():   
            for value in values:
                count_data[value]+=1

        results=pvalue(mutation_data,count_data)
        p_values={}
        for result in results:
            info=result.split('\t')
            gene=f"{info[0]}\t{info[1]}"
            p=float(info[2])
            p_values[gene]=p
        for gene_info, origin_p in p_values.items():
            outfile.write(f"{env}\t{gene_info}\t{origin_p}\n")
