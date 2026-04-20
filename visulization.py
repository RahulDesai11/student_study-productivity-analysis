import matplotlib.pyplot as pt 
import seaborn as sns 
import pandas as pd 

sns.set(style="whitegrid") 

df = pd.read_csv('C:\student_study&productivity analysis\study_log.csv')
df.columns = df.columns.str.lower().str.replace(" ","_")

pt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True),annot=True, cmap="coolwarm")
pt.title("Feature Correlation Heapmap")
pt.show()

sns.scatterplot(
    x = "study_hours",
    y = "productivity_score",
    hue="mood",size="sleep_hours",
    data=df
    )
pt.title("Study vs Productivity")
pt.show()

sns.scatterplot(x = "sleep_hours",y = "productivity_score", data=df)
pt.title("Sleep vs Productivity")
pt.show()

sns.scatterplot(x = "screen_time",y = "productivity_score", data=df)
pt.title("Screen Time vs Productivity")
pt.show()

sns.boxplot(x="mood",y="productivity_score",data=df)
pt.title("Mood vs Productivity Distribution")
pt.show()

pt.figure(figsize=(10,5))
pt.plot(df["date"],df["productivity_score"], marker="o")
pt.xticks(rotation = 45)
pt.title("Productivity over Time")
pt.xlabel("Date")
pt.ylabel("Productivity")
pt.show()
