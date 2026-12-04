import time

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, round, sum, when, count

# Measure Spark startup
startup_start = time.perf_counter()

spark = SparkSession.builder \
    .appName("StudentPerformanceBenchmark") \
    .master("local[*]") \
    .getOrCreate()

startup_time = time.perf_counter() - startup_start

print(f"\nSpark startup time: {startup_time:.2f} seconds")

# Read the same HDFS dataset
df = spark.read.csv(
    "hdfs://localhost:9000/user/tarunika/student_data_clean/students_clean.csv",
    header=False,
    inferSchema=True
)

df = df.toDF(
    "student_id", "name", "department", "age", "gender",
    "attendance", "internal_marks", "assignment_marks",
    "final_marks", "total_marks", "grade", "result"
)

total_students = df.count()
print(f"Total students: {total_students}")


def benchmark(name, operation):
    start = time.perf_counter()
    result = operation()
    elapsed = time.perf_counter() - start

    print(f"\n{name}")
    print(f"Execution time: {elapsed:.2f} seconds")
    print(result)


# 1. Student count by department
benchmark(
    "1. Student Count by Department",
    lambda: df.groupBy("department").agg(
        count("*").alias("student_count")
    ).orderBy("department").collect()
)

# 2. Average marks by department
benchmark(
    "2. Average Marks by Department",
    lambda: df.groupBy("department").agg(
        round(avg("total_marks"), 2).alias("average_marks")
    ).orderBy("average_marks", ascending=False).collect()
)

# 3. Pass percentage by department
def pass_percentage():
    result = df.groupBy("department").agg(
        count("*").alias("total_students"),
        sum(when(df.result == "Pass", 1).otherwise(0)).alias("passed_students")
    )

    return result.withColumn(
        "pass_percentage",
        round((result.passed_students / result.total_students) * 100, 2)
    ).orderBy("pass_percentage", ascending=False).collect()


benchmark("3. Pass Percentage by Department", pass_percentage)

# 4. Grade distribution
def grade_distribution():
    result = df.groupBy("grade").agg(
        count("*").alias("student_count")
    )

    return result.withColumn(
        "percentage",
        round((result.student_count / total_students) * 100, 2)
    ).orderBy("grade").collect()


benchmark("4. Grade Distribution", grade_distribution)

# 5. Attendance vs academic performance
def attendance_analysis():
    categorized = df.withColumn(
        "attendance_category",
        when(df.attendance >= 90, "High")
        .when(df.attendance >= 75, "Medium")
        .otherwise("Low")
    )

    return categorized.groupBy("attendance_category").agg(
        count("*").alias("student_count"),
        round(avg("total_marks"), 2).alias("average_marks")
    ).orderBy("attendance_category").collect()


benchmark("5. Attendance vs Academic Performance", attendance_analysis)

# 6. Department-wise high performers
benchmark(
    "6. Department-wise High Performers",
    lambda: df.filter(df.total_marks >= 75).groupBy("department").agg(
        count("*").alias("high_performer_count")
    ).orderBy("high_performer_count", ascending=False).collect()
)

spark.stop()
