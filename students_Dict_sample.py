import numpy as np
Student_data = {
    "st-1":{"Maths":85,"Urdu":70,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-2":{"Maths":70,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-3":{"Maths":80,"Urdu":70,"Sindhi":95,"Chemistry":90,"Physics":60},
    "st-4":{"Maths":80,"Urdu":70,"Sindhi":50,"Chemistry":85,"Physics":60},
    "st-5":{"Maths":80,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60}
}
subject = list(next(iter(Student_data.values())).keys())
marks = [list(student.values()) for student in Student_data.values()]
marks_array = np.array(marks)
total = []
for i, mark in enumerate(marks_array):
    max_mark = np.max(marks_array,axis=0)[i]
    min_marks = np.min(marks_array,axis=0)[i]
    total.append(np.sum(marks_array,axis=1)[i])
    print(f"Highest marks in {subject[i]}: {max_mark}")
    print(f"lowest marks in {subject[i]}: {min_marks}")
total_array = np.array(total)
ranking = (-total_array).argsort().argsort() + 1
for i, student in enumerate(Student_data.keys()):
    print(f"Total marks of {student}: {total_array[i]}, Rank: {ranking[i]}")