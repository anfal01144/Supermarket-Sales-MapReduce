
#!/bin/bash

# Set Hadoop Streaming JAR
STREAMING_JAR=/usr/lib/hadoop-mapreduce/hadoop-streaming.jar

# Set input and output paths
INPUT=/user/cloudera/supermarket_input/Supermarket_Sales.csv
OUTPUT=/user/cloudera/supermarket_output

# Run Hadoop Streaming job
hadoop jar $STREAMING_JAR \
-files mapper.py,reducer.py \
-mapper "python mapper.py" \
-reducer "python reducer.py" \
-input $INPUT \
-output $OUTPUT
