import numpy as np
import matplotlib.pyplot as plt

students = np.array(["Charu","Bharat","Swara","Ashsish","Rohan"])

marks = np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89],
])

subjects = ["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

sub_avg = marks.mean(axis = 0)

std_avg = marks.mean(axis = 1)

# print("subwise avg",sub_avg)
# print("studwise avg",std_avg)

# plt.plot(
#     subjects,
#     sub_avg,
#     color = 'blue',
#     marker="*",
#     linestyle = "-",
#     linewidth=2,
#     markersize=8
# )

# plt.title("subject wise avg")
# plt.xlabel("Subjects")
# plt.ylabel("Averege Marks")

# plt.ylim(0,100)
# plt.grid(True)
# plt.show()

# plt.bar(
#     students,
#     std_avg,
#     color = ["blue","green","orange","black"]
# )
# plt.title("stud wise avg")
# plt.xlabel("stud")
# plt.ylabel("avg marks")
# plt.ylim(0,100)
# plt.grid(axis="y")
# plt.show()

#multiple line plots

plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="o",label="Ashish")
plt.plot(subjects,marks[4],marker="o",label="Rohan")

plt.title("subwise stud perfo")
plt.xlabel("subject")
plt.ylabel("marks")

plt.legend()
plt.grid(True)
plt.ylim(0,100)
plt.show()




