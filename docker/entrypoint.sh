#!/bin/bash
 
echo "=============================="
echo "PySpark Pneumonia Environment"
echo "=============================="
 
echo "Java Version"
java -version
 
echo "Python Version"
python3 --version
 
echo "Spark Version"
spark-submit --version
 
echo "Container ready."
 
tail -f /dev/null
