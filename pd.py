import pandas as pd
'''pd.__version__
df = pd.DataFrame([11, 22, 33], columns=['Col_name'])
print(df)
print(type(df))'''
data = {
    'Name' : ['Ritik', 'Aman', 'Priya','Neha'],
    'Age' : [21, 23, 20, 22],
    'Marks' : [85, 90, 78, 88]
}
s = pd.DataFrame(data)
print(s)
s.rename(columns={'Marks' : 'Subject marks'}, inplace=True)
print(s)
a = s.shape
print(a)
b = s.columns
print(b)
c = s.info
print(c)
d = s.describe()
print(d)
s.to_csv('Test_data.csv',index=False)
load_s = pd.read_csv('Test_data.csv')
x = load_s
print(x)
y = s[['Name']]
print(y)
z = s[['Name','Age']]
print(z)
k = s.loc[s.Name == 'Ritik']
print(k)
m = s.loc[(s.Name=='Ritik') & (s.Age>=21)]
s_Age_filter = s[s['Age'] >= 21]
h = s_Age_filter
print(h)
n = s.iloc[0:2]
print(n)
o = s[(s['Age'] >= 21) & (s['Subject marks'] >= 85)]
print(o)
l = s.where(s['Age'] >= 23)
print(l)
elg = s.where(s['Age'] >= 22, other = 'Not eligible')
print(elg)
s['Team']= ['CEO','HR','CTO','DA']
print(s)
s = s.drop(s[s.Name == 'Neha'].index)
print(s)
d = s.drop(1, axis = 0)
print(d)
age = s.sort_values('Age')
print(age)
age1 = s.sort_values('Age', ascending=False)
print(age1)
s['DOJ'] = ['2024-01-01', '2024-01-15','2024-03-03']
print(s)
r = s['DOJ'].dtype
print(r)
t = s['DOJ'] = pd.to_datetime(s['DOJ'])
print(t)
u = s['DOJ'].dtype
print(u)
#T = s['DOJ'] + pd.Timedelta(days=90)
#print(T)
print(s)
K = s.isnull()
print(K)
