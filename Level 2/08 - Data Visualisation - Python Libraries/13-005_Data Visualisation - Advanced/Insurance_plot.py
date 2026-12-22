# Import data
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
ins_df = pd.read_csv("insurance.csv")

# Plot scatterplot with age vs charges
plt.figure()
plt.scatter(ins_df["age"], ins_df["charges"])

# Assign title and axis labels
plt.title("Age vs Charges")
plt.xlabel("Age")
plt.ylabel("Charges")

# Save scatterplot
plt.savefig("sns_scatterplot.jpeg")

# Display plot and close
plt.show()
plt.close()

# Plot lineplot
plt.figure()
sns.lineplot(x='age', y='charges', data=ins_df)

# Assign title and axis labels
plt.title("Age vs Charges")
plt.xlabel("Age")
plt.ylabel("Charges")

# Save lineplot
plt.savefig("sns_lineplot.jpeg")

# Display plot and close
plt.show()
plt.close()