import math
import sys
from collections import defaultdict  

def compare_numbers(str1, str2):
    list1 = [int(x) for x in str1.split('/')]
    list2 = [int(x) for x in str2.split('/')]
    total_diff=0
    for a in list1:
        for b in list2:
            if a!=b:
                total_diff+=1   
    return total_diff/4

location_file=sys.argv[1]
output_file=sys.argv[2]
index_list=defaultdict(list)
pivalue={}
location_list={}

with open(location_file, 'r') as ref:
    for line in ref:
        parts=line.strip().split('\t')
        if parts[0].split('_')[0]=="env":
            env_name=parts[0]
            chrom=parts[1]
            location=parts[2]
            ref_key=f"{chrom}\t{location}"
        chrom=parts[0]
        location=parts[1]
        ref_key=f"{chrom}\t{location}"
        
        if ref_key not in location_list:
            n_value=0
            mutations=parts[9:]
            index_list[ref_key]=[]
            for mutation in mutations:
                if mutation.split(':')[0].rstrip() != "./.":
                    index_list[ref_key].append(mutation.split(':')[0])
                    n_value += 1
            location_list[ref_key] = n_value
        else:
            continue 
for loc,n in location_list.items():
    combination = math.factorial(n) // (math.factorial(2) * math.factorial(n - 2)) 
    total=0
    for i in range(len(index_list[loc])):
        for j in range(i+1,len(index_list[loc])):
            total+=compare_numbers(index_list[loc][i], index_list[loc][j])
    pivalue[loc]=float(total/combination)
with open(output_file, 'w') as output:
    output.write("chrom\tlocation\tpi_value\n")
    for key, value in pivalue.items():
        output.write(f"{key}\t{value}\n")
