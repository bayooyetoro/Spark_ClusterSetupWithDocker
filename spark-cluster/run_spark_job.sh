#!/bin/bash

set -e 
set -o pipefail

echo "🔄 Building and starting Spark cluster..."
docker-compose up --build -d

echo "⏳ Waiting for Spark Master to be ready..."
sleep 5

# Check if spark-master is running
if ! docker ps | grep -q spark-master; then
  echo "❌ spark-master container not running!"
  exit 1
fi

echo "🚀 Submitting Spark job..."
docker exec spark-master spark-submit \
  --master spark://spark-master:7077 \
  /opt/spark-apps/word_count.py

echo "✅ Job completed successfully."
