-- Student Performance Analysis
-- Technology: Apache Hive
-- Dataset: 10,000 student records
-- Table: students_clean

-- 1. Student count by department
SELECT department, COUNT(*) AS student_count
FROM students_clean
GROUP BY department;

-- 2. Average marks by department
SELECT department, ROUND(AVG(total_marks), 2) AS average_marks
FROM students_clean
GROUP BY department
ORDER BY average_marks DESC;

-- 3. Department-wise pass percentage
SELECT department,
       COUNT(*) AS total_students,
       SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) AS passed_students,
       ROUND(
           SUM(CASE WHEN result = 'Pass' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
           2
       ) AS pass_percentage
FROM students_clean
GROUP BY department
ORDER BY pass_percentage DESC;

-- 4. Grade distribution
SELECT grade,
       COUNT(*) AS student_count,
       ROUND(COUNT(*) * 100.0 /
           (SELECT COUNT(*) FROM students_clean), 2) AS percentage
FROM students_clean
GROUP BY grade
ORDER BY grade;

-- 5. Attendance vs academic performance
SELECT
    CASE
        WHEN attendance >= 90 THEN 'High Attendance'
        WHEN attendance >= 75 THEN 'Medium Attendance'
        ELSE 'Low Attendance'
    END AS attendance_category,
    COUNT(*) AS student_count,
    ROUND(AVG(total_marks), 2) AS average_marks
FROM students_clean
GROUP BY
    CASE
        WHEN attendance >= 90 THEN 'High Attendance'
        WHEN attendance >= 75 THEN 'Medium Attendance'
        ELSE 'Low Attendance'
    END;

-- 6. Department-wise high performers (75 marks or above)
SELECT department, COUNT(*) AS high_performers
FROM students_clean
WHERE total_marks >= 75
GROUP BY department
ORDER BY high_performers DESC;
