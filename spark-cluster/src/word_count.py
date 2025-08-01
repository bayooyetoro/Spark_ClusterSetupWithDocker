from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col


spark = SparkSession.builder \
    .appName("WordCountApp") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

data = [
    "hello world",
    "hello spark",
    "hello docker",
    "hello world again"
]

df = spark.createDataFrame(data, "string").toDF("line")

# Split lines into words and count occurrences
words = df.select(explode(split(col("line"), " ")).alias("word"))

word_counts = words.groupBy("word").count().orderBy("count", ascending=False)
word_counts.show()


spark.stop()
