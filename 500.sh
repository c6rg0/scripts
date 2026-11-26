#!/usr/bin/env bash

for x in {1..500}; do
    for y in {1..500}; do
        answer=$((x+y))
        line1="\t\tcase \"$x + $y\":"
        line2="\t\t\tfmt.Println(\"$answer\")"

        echo -e $line1 >> ./calculator.go
        echo -e $line2 >> ./calculator.go
    done
done
