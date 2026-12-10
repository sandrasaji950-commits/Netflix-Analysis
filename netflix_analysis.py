import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv("netflix_titles.csv")
#print(data.columns)
df=pd.read_csv("netflix_titles.csv")

# 4. Check data types of each column
# df.dtypes
# Answer: Shows datatype (int, float, object).
# Q5. Count Movies and TV Shows
# df['type'].value_counts()
# Answer: Displays count of Movies vs TV Shows.
# Q6. Find missing values in each column
# df.isnull().sum()
# Answer: Shows total missing values column-wise.
# Q7. Fill missing director values
# df['director'].fillna("Not Available", inplace=True)
# Answer: Replaces NULL values.
# Q8. Drop rows where date_added is missing
# df.dropna(subset=['date_added'], inplace=True)
# Answer: Removes rows with missing date_added.
# Q9. Find most common rating
# df['rating'].mode()
# Answer: Returns the most frequent rating.
# Q10. Count titles released each year
# df['release_year'].value_counts().sort_index()
# Answer: Number of titles per year.
# Q11. Filter movies released after 2018
# df[(df['type']=='Movie') & (df['release_year']>2018)]
# Answer: Returns recent movies only.
# Q12. Find unique countries
# df['country'].dropna().unique()
# Answer: Lists all unique countries.
#12. Find all unique countries present in the dataset.
# print(data['country'].unique())

#13 dentify the top 5 countries with the highest number of titles
# top_countries=data['country'].value_counts().head(5)
# print(top_countries)

#14  Convert the date_added column into datetime format
#data['date_added']=pd.to_datetime(data['date_added'],errors="coerce")
# print(data['date_added'])

#15 Extract the year from the date_added column and create a new column.
# data['date_added']=pd.to_datetime(data['date_added'],errors="coerce")
# data['date_YEAR']=data['date_added'].dt.year
# print(data['date_YEAR'])


#16  16. Find how many titles were added to Netflix each year.
#each=data.groupby('date_added').agg({'title':'count','date_added':'count'})
# each=data['date_added'].value_counts().sort_index()
# print(each)

#17. Identify TV Shows with more than 3 seasons
# seosons=data[data['duration'].str.contains("Season")&(data['duration'].str.extract('(\d+)').astype(int)[0]>3)]
# print(seosons)

#18   Remove duplicate records from the dataset
# data.drop_duplicates()
# print('succes')

#19  Group the data by type and find the average release year
# print(data.groupby('type')['release_year'].mean())
# year=data.groupby('type').agg({'release_year':'mean'})
# print(year)

#20  Create a new column that stores the length of each title.
# data['length']=data['title'].str.len()
# print(data['length'])
