import stats

scores = [72, 85, 90, 61, 78, 95, 88]
print(f"Scores: {scores}")
print(f"Average: {stats.calculate_average(scores):.2f}")
print(f"Highest: {stats.find_highest(scores)}")
print(f"Lowest: {stats.find_lowest(scores)}")
