from pyspark.sql.functions import avg, round, sum, when, count
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("StudentPerformanceAnalysis") \
    .master("local[*]") \
    .getOrCreate()

df = spark.read.csv(
    "hdfs://localhost:9000/user/tarunika/student_data_clean/students_clean.csv",
    header=False,
    inferSchema=True
)

# Assign meaningful column names
df = df.toDF(
    "student_id",
    "name",
    "department",
    "age",
    "gender",
    "attendance",
    "internal_marks",
    "assignment_marks",
    "final_marks",
    "total_marks",
    "grade",
    "result"
)

df.show(5)
df.printSchema()

total_students = df.count()
print("Total number of students:", total_students)

print("\nDepartment-wise Average Marks:")
df.groupBy("department").agg(round(avg("total_marks"), 2).alias("average_marks")).orderBy("average_marks", ascending=False).show() 

print("\nDepartment-wise Pass Percentage:")
pass_analysis = df.groupBy("department").agg(
    count("*").alias("total_students"),
    sum(when(df.result == "Pass", 1).otherwise(0)).alias("passed_students")
)
pass_analysis = pass_analysis.withColumn(
    "pass_percentage",
    round((pass_analysis.passed_students / pass_analysis.total_students) * 100, 2)
)
pass_analysis.orderBy("pass_percentage", ascending=False).show()

print("\nAttendance vs Academic Performance:")
attendance_analysis = df.withColumn(
    "attendance_category",
    when(df.attendance >= 90, "High")
    .when(df.attendance >= 75, "Medium")
    .otherwise("Low")
)
attendance_analysis.groupBy("attendance_category").agg(
    count("*").alias("student_count"),
    round(avg("total_marks"), 2).alias("average_marks")
).orderBy("attendance_category").show()

print("\nGrade Distribution:")
df.groupBy("grade").agg(
    count("*").alias("student_count"),
    round((count("*") / df.count()) * 100, 2).alias("percentage")
).orderBy("grade").show()


print("\nDepartment-wise High Performers (Marks >= 75):")

high_performers = df.filter(df.total_marks >= 75)

high_performers.groupBy("department").agg(
    count("*").alias("high_performer_count")
).orderBy("high_performer_count", ascending=False).show()


spark.stop()
