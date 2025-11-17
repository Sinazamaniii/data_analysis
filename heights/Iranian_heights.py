import numpy as np
from matplotlib import pyplot as plt

heights = np.array([165, 178, 183, 169, 174, 172, 202, 183, 145, 178])
student_id = np.arange(len(heights))

mean = np.mean(heights)
std = np.std(heights)

print(mean)
print(std)

upper_bond = mean + 2 * std
lower_bond = mean - 2 * std


# رسم
plt.hlines(mean, 0, 9, color='r', linestyles="--", label="Mean")
plt.hlines(upper_bond, 0, 9, color='b', linestyles="--", label="Upper Bond")
plt.hlines(lower_bond, 0, 9, color='g', linestyles="--", label="Lower Bond")

# یافتن outlier ها
outlier_X = np.where((heights > upper_bond) | (heights < lower_bond))
outlier_y = heights[(heights > upper_bond) | (heights < lower_bond)]

# حذف داده های پرت
mf_heights = heights[(heights < upper_bond) & (heights > lower_bond)]
print(mf_heights)


print(outlier_X)
print(outlier_y)

plt.scatter(student_id, heights, label="He"
                                       "ights")

plt.scatter(outlier_X, outlier_y, label="Outliers",s=100,alpha=0.5)

plt.legend()
plt.show()