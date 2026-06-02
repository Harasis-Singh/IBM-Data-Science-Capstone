import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

results = pd.DataFrame({
    "Model": ["Logistic Regression", "SVM", "Decision Tree", "KNN"],
    "Accuracy": [83.33, 83.33, 83.33, 83.33]
})

plt.figure(figsize=(8,5))
ax = sns.barplot(data=results, x="Model", y="Accuracy")

for container in ax.containers:
    ax.bar_label(container, fmt='%.2f%%')

plt.ylim(0,100)
plt.title("Classification Model Accuracy")
plt.ylabel("Accuracy (%)")
plt.xlabel("")
plt.tight_layout()

plt.savefig("model_accuracy.png", dpi=300)
plt.show()