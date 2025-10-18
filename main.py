# task 2.1
# generated random 18 students
students = {
    "S001": {"name": "Alice Johnson", "scores": [95, 88, 92, 85], "attendance": 28},
    "S002": {"name": "Bob Smith", "scores": [78, 85, 80, 82], "attendance": 25},
    "S003": {"name": "Carol Davis", "scores": [88, 90, 85, 92], "attendance": 27},
    "S004": {"name": "David Lee", "scores": [60, 62, 58, 65], "attendance": 22},
    "S005": {"name": "Eve Clark", "scores": [72, 75, 70, 68], "attendance": 26},
    "S006": {"name": "Frank Wright", "scores": [55, 50, 60, 58], "attendance": 18},
    "S007": {"name": "Grace Hall", "scores": [90, 88, 85, 95], "attendance": 30},
    "S008": {"name": "Hannah King", "scores": [82, 78, 80, 85], "attendance": 29},
    "S009": {"name": "Ian Scott", "scores": [58, 60, 55, 61], "attendance": 28},
    "S010": {"name": "Jane Moore", "scores": [65, 70, 68, 64], "attendance": 20},
    "S011": {"name": "Kevin Brown", "scores": [92, 90, 94, 88], "attendance": 27},
    "S012": {"name": "Laura Adams", "scores": [76, 82, 79, 81], "attendance": 26},
    "S013": {"name": "Michael Young", "scores": [85, 87, 83, 80], "attendance": 25},
    "S014": {"name": "Nina Turner", "scores": [60, 65, 58, 63], "attendance": 21},
    "S015": {"name": "Oscar Allen", "scores": [50, 55, 52, 48], "attendance": 19},
    "S016": {"name": "Paula Hill", "scores": [88, 90, 85, 87], "attendance": 28},
    "S017": {"name": "Quinn Rivera", "scores": [70, 75, 72, 74], "attendance": 24},
    "S018": {"name": "Rachel Evans", "scores": [95, 98, 92, 96], "attendance": 29},
}


def calculate_average(scores: list) -> float:
    return round(sum(scores) / len(scores), 2)


def assign_grade(average: float) -> str:
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def check_eligibility(student_dict: dict, total_classes: int) -> tuple:
    scores = student_dict["scores"]
    attendance = student_dict["attendance"] / total_classes * 100
    average = calculate_average(scores)

    if attendance >= 75 and average >= 60:
        return (True, "Eligible")
    elif attendance < 75 and average >= 60:
        return (False, "Insufficient attendance")
    elif attendance >= 75 and average < 60:
        return (False, "Low Avarage")
    else:
        return (False, "Low avarage and Insufficient attendance")


def find_top_performers(students: dict, n: int) -> list:
    avarage_list = [
        (student_id, calculate_average(inside_dictionary["scores"]))
        for student_id, inside_dictionary in students.items()
    ]
    avarage_list.sort(key=lambda x: x[1], reverse=True)
    return avarage_list[:n]


def generate_report(students: dict) -> dict:
    total_students = len(students)
    passed_count = 0
    failed_count = 0
    class_avarage = 0
    highest_score = -1
    lowest_score = 101  # nobody can get this
    avarage_attendance_rate = 0
    total_classes = 30
    for student_id, inside_dictionary in students.items():
        avarage = calculate_average(inside_dictionary["scores"])
        class_avarage += avarage
        avarage_attendance_rate += (
            inside_dictionary["attendance"] / total_classes
        ) * 100
        eligibility, reason = check_eligibility(inside_dictionary, total_classes)
        if eligibility:
            passed_count += 1
        else:
            failed_count += 1

    avarage_attendance_rate = round(avarage_attendance_rate / total_students, 2)
    class_avarage = round(class_avarage / total_students, 2)
    for student in students.values():
        for score in student["scores"]:
            if score > highest_score:
                highest_score = score
            if score < lowest_score:
                lowest_score = score

    report = {
        "total_students": total_students,
        "passed_count": passed_count,
        "failed_count": failed_count,
        "class_average": class_avarage,
        "highest_score": highest_score,
        "lowest_score": lowest_score,
        "avarage_attendance_rate": avarage_attendance_rate,
    }
    return report


# this is what output should look like
# === COURSE STATISTICS ===
# 2 Total Students : 10
# 3 Passed : 8 (80.0%)
# 4 Failed : 2 (20.0%)
# 5 Class Average : 74.53
# 6 Average Attendance Rate : 82.67%
# 7
# 10 11 8 === TOP 5 PERFORMERS ===
# 9 1. S003 - Alice Johnson : 94.25 (A)
# 2. S007 - Bob Smith : 89.50 (B)
# 3. S001 - Carol Davis : 87.75 (B)
# 12...
# 13
# 14 16 17
# 18 19 20 22 23 === STUDENTS WHO FAILED ===
# 15 S009 - Low average (58.5)
# S010 - Insufficient attendance (20/30)
# === GRADE DISTRIBUTION ===
# A: 2 students
# B: 3 students
# 21 C: 3 students
# D: 0 students
# F: 2 students

report = generate_report(students)
print("=== COURSE STATISTICS ===")
print(f"Total Students: {report['total_students']}")
print(
    f"Passed: {report['passed_count']} ({round((report['passed_count']/report['total_students'])*100,2)}%)"
)
print(
    f"Failed: {report['failed_count']} ({round((report['failed_count']/report['total_students'])*100,2)}%)"
)
print(f"Class Average: {report['class_average']}")
print(f"Highest Score: {report['highest_score']}")
print(f"Lowest Score: {report['lowest_score']}")
print(f"Average Attendance Rate: {report['avarage_attendance_rate']}%")


print("\n\n=== TOP 5 PERFORMERS ===")
top_students = find_top_performers(students, 5)
for index, (student_id, average) in enumerate(top_students, start=1):
    grade = assign_grade(average)
    print(
        f"{index}. {student_id} - {students[student_id]['name']} : {average} ({grade})"
    )


print("\n\n=== STUDENTS WHO FAILED ===")
total_classes = 30
for student_id, student_info in students.items():
    eligibility, reason = check_eligibility(student_info, total_classes)
    if not eligibility:
        if reason == "Insufficient attendance":
            print(
                f"{student_id} - {reason} ({student_info['attendance']}/{total_classes})"
            )
        elif reason == "Low Avarage":
            average = calculate_average(student_info["scores"])
            print(f"{student_id} - {reason} ({average})")
        else:
            average = calculate_average(student_info["scores"])
            print(
                f"{student_id} - {reason} ({average}, {student_info['attendance']}/{total_classes})"
            )


print("\n\n=== GRADE DISTRIBUTION ===")
# a_count = 0
# b_count = 0
# c_count = 0
# d_count = 0
# f_count = 0

# for student_id in students:
#     student_info = students[student_id]
#     average = calculate_average(student_info['scores'])
#     grade = assign_grade(average)
#     if grade == 'A':
#         a_count += 1
#     elif grade == 'B':
#         b_count += 1
#     elif grade == 'C':
#         c_count += 1
#     elif grade == 'D':
#         d_count += 1
#     elif grade == 'F':
#         f_count += 1
# print(f"A: {a_count} students")
# print(f"B: {b_count} students")
# print(f"C: {c_count} students")
# print(f"D: {d_count} students")
# print(f"F: {f_count} students")

# efficient way below

grade_distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
for student_id in students:
    student_info = students[student_id]
    average = calculate_average(student_info["scores"])
    grade = assign_grade(average)
    grade_distribution[grade] += 1
for grade, count in grade_distribution.items():
    print(f"{grade}: {count} students")


# task 2.2
# i can only upload one file in lms so everything should be in main.py

import numpy as np

np.random.seed(42)
# Part A
# 1
temperature = np.random.uniform(-10, 40, size=(365, 5))  # array 1

print(f"Temperature shape : {temperature.shape}")
print(f"Temperature dimensions : {temperature.ndim}")
print(f"Temperature data type : {temperature.dtype}")
print(f"temperature size : {temperature.size}")

# 2
sales = np.random.randint(1000, 5001, size=(12, 4))  # array 2
# 3
identity_5 = np.eye(5)  # array 3
special_array = np.linspace(0, 100, 50)  # array 4

# Part B
# 1
jenuary = temperature[:31, :]  # jenuary

summer = temperature[151:243, :]  # june-august

weekend = temperature[4::7, :]

# 2
hot_days_mask = np.any(temperature > 35, axis=1)  # mask returns boolean array
hot_days = np.where(hot_days_mask)[0]

freezing_days = np.sum(temperature < 0, axis=0)

comfortable_days_mask = (temperature >= 15) & (temperature <= 25)

mask_to_replace = temperature < -5
temperature[mask_to_replace] = -5

# 3
data_specific_day = temperature[[0, 100, 200, 300, 364], :]

quarter = np.array_split(temperature, 4)
get_quarterly_avarage = [q.mean(axis=0) for q in quarter]  # per city

city_avarages = temperature.mean(axis=0)

city_avarages_sorted_desc = np.argsort(city_avarages)[::-1]  # sortes arguments

# Part C
# 1
city_means = temperature.mean(axis=0)
city_medians = np.median(temperature, axis=0)
city_stddeviation = np.std(temperature, axis=0)

hottest_index = np.argmax(temperature)
hottest_day, hottest_city = np.unravel_index(hottest_index, temperature.shape)
hottest_date = hottest_day + 1
hottest_temperature = np.max(temperature)

coldest_index = np.argmin(temperature)
coldest_day, coldest_city = np.unravel_index(coldest_index, temperature.shape)
coldest_date = coldest_day + 1
coldest_temperature = np.min(temperature)

city_max_temperatures = np.max(temperature, axis=0)
city_min_temperatures = np.min(temperature, axis=0)
city_temperature_ranges = city_max_temperatures - city_min_temperatures

corrolation_matrix = np.corrcoef(temperature.T)  # as i saw corrolation workd on rows

# 2

total_sales_per_category = np.sum(sales, axis=0)
avarage_sales_per_category = np.mean(sales, axis=0)

total_sales_per_month = np.sum(sales, axis=1)
best_performing_month = np.argmax(total_sales_per_month) + 1

best_performing_category = np.argmax(total_sales_per_category) + 1


# 3

# this is 7-day moving avarage, it calculates moving avarage for each city i makes sure of that and
# uses 'valid' mode so that only complete windows are considered
day = 7
moving_avarage = [
    np.convolve(temperature[:, i], np.ones(day) / day, mode="valid")
    for i in range(temperature.shape[1])
]

# this is what we learned in dpt subject last year
z_scores = (temperature - city_means) / city_stddeviation


precentile = np.percentile(temperature, [25, 50, 75], axis=0)


# task 2.3
# part A

# 1

np.random.seed(42)

users = 100
days = 90
metrics = 4

# i got this informations about avarage person standart deviations from internet
# and avarages too, i think data is realistic enough

daily_steps = np.random.normal(loc=8000, scale=2500, size=(users, days))
daily_steps = np.clip(daily_steps, 2000, 15000)

calories = np.random.normal(loc=2500, scale=400, size=(users, days))
calories = np.clip(calories, 1500, 3500)

active_minutes = np.random.normal(loc=60, scale=20, size=(users, days))
active_minutes = np.clip(active_minutes, 20, 180)

avg_heart_rate = np.random.normal(loc=80, scale=10, size=(users, days))
avg_heart_rate = np.clip(avg_heart_rate, 60, 120)

fitness_data = np.stack((daily_steps, calories, active_minutes, avg_heart_rate), axis=2)

# 2

count_total_values = fitness_data.size

insert_nan_values_count = int(count_total_values * 0.05)

missing_indices = np.random.choice(
    count_total_values, insert_nan_values_count, replace=False
)  # random indices
fitness_data.flat[missing_indices] = np.nan

count_outliers = int(count_total_values * 0.02)
outlier_indices = np.random.choice(count_total_values, count_outliers, replace=False)
outlier_values = np.random.uniform(
    30000, 50000, size=count_outliers
)  # unrealistic high values
fitness_data.flat[outlier_indices] = outlier_values

user_id = np.arange(1, users + 1)
age = np.random.randint(18, 71, size=users)
gender = np.random.randint(0, 2, size=users)

metadata = np.column_stack(
    (user_id, age, gender)
)  # shape (100,3) for better understanding

# part B
# 1


# this is 3d array and looks a little confusing, axis 0 is users, axis 1 is days, axis 2 is metrics
def handle_missing(data):
    cleaned_data = np.copy(data)  # i think its better to work on copy
    metric_means = np.nanmean(
        cleaned_data, axis=(0, 1)
    )  # calculate means ignoring NaNs, shape (4,), axis is (0,1) because we want mean per metric, and metric is on axis 2
    nan_mask = np.isnan(cleaned_data)  # boolean mask for NaNs
    cleaned_data[nan_mask] = np.take(
        metric_means, np.where(nan_mask)[2]
    )  # replace NaNs with corresponding metric mean
    return cleaned_data


# IQR method  Q1 = 25th percentile, Q3 = 75th percentile (copied this form tesk description)
# IQR = Q3 - Q1 | Outliers: values < Q1 - 1.5×IQR or > Q3 + 1.5×IQR
# i used these methods from documentation provided at the end of the assignment
def remove_outliers(data, metric_index):
    cleaned_data = np.copy(data)  # same here work on copy
    metric_values = cleaned_data[:, :, metric_index]  # only need values of one metric
    Q1 = np.nanpercentile(metric_values, 25)
    Q3 = np.nanpercentile(metric_values, 75)
    IQR = Q3 - Q1
    lower_bound_to_compare = Q1 - 1.5 * IQR
    upper_bound_to_compare = Q3 + 1.5 * IQR
    median = np.nanmedian(metric_values)  # this we need to replace outliers
    outlier_mask = (metric_values < lower_bound_to_compare) | (
        metric_values > upper_bound_to_compare
    )
    metric_values[outlier_mask] = median
    cleaned_data[:, :, metric_index] = metric_values
    return cleaned_data


def cleaning_pipeline(data):
    # removing outliers for each metric
    cleaned_data = np.copy(data)
    for metric_index in range(
        cleaned_data.shape[2]
    ):  # iterate over metrics, i couldnt think of solution without loop
        cleaned_data = remove_outliers(cleaned_data, metric_index)
    # handling missing values
    cleaned_data = handle_missing(cleaned_data)
    # verification
    all_nan_mask = np.isnan(cleaned_data)
    if np.any(all_nan_mask):
        print("There are still NaN values in the data.")
    return cleaned_data


# part C
# 1

avarage_metrics_per_user = np.nanmean(
    fitness_data, axis=1
)  # this if it can still have nans
avarage_metrics_per_user_if_cleaned = np.mean(
    fitness_data, axis=1
)  # after cleaning it shouldnt have nans

cleaned_data = cleaning_pipeline(fitness_data)
user_avarage_over_days = np.mean(
    cleaned_data, axis=1
)  # avarage per user over days after cleaning

metric_means = np.mean(
    cleaned_data, axis=0
)  # avarage per metric over all users and days after cleaning
metric_stddeviation = np.std(cleaned_data, axis=0)

user_z_scores = (cleaned_data - metric_means) / metric_stddeviation

combine_into_single_array = np.sum(user_z_scores, axis=1)

top_10_indices = np.argsort(combine_into_single_array)[-10:][::-1]


user_std_per_metric = np.std(cleaned_data, axis=1)
user_consistency = np.sum(user_std_per_metric, axis=1)
most_consistent_user_index = np.argsort(user_consistency)[0:10]

# print(most_consistent_user_index)
# print(user_consistency[most_consistent_user_index])


user_avg_steps = np.mean(cleaned_data[:, :, 0], axis=1)
percent25, percent75 = np.percentile(user_avg_steps, [25, 75])

# activity_level = []
# for avg_steps in user_avg_steps:
#     if avg_steps < percent25:
#         activity_level.append('Low')
#     elif avg_steps > percent75:
#         activity_level.append('High')
#     else:
#         activity_level.append('Medium')

# no loop
activity_level = np.empty(user_avg_steps.shape, dtype=object)
activity_level[user_avg_steps < percent25] = "Low"
activity_level[user_avg_steps > percent75] = "High"
activity_level[(user_avg_steps >= percent25) & (user_avg_steps <= percent75)] = "Medium"

# 2

days = cleaned_data.shape[1]
metrics = cleaned_data.shape[2]
day = 7

daily_avarage = np.mean(cleaned_data, axis=0)
population_rolling_avagage = np.array(
    [
        np.convolve(daily_avarage[:, i], np.ones(day) / day, mode="valid")
        for i in range(metrics)
    ]
).T  # same as in task before but for 3d array

day_of_the_week = np.arange(days) % 7
weekly_pattern = np.array(
    [
        [daily_avarage[day_of_the_week == d, m].mean() for m in range(metrics)]
        for d in range(7)
    ]
)  # shape (7,4) calculates avarage for each day of the week per metric day_of_the_week == d creates mask for each day

daily_avarage = np.mean(
    cleaned_data[:, :, 0], axis=0
)  # avarage daily steps across all users
rolling_avarage = np.convolve(
    daily_avarage, np.ones(7) / 7, mode="valid"
)  # 7-day rolling avarage
x = np.arange(len(rolling_avarage))  # x values for days in rolling avarage
# calculate slope using least squares method
# formula: slope = sum((x - mean(x)) * (y - mean(y))) / sum((x - mean(x))^2) : this is from google
slope = np.sum((x - x.mean()) * (rolling_avarage - rolling_avarage.mean())) / np.sum(
    (x - x.mean()) ** 2
)

if slope > 0:
    trend = "increasing activity"
elif slope < 0:
    trend = "decreasing activity"
else:
    trend = "no clear trend"


users, days, metrics = cleaned_data.shape
month_length = 30  # assume 31 days doesnt make much difference
num_months = days // month_length  # number of complete months
# steps_months selects only steps metric (index 0) and reshapes data into (users, num_months, month_length)
# this just ensures each “month” has the same number of days
steps_months = cleaned_data[:, : num_months * month_length, 0].reshape(
    users, num_months, month_length
)

monthly_avarage = steps_months.mean(axis=2)  # avarage steps per user per month

# monthly_avarage[:, 1:] is current month values
# monthly_avarage[:, :-1] is previous month values
# (current - previous)/previous * 100 → percentage change

month_over_month_growth = (
    (monthly_avarage[:, 1:] - monthly_avarage[:, :-1]) / monthly_avarage[:, :-1] * 100
)
population_month_over_month_growth_growth = month_over_month_growth.mean(
    axis=0
)  # avarage growth across all users per month

# print(population_month_over_month_growth_growth)

# 3

flattened = cleaned_data.reshape(-1, cleaned_data.shape[2])
correlation_matrix = np.corrcoef(flattened.T)  # transpose to get metrics on rows

# print(correlation_matrix)
user_age = np.random.randint(
    18, 71, size=users
)  # ages between 18 and 70,needed for correlation
avarage_steps_per_user = np.mean(cleaned_data[:, :, 0], axis=1)
age_activity_correlation = np.corrcoef(user_age, avarage_steps_per_user)[0, 1]

user_gender = np.random.randint(0, 2, size=users)
female_mask = user_gender == 0
male_mask = user_gender == 1

avarage_steps_female = avarage_steps_per_user[female_mask].mean()
avarage_steps_male = avarage_steps_per_user[male_mask].mean()


weights = np.array(
    [0.4, 0.3, 0.2, 0.1]
)  # weights for steps, calories, active minutes, heart rate

user_avg_metrics = np.mean(cleaned_data, axis=1)

min_vals = user_avg_metrics.min(axis=0)
max_vals = user_avg_metrics.max(axis=0)
normalized_metrics = (user_avg_metrics - min_vals) / (max_vals - min_vals)
health_scores = np.dot(normalized_metrics, weights)


# 4
# goals=np.array([8000, 2200, 80, 80]) #too strict
goals = np.array(
    [3400, 2000, 30, 15]
)  # daily goals for steps, calories, active minutes, heart rate

daily_goals_met = cleaned_data >= goals

per_day_all_goals_met = daily_goals_met.all(axis=2)  # True if all goals met that day
per_user_goal_rate = (
    per_day_all_goals_met.mean(axis=1) * 100
)  # percentage of days all goals met per user

# print(per_user_goal_rate)


consistent_users_mask = per_user_goal_rate > 80
consistent_users_indices = np.where(consistent_users_mask)[0]
print(consistent_users_indices)
