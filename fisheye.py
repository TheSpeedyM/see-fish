#You have to perform the following task on the given dataset -
#Import the dataset using Pandas
#Check the distribution of features like size, tip, and the total bill
#Create a histogram for feature total bill with KDE parameters
#Create a scatter plot for features total bill (x-axis), tip (y-axis), and time as hue
#Create a pair plot which features gender as hue

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_style("whitegrid")
tips = pd.read_csv("Tips Dataset.csv")
print(tips.head())
print(tips.info())
print(tips.describe())
print(tips.columns)
sns.histplot(tips["total_bill"], kde=True)
plt.title("Distribution of Total Bill")
plt.xlabel("Total Bill")
plt.ylabel("Frequency")
plt.show()

sns.scatterplot(x="total_bill", y="tip", hue="time", data=tips)
plt.title("Total Bill vs Tip with Time as Hue")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.legend(title="Time")
plt.show()

sns.pairplot(tips, hue="gender")
plt.show()
