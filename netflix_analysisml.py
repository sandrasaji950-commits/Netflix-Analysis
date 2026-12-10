import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

data=pd.read_csv('netflix_titles.csv')
#print(data.columns)


#1 -random forest classifer,predict type for a title released in 2020 with an encoded rating of 5

# df=data[['release_year','rating','type']].dropna()
# le_type=LabelEncoder()
# le_rating=LabelEncoder()
# df['type']=le_type.fit_transform(df['type'])
# df['rating']=le_rating.fit_transform(df["rating"])

# x=df[['release_year','rating']]
# y=df['type']

# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
# model=RandomForestClassifier()
# model.fit(x_train,y_train)

# y_pred=model.predict(x_test)
# pred=model.predict(pd.DataFrame([[2020,5]],columns=["release_year","rating"]))
# result=le_type.inverse_transform(pred)

# print("predicted type:",result[0])
# print("accuracy:",accuracy_score(y_test,y_pred))

#14--print accuracy and predict the rating for movie released in 2020

# df=data[["type",'release_year','rating']]
# le_type=LabelEncoder()
# le_rating=LabelEncoder()
# df['type']=le_type.fit_transform(df['type'])
# df['rating']=le_rating.fit_transform(df['rating'])

# x=df[['type','release_year']]
# y=df['rating']
# x_train,x_test,y_train,y_test=train_test_split(x,y,random_state=42,test_size=0.2)

# model=DecisionTreeClassifier()
# y_pred=model.fit(x_train,y_train)

# pred=model.predict(x_test)
# MOVIE_CODE=le_type.transform(["Movie"])[0]
# prediction=model.predict(pd.DataFrame([[MOVIE_CODE,2020]],columns=['type','release_year']))
# result=le_rating.inverse_transform(prediction)

# print('accuracy',accuracy_score(y_test,pred))
# print("predicted rating",result[0])


#15---genre prediction

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import warnings 
warnings.filterwarnings('ignore')

# Select columns and remove missing values
# df = data[['description', 'listed_in']].dropna()
# df['listed_in'] = df['listed_in'].str.split(',').str[0].str.strip()
# # Input and output
# x = df['description']
# y = df['listed_in']

# # Split dataset
# x_train, x_test, y_train, y_test = train_test_split(
#     x, y, random_state=42, test_size=0.2
# )

# # Convert text into numerical features
# vect = CountVectorizer(stop_words='english')

# x_train = vect.fit_transform(x_train)
# x_test = vect.transform(x_test)

# # Create and train model
# model = MultinomialNB()
# model.fit(x_train, y_train)

# # Predict a new description
# test = vect.transform([
#     'A detective investigates a mysterious murder case'
# ])

# pred = model.predict(test)

# # Display results
# print('Predicted genre:', pred[0])

# # Calculate accuracy
# y_pred = model.predict(x_test)
# print('Accuracy:', accuracy_score(y_test, y_pred))

#Q16. Release period classification: Create a new column year_group where years before 2000 are "old",
# 2000 to 2014 are "modern", and 2015 onward are "recent". 
# Train a Decision Tree to predict year_group from rating. 
# Print the accuracy and the prediction for an encoded rating of 3.

# data=data[['release_year','rating']].dropna()

# def year_group(x):
#     if x<2000:
#         return 'old'
#     elif x<2015:
#         return 'modern'
#     else:
#         return 'recent'
# data['year_group']=data['release_year'].apply(year_group)

# le_year=LabelEncoder()
# le_rating=LabelEncoder()

# data['year_group']=le_year.fit_transform(data['year_group'])
# data['rating']=le_rating.fit_transform(data['rating'])

# x=data[['rating']]
# y=data['year_group']
# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

# model=DecisionTreeClassifier()
# model.fit(x_train,y_train)

# pred=model.predict(pd.DataFrame([[3]],columns=['rating']))
# result=le_year.inverse_transform(pred)

# print("prediction year group",result[0])
# y_pred=model.predict(x_test)
# print("accuracy",accuracy_score(y_test,y_pred))

#17----country prediction

df=data[['description','country']].dropna()
x=df['description']
y=df['country']

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
cv=CountVectorizer()
x_train=cv.fit_transform(x_train)
x_test=cv.transform(x_test)

model=MultinomialNB()
model.fit(x_train,y_train)

predict=cv.transform(['A young journalist is forced into a life of crime to save his family'])
prediction=model.predict(predict)
print('predicted country:',prediction[0])
y_pred=model.predict(x_test)
print("accuracy",accuracy_score(y_test,y_pred))