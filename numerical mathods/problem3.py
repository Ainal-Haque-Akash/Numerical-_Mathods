#develop a python program to compute absolute error,
#relative error and true percent relative error for a given true value (2.7183) and approximate value (2.71)
true_value = 2.7183
approximate_value = 2.71
absolute_error = abs(true_value - approximate_value)
relative_error = absolute_error / abs(true_value)
true_percent_relative_error = relative_error * 100
print(f"Asolute Error: {absolute_error}")
print(f"Relative Error: {relative_error}")
print(f"True Percent Relative Error: {true_percent_relative_error}%")