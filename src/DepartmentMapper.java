import java.io.IOException;

import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Mapper;

public class DepartmentMapper
        extends Mapper<Object, Text, Text, IntWritable> {

    private Text department = new Text();
    private IntWritable marks = new IntWritable();

    public void map(Object key, Text value, Context context)
            throws IOException, InterruptedException {

        String line = value.toString();

        if (line.startsWith("student_id")) {
            return;
        }

        String[] fields = line.split(",");

        if (fields.length == 12) {
            department.set(fields[2]);
            marks.set(Integer.parseInt(fields[9]));

            context.write(department, marks);
        }
    }
}
