#James Van Dyk
#Pandas_lab.py

import pandas as pd


#CREATE
df = pd.read_csv('telco_churn.csv')

tempdict = {'col1': [1,2,3], 'col2': [4,5,6], 'col3': [7,8,9]}
dictdf = pd.DataFrame.from_dict(tempdict)

#READ
df.head()
df.tail()

df.columns
df.dtypes
df.describe()
df.describe(include='object')

df.State
df['International plan']
df[['State', 'International plan']]
df.State.unique()

df[df['International plan'] == 'No']
df[(df['International plan'] == 'No') & (df['Churn'] == False)]

df.iloc[14]
df.iloc[14, 0]
df.iloc[22:33]

state = df.copy()
state.set_index('State', inplace=True)
state.loc['OH']

#UPDATE
df.isnull().sum()
df.dropna(inplace=True)

df.drop('Area code', axis=1)

df['New Column'] = df['Total night minutes'] + df['Total intl minutes']
df.head()

df['New Column'] = 100
df.head()

df.iloc[0, -1] = 10
df.head()

df['Churn Binary'] = df['Churn'].apply(lambda x: 1 if x == True else 0)
df[df['Churn'] == True].head()

#DELETE/OUTPUT
df.to_csv('output.csv')

df.to_json()

df.to_html()

del df