# Student Performance Analysis using Big Data Technologies

## About the Project

This project was developed as a hands-on learning initiative to understand Big Data concepts and explore how technologies such as Apache Hadoop and Apache Hive work together for data storage and analysis.

Although the project uses a relatively small dataset, the primary objective was to gain practical experience with Big Data technologies rather than build a conventional data analysis application.

## Technologies Used

- Apache Hadoop – Distributed data storage using HDFS and parallel processing using MapReduce.
- Apache Hive – SQL-based querying and analytical processing.
- Java – Implementation of Mapper and Reducer classes.
- Python – Dataset generation and Spark analysis using PySpark.
- Apache Spark – Distributed data processing and analytical queries.

## What I Learned

### 1. Apache Hadoop

I used Hadoop to explore distributed data storage and parallel processing.

Since this was an individual learning project, I implemented Hadoop in pseudo-distributed mode on a single laptop rather than using multiple physical machines.

Through this implementation, I learned:
- How HDFS stores files as blocks.
- The roles of NameNode and DataNode.
- How MapReduce divides processing into Mapper and Reducer tasks.
- How YARN manages resources and schedules processing jobs.

I also implemented a MapReduce program in Java to calculate department-wise average student marks.

### 2. Apache Hive

I then used Hive to perform SQL-based analysis on the student dataset stored in HDFS.

Initially, I implemented data processing using Java Mapper and Reducer classes. While this helped me understand the underlying processing mechanism, writing Java code for every analytical task was time-consuming.

Hive simplified this process by allowing me to perform data analysis using SQL queries instead of implementing every operation from scratch.

I explored:
- Department-wise student distribution.
- Average marks and pass percentages.
- Grade distribution.
- Attendance vs academic performance.
- Identification of high-performing students.

## Key Takeaway

This project helped me understand how Big Data technologies work behind the scenes, from storing data in HDFS to processing it using MapReduce, Hive, and Spark.

More importantly, it helped me understand why different tools are used in the Big Data ecosystem and how higher-level tools such as Hive simplify data analysis by abstracting the underlying processing complexity.

### 3. Apache Spark

I extended the project by implementing the same analytical tasks using Apache Spark with PySpark.

Spark reads the cleaned student dataset from HDFS and performs data analysis using DataFrame operations.

The analyses include:
- Student count by department.
- Average marks by department.
- Department-wise pass percentage.
- Grade distribution.
- Attendance vs academic performance.
- Department-wise high performers.

## Hive vs Spark Performance Comparison

I compared the execution time of four matching analytical queries using Hive (MapReduce) and Spark.

| Analysis | Hive (seconds) | Spark (seconds) | Approx. speedup |
|---|---:|---:|---:|
| Average marks by department | 49.51 | 2.39 | 20.7x |
| Grade distribution | 105.00 | 1.08 | 97.2x |
| Attendance vs academic performance | 28.56 | 1.27 | 22.5x |
| Department-wise high performers | 51.17 | 1.06 | 48.3x |

### Performance Visualization

![Hive vs Spark Performance Comparison](docs/images/hive-vs-spark-comparison.png)

### Benchmark Notes

- Dataset: 10,000 synthetic student records.
- Hadoop and HDFS were configured in pseudo-distributed mode on a single laptop.
- Spark was executed in local mode using `local[*]`.
- Spark session startup took approximately 12.47 seconds and is excluded from the individual query timings.
- Spark queries were executed within the same application, while Hive timings include MapReduce job execution overhead.
- These are observed results from this setup, not a perfectly controlled benchmark. Actual performance may vary with hardware, data size, configuration, and execution environment.

Detailed benchmark measurements are available in [`spark/benchmark_results.csv`](spark/benchmark_results.csv).

## Updated Project Status

Hadoop, Hive, and Spark implementation completed. The project demonstrates HDFS storage, MapReduce processing, SQL-based analysis with Hive, DataFrame-based processing with Spark, and an experimental comparison of their query execution times.
