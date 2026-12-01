#!/bin/bash

## expect the input file in arg1, and arg2 is [top|bottom] this is not a fully featured validation!: 

if ! [[ -f "$1" ]]; then
    echo "$1 doesn't look like a file.."
    exit 1
fi

if [[ "$2" != "top" && "$2" != "bottom" ]]; then
    echo "$2  must be either 'top' or 'bottom'"
    exit 1
elif [[ "$2" == "top" ]]; then
    sortarg="-nr"
elif [[ "$2" == "bottom" ]]; then
    sortarg="-n"
fi

# honestly, not going to validate everything here, the time/value tradeoff isn't worth it

inputvalues=$( cat $1 )

results=( $( echo "${inputvalues}"  | sort -n | uniq -c | sort $sortarg | head -3 | awk -F ' ' '{ print $2}' ) )

a=${results[0]}
b=${results[1]}
c=${results[2]}

product=$(($a*$b*$c))
echo "your first result = ${product}"
