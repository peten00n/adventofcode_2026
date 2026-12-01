#!/bin/bash

## expect the input file in arg1, this is not a fully featured validation!: 

if ! [[ -f "$1" ]]; then
    echo "$1 doesn't look like a file.."
    exit 1
fi

# honestly, not going to validate everything here, the time/value tradeoff isn't worth it

inputvalues=$( cat $1 )

results=( $( echo "${inputvalues}"  | sort -n | uniq -c | sort -nr | head -3 | awk -F ' ' '{ print $2}' ) )

a=${results[0]}
b=${results[1]}
c=${results[2]}

product=$(($a*$b*$c))
echo "your first result = ${product}"
