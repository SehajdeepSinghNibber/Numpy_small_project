
import numpy as np

# Generate marks for 100 students
# 5 subjects, marks between 0 and 100

np.random.seed(42)
marks = np.random.randint(0, 101, size=(100, 5))


# 1. Calculate average marks per student

average = np.mean(marks, axis=1)

print("\nAverage marks per student:")
print(average)


# 2. Calculate total marks per student

total = np.sum(marks, axis=1)

print("\nTotal marks per student:")
print(total)


# 3. Find highest average

highest_average = np.max(average)

print("\nHighest average:")
print(highest_average)


# 4. Find lowest average

lowest_average = np.min(average)

print("\nLowest average:")
print(lowest_average)


# 5. Find students who passed every subject
# Passing marks = 40

passed_students = np.all(marks >= 40, axis=1)

print("\nNumber of students who passed every subject:")
print(np.sum(passed_students))

print("\nMarks of students who passed every subject:")
print(marks[passed_students])


# 6. Find average marks per subject

subject_average = np.mean(marks, axis=0)

print("\nAverage marks per subject:")
print(subject_average)


# 7. Find top 10 students

top_10 = np.argsort(average)[-10:][::-1]

print("\nTop 10 students (student index):")
print(top_10)

print("\nTop 10 students' averages:")
print(average[top_10])


# 8. Save the dataset

np.save("student_marks.npy", marks)

print("\nDataset saved successfully!")


# Bonus: Load the saved dataset

loaded_marks = np.load("student_marks.npy")

print("\nLoaded dataset shape:")
print(loaded_marks.shape)
