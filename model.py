import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

df = pd.read_csv('C:\student_study&productivity analysis\study_log.csv')
df.columns = df.columns.str.lower().str.replace(" ","_")

X = df[["study_hours","sleep_hours","screen_time","mood"]]
y = df["Productivity_score"]

#split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

#model
model = LinearRegression()
model.fit(X_train,y_train)             

#prediction
y_pred = model.predict(X_test)

print("Predicted values:", y_pred)
print("Model Coefficients:",model.coef_)

def give_suggestions(study, sleep, screen):
    
    if sleep < 6:
        print("Low sleep reducing your Productivity and Health")
        
    if screen > 4:
        print("High Screen time detected, try reducing it!")
        
    if study > 6:
        print("Slow down buddy,Overstudying reduce efficiency")
        
    if 6 <= sleep <= 8 and study >= 4:
        print("You are in a optimal productivity zone")
        
study = float(input("Enter study hours: "))
sleep = float(input("Enter sleep hours: "))
screen = float(input("Enter screen time: "))

prediction = model.predict([[study, sleep, screen]])

print("Predicted Productivity : ",prediction[0])

give_suggestions(study, sleep, screen)
