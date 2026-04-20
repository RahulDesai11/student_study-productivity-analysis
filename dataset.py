import pandas as pd 

data = {
    "Date" : "09/04/2026",
    "Study Hours" : [1],
    "Sleep Hours" : [7],
    "Screen Time" : [3],
    "Mood(1-5)" : [3],
    "Productivity Score" : [2]
}

new_row = {
    "Date" : "10/04/2026",
    "Study Hours" : 4,
    "Sleep Hours" : 8,
    "Screen Time" : 2,
    "Mood(1-5)" : 5,
    "Productivity Score" : 4
}
new_row1 = {
    "Date" : "11/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 8,
    "Screen Time" : 5,
    "Mood(1-5)" : 2,
    "Productivity Score" : 2
}

new_row2 = {
    "Date" : "12/04/2026",
    "Study Hours" : 4,
    "Sleep Hours" : 6,
    "Screen Time" : 2,
    "Mood(1-5)" : 3,
    "Productivity Score" : 7
}

new_row3 = {
    "Date" : "13/04/2026",
    "Study Hours" : 1,
    "Sleep Hours" : 8,
    "Screen Time" : 2,
    "Mood(1-5)" : 2,
    "Productivity Score" : 2
}

new_row4 = {
    "Date" : "14/04/2026",
    "Study Hours" : 4,
    "Sleep Hours" : 8,
    "Screen Time" : 2,
    "Mood(1-5)" : 5,
    "Productivity Score" : 4
}

new_row5 = {
    "Date" : "15/04/2026",
    "Study Hours" : 3,
    "Sleep Hours" : 5,
    "Screen Time" : 5,
    "Mood(1-5)" : 4,
    "Productivity Score" : 8
}
new_row6 = {
    "Date" : "16/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 1
}
new_row7 = {
    "Date" : "17/04/2026",
    "Study Hours" : 0,
    "Sleep Hours" : 6,
    "Screen Time" : 4,
    "Mood(1-5)" : 0,
    "Productivity Score" : 0
}
new_row8 = {
    "Date" : "18/04/2026",
    "Study Hours" : 1,
    "Sleep Hours" : 7,
    "Screen Time" : 5,
    "Mood(1-5)" : 1,
    "Productivity Score" : 1
}
new_row9 = {
    "Date" : "19/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 7,
    "Screen Time" : 4,
    "Mood(1-5)" : 2,
    "Productivity Score" : 3
}
new_row10 = {
    "Date" : "20/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 6,
    "Screen Time" : 3,
    "Mood(1-5)" : 2,
    "Productivity Score" : 3
}
new_row11 = {
    "Date" : "21/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 1
}
new_row12 = {
    "Date" : "22/04/2026",
    "Study Hours" : 3,
    "Sleep Hours" : 5,
    "Screen Time" : 2,
    "Mood(1-5)" : 4,
    "Productivity Score" : 9
}
new_row13 = {
    "Date" : "23/04/2026",
    "Study Hours" : 1,
    "Sleep Hours" : 7,
    "Screen Time" : 6,
    "Mood(1-5)" : 1,
    "Productivity Score" : 1
}
new_row14 = {
    "Date" : "24/04/2026",
    "Study Hours" : 0,
    "Sleep Hours" : 7,
    "Screen Time" : 6,
    "Mood(1-5)" : 0,
    "Productivity Score" : 0
}
new_row15 = {
    "Date" : "25/04/2026",
    "Study Hours" : 3,
    "Sleep Hours" : 5,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 2
}
new_row16 = {
    "Date" : "26/04/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 5,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 1
}
new_row17 = {
    "Date" : "27/04/2026",
    "Study Hours" : 5,
    "Sleep Hours" : 8,
    "Screen Time" : 10,
    "Mood(1-5)" : 2,
    "Productivity Score" : 6
}
new_row18 = {
    "Date" : "28/04/2026",
    "Study Hours" : 1,
    "Sleep Hours" : 4,
    "Screen Time" : 9,
    "Mood(1-5)" : 2,
    "Productivity Score" : 5
}
new_row19 = {
    "Date" : "29/04/2026",
    "Study Hours" : 3,
    "Sleep Hours" : 3,
    "Screen Time" : 8,
    "Mood(1-5)" : 2,
    "Productivity Score" : 7
}
new_row20 = {
    "Date" : "30/04/2026",
    "Study Hours" : 5,
    "Sleep Hours" : 8,
    "Screen Time" : 7,
    "Mood(1-5)" : 4,
    "Productivity Score" : 10
}
new_row21 = {
    "Date" : "01/05/2026",
    "Study Hours" : 5,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 3,
    "Productivity Score" : 9
}
new_row22 = {
    "Date" : "02/05/2026",
    "Study Hours" : 4,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 5,
    "Productivity Score" : 10   
}
new_row23 = {
    "Date" : "03/05/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 1
}
new_row24 = {
    "Date" : "04/05/2026",
    "Study Hours" : 3,
    "Sleep Hours" : 6,
    "Screen Time" : 6,
    "Mood(1-5)" : 4,
    "Productivity Score" : 5
}
new_row25 = {
    "Date" : "05/05/2026",
    "Study Hours" : 2,
    "Sleep Hours" : 8,
    "Screen Time" : 6,
    "Mood(1-5)" : 2,
    "Productivity Score" : 1
}

df = pd.DataFrame(data)
df.loc[len(df)] = new_row
df.loc[len(df)] = new_row1
df.loc[len(df)] = new_row2
df.loc[len(df)] = new_row3
df.loc[len(df)] = new_row4
df.loc[len(df)] = new_row5
df.loc[len(df)] = new_row6
df.loc[len(df)] = new_row7
df.loc[len(df)] = new_row8
df.loc[len(df)] = new_row9
df.loc[len(df)] = new_row10
df.loc[len(df)] = new_row11
df.loc[len(df)] = new_row12
df.loc[len(df)] = new_row13
df.loc[len(df)] = new_row14
df.loc[len(df)] = new_row15
df.loc[len(df)] = new_row16
df.loc[len(df)] = new_row17
df.loc[len(df)] = new_row18
df.loc[len(df)] = new_row19
df.loc[len(df)] = new_row20
df.loc[len(df)] = new_row21
df.loc[len(df)] = new_row22
df.loc[len(df)] = new_row23
df.loc[len(df)] = new_row24
df.loc[len(df)] = new_row25

df.to_csv('study_log.csv', index=False)

df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

print(df.info())