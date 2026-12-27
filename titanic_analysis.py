
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


DATA_PATH = "titanic_synthetic.csv"
sns.set_theme(style="whitegrid", palette="muted")


df = pd.read_csv(DATA_PATH)

print("=== DATASET OVERVIEW ===")
print(f"Shape: {df.shape}")
print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values BEFORE cleaning:")
print(df.isnull().sum())

print("\nSummary statistics (numeric columns):")
print(df.describe().round(2))


df["Age"] = df["Age"].fillna(
    df.groupby(["Pclass", "Sex"])["Age"].transform("median")
)


df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])


df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
df["IsAlone"] = (df["FamilySize"] == 1).astype(int)
df["Sex_num"] = df["Sex"].map({"male": 0, "female": 1})
df["SurvivalLabel"] = df["Survived"].map({0: "Did Not Survive", 1: "Survived"})
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 12, 18, 35, 55, 100],
    labels=["Child (<=12)", "Teen (13-18)", "Young Adult (19-35)", "Adult (36-55)", "Senior (56+)"],
)

print("\nMissing values AFTER cleaning:")
print(df.isnull().sum())

# ---------------------------------------------------------
# 3. Exploratory Summary Tables
# ---------------------------------------------------------
print("\n=== SURVIVAL ANALYSIS SUMMARY ===")
print(f"Overall survival rate: {df['Survived'].mean() * 100:.1f}%")

print("\nSurvival rate by Passenger Class:")
print((df.groupby("Pclass")["Survived"].mean() * 100).round(1))

print("\nSurvival rate by Gender:")
print((df.groupby("Sex")["Survived"].mean() * 100).round(1))

print("\nSurvival rate by Class and Gender (%):")
class_sex_table = (df.pivot_table(index="Pclass", columns="Sex", values="Survived", aggfunc="mean") * 100).round(1)
print(class_sex_table)

print("\nSurvival rate by Age Group (%):")
print((df.groupby("AgeGroup", observed=False)["Survived"].mean() * 100).round(1))

print("\nSurvival rate by Embarkation Port (%):")
print((df.groupby("Embarked")["Survived"].mean() * 100).round(1))

print("\nSurvival rate by Traveling Alone (1=Alone, 0=With Family) (%):")
print((df.groupby("IsAlone")["Survived"].mean() * 100).round(1))


fig, ax = plt.subplots(figsize=(6, 4.5))
sns.countplot(
    data=df,
    x="SurvivalLabel",
    hue="SurvivalLabel",
    order=["Did Not Survive", "Survived"],
    palette={"Did Not Survive": "#c0392b", "Survived": "#27ae60"},
    legend=False,
    ax=ax,
)
for container in ax.containers:
    ax.bar_label(container, fontsize=10, padding=3)
ax.set_title("Overall Passenger Survival Count", fontsize=13, fontweight="bold")
ax.set_xlabel("Outcome")
ax.set_ylabel("Number of Passengers")
plt.tight_layout()
fig.savefig("01_overall_survival.png", dpi=150)
plt.close(fig)


fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharey=True)

sns.barplot(
    data=df,
    x="Pclass",
    y="Survived",
    hue="Pclass",
    estimator="mean",
    errorbar=None,
    palette="Blues_d",
    legend=False,
    ax=axes[0],
)
axes[0].set_title("Survival Rate by Passenger Class", fontweight="bold")
axes[0].set_xlabel("Passenger Class (1 = First, 3 = Third)")
axes[0].set_ylabel("Survival Rate")
axes[0].set_ylim(0, 1.0)
for container in axes[0].containers:
    axes[0].bar_label(container, fmt=lambda x: f"{x * 100:.1f}%", padding=3)

sns.barplot(
    data=df,
    x="Sex",
    y="Survived",
    hue="Sex",
    estimator="mean",
    errorbar=None,
    palette={"female": "#e84393", "male": "#0984e3"},
    legend=False,
    ax=axes[1],
)
axes[1].set_title("Survival Rate by Gender", fontweight="bold")
axes[1].set_xlabel("Gender")
for container in axes[1].containers:
    axes[1].bar_label(container, fmt=lambda x: f"{x * 100:.1f}%", padding=3)

fig.suptitle("Titanic Survival Breakdown by Class and Gender", fontsize=14, fontweight="bold")
plt.tight_layout()
fig.savefig("02_survival_by_class_and_sex.png", dpi=150)
plt.close(fig)


fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

sns.histplot(
    data=df,
    x="Age",
    hue="SurvivalLabel",
    bins=12,
    kde=True,
    multiple="stack",
    palette={"Did Not Survive": "#c0392b", "Survived": "#27ae60"},
    ax=axes[0],
)
axes[0].set_title("Age Distribution by Survival Outcome", fontweight="bold")
axes[0].set_xlabel("Age (years)")
axes[0].set_ylabel("Passenger Count")

sns.boxplot(
    data=df,
    x="SurvivalLabel",
    y="Age",
    hue="SurvivalLabel",
    order=["Did Not Survive", "Survived"],
    palette={"Did Not Survive": "#e67e73", "Survived": "#66bb6a"},
    legend=False,
    ax=axes[1],
)
axes[1].set_title("Age Spread by Survival Outcome", fontweight="bold")
axes[1].set_xlabel("Outcome")
axes[1].set_ylabel("Age (years)")

plt.tight_layout()
fig.savefig("03_age_distribution_survival.png", dpi=150)
plt.close(fig)


fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

sns.barplot(
    data=df,
    x="AgeGroup",
    y="Survived",
    hue="AgeGroup",
    estimator="mean",
    errorbar=None,
    palette="viridis",
    legend=False,
    ax=axes[0],
)
axes[0].set_title("Survival Rate by Age Group", fontweight="bold")
axes[0].set_xlabel("Age Group")
axes[0].set_ylabel("Survival Rate")
axes[0].set_ylim(0, 1.05)
axes[0].tick_params(axis="x", rotation=22)
for container in axes[0].containers:
    axes[0].bar_label(container, fmt=lambda x: f"{x * 100:.0f}%", padding=3)

sns.heatmap(
    class_sex_table,
    annot=True,
    fmt=".1f",
    cmap="YlGnBu",
    vmin=0,
    vmax=100,
    cbar_kws={"label": "Survival Rate (%)"},
    ax=axes[1],
)
axes[1].set_title("Survival Rate (%) — Class vs. Gender", fontweight="bold")
axes[1].set_xlabel("Gender")
axes[1].set_ylabel("Passenger Class")

plt.tight_layout()
fig.savefig("04_agegroup_and_class_sex_heatmap.png", dpi=150)
plt.close(fig)


fig, ax = plt.subplots(figsize=(8, 4.8))
sns.boxplot(
    data=df,
    x="Pclass",
    y="Fare",
    hue="SurvivalLabel",
    palette={"Did Not Survive": "#c0392b", "Survived": "#27ae60"},
    ax=ax,
)
ax.set_title("Ticket Fare Distribution by Class and Survival", fontsize=13, fontweight="bold")
ax.set_xlabel("Passenger Class")
ax.set_ylabel("Fare")
ax.legend(title="Outcome")
plt.tight_layout()
fig.savefig("05_fare_by_class_survival.png", dpi=150)
plt.close(fig)


corr_cols = ["Survived", "Pclass", "Sex_num", "Age", "SibSp", "Parch", "Fare", "FamilySize", "IsAlone"]
corr_matrix = df[corr_cols].corr(numeric_only=True)

fig, ax = plt.subplots(figsize=(8.5, 6.5))
sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    square=True,
    linewidths=0.5,
    ax=ax,
)
ax.set_title("Feature Correlation Matrix (Sex_num: 1=Female, 0=Male)", fontsize=12, fontweight="bold")
plt.tight_layout()
fig.savefig("06_correlation_heatmap.png", dpi=150)
plt.close(fig)

print("\nAll 6 charts saved in the current folder.")
