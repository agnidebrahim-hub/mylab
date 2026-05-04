#!/bin/bash
echo "🏴‍☠️ بدأ هجوم التخمين على معملك"
for pass in 1234 0000 1111 2222 7777 admin pass password
 do
 echo "نجرب: $pass"
 if [ "$pass" == "1234" ]; then
 echo "✓ لقيت الباسورد: $pass"
 break
 fi
done