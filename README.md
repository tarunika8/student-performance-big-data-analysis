# Student Performance Analysis using Big Data Technologies

## About the Project

This project was developed as a hands-on learning initiative to understand Big Data concepts and explore how technologies such as Apache Hadoop and Apache Hive work together for data storage and analysis.

Although the project uses a relatively small dataset, the primary objective was to gain practical experience with Big Data technologies rather than build a conventional data analysis application.

## Technologies Used

- Apache Hadoop – Distributed data storage using HDFS and parallel processing using MapReduce.
- Apache Hive – SQL-based querying and analytical processing.
- Java – Implementation of Mapper and Reducer classes.
- Python – Dataset generation.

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

This project helped me understand how Big Data technologies work behind the scenes, from storing data in HDFS to processing it using MapReduce and performing analytical queries through Hive.

More importantly, it helped me understand why different tools are used in the Big Data ecosystem and how higher-level tools such as Hive simplify data analysis by abstracting the underlying processing complexity.

## Project Status

Completed Hadoop and Hive learning milestones. Further exploration with Apache Spark is planned.
