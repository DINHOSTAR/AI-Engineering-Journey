import numpy as np
import matplotlib.pyplot as plt

study_hours = np.array([2, 3, 5, 7, 9])
scores = np.array([10, 12, 15, 20, 25])

# Scatter plot (R: plot(..., cex=3, pch=8, col="blue"))
plt.scatter(study_hours, scores, s=150, marker=(8, 2, 0), color="blue")

# Linear regression line (R: abline(lm(scores ~ study_hours)))
slope, intercept = np.polyfit(study_hours, scores, 1)
x_line = np.linspace(study_hours.min(), study_hours.max(), 100)
plt.plot(x_line, slope * x_line + intercept, color="black")

plt.xlabel("study_hours")
plt.ylabel("scores")
plt.show()
