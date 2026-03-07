#!/bin/sh

#changing_80g_9
rm constant_ratio.txt

list="env_316 env_102 env_264 env_134 env_198 env_78 env_98 env_173 env_3 env_44"

for item in $list; do
   awk -v val="$item" '
       $5=="changing_80g_9" && $4==val {
           if ($16 == "noncoding") { non++ } else { cod++ }
       }
       END {print val "\t" cod/non}' /data/wangshichun/environments/changing/4_mutations_all.txt >> constant_ratio.txt
done

#changing_80g_8
rm constant_ratio.txt
while read line; do
   awk -v val="$line" '
       $4==val {
           if ($16 == "noncoding") { non++ } else { cod++ }
       }
       END {print val"\t"cod"\t"non"\t"cod/non}' /data/wangshichun/environments/changing/4_mutations_all.txt >> constant_ratio.txt
done < "constant.list"

rm -f constant_ratio_lof.txt

while read line; do
    awk -v val="$line" '
        $4==val {

            if ($13 == "S" || $13 == "N" || \
                $13 == "Non" || \
                $13 == "Frame_conserving_indels" || \
                $13 == "Frame_shifting_indels") {

                s++

                if ($13=="Non" || $13=="Frame_shifting_indels") {
                    lof++
                }
            }
        }

        END {
            print val"\t"lof"\t"s"\t"(s?lof/s:0)
        }
    ' /data/wangshichun/environments/changing/4_mutations_all.txt \
    >> constant_ratio_lof.txt

done < constant.list
