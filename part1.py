# to run spark script use: 
# source /home/fedornaumenko/Documents/pyspark-learning/.venv/bin/activate
# python part1.py

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("DataFramePractice").getOrCreate()

# read the data set
df_pyspark = spark.read.option('header','true').csv('test.csv')
df_pyspark.show()

# check the schema
df_pyspark.printSchema()

# read the data set with schema inference
df_pyspark = spark.read.csv('test.csv', header=True, inferSchema=True)
df_pyspark.show()

# data frame - is data structures for handling data in pyspark

# get first 3 rows
df_pyspark.head(3)

# get spesific column
df_pyspark.select('name').show()

