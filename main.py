# import pandas as pd

# df = pd.read_csv('C:\student_study&productivity analysis\study_log.csv')

# df.columns = df.columns.str.lower().str.replace(" ","_")

# df["date"] = pd.to_datetime(df["date"],dayfirst=True)

# df["sleep_Deficit"] = 8 - df["sleep_hours"]

# df["study_efficiency"] = df["productivity_score"] / df["study_hours"].replace(0,1)

# # df["Is_weekend"]= df["Date"].dt.dayofweek >=5

# # print(df.describe())
# # print(df.corr(numeric_only=True))

# print(df.head())
# print(df.corr(numeric_only=True))