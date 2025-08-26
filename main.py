import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D

titanic=sns.load_dataset("titanic")
survival_data=titanic.groupby(["age","pclass"])["survived"].mean().reset_index()
fig=plt.figure(figsize=(10,7))
ax=fig.add_subplot(111,projection="3d")
ax.scatter(survival_data["age"],survival_data["pclass"],survival_data["survived"],c=survival_data["survived"],cmap="cool",s=50)
ax.set_title("Titanic survival rate(3d)",fontsize=14)
ax.set_xlabel("Age")
ax.set_ylabel("Passenger class")
ax.set_zlabel("Survival rate")
plt.show()