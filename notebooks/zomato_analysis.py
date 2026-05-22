import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
df = pd.read_csv("data/zomato.csv")

# Show first 5 rows
print(df.head())

# Show dataset shape
print(df.shape)

# Show column names
print(df.columns)

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Basic statistics
print(df.describe())
# Top cities by restaurant count
df.drop("Unnamed: 0", axis=1, inplace=True)
top_cities = df["area"].value_counts().head(10)
print(top_cities)
print(df['cuisines type'].value_counts().head(10))
print(df['rate (out of 5)'].describe())
print(df['online_order'].value_counts())
print(df['table booking'].value_counts())

#### data cleaning part ####

print(df.isnull().sum())
# Check unique rating values
print(df['rate (out of 5)'].unique())
# Remove invalid ratings
df = df[df['rate (out of 5)'] != 'NEW']
df = df[df['rate (out of 5)'] != '-']

# Convert to float
df['rate (out of 5)'] = df['rate (out of 5)'].astype(float)

### making 3d visualization for restaurant analytics

fig = px.scatter_3d(
    df,
    x='avg cost (two people)',
    y='rate (out of 5)',
    z='num of ratings',
    color='online_order',
    hover_name='restaurant name',
    title='3D Restaurant Analytics'
)

fig.show()
top_areas = df['area'].value_counts().head(10)

fig = px.bar(
    x=top_areas.index,
    y=top_areas.values,
    color=top_areas.values,
    title='Top Restaurant Areas',
    labels={'x':'Area', 'y':'Number of Restaurants'}
)

fig.show()
# TOP CUISINES GRAPH
top_cuisines = df['cuisines type'].value_counts().head(10)

fig = px.bar(
    x=top_cuisines.index,
    y=top_cuisines.values,
    color=top_cuisines.values,
    title='Most Popular Cuisines'
)

fig.update_layout(xaxis_tickangle=-45)

fig.show()
# RATINGS DISTRIBUTION
fig = px.histogram(
    df,
    x='rate (out of 5)',
    nbins=20,
    title='Restaurant Ratings Distribution'
)
fig.show()
# ONLINE ORDER PIE CHART
fig = px.pie(
    df,
    names='online_order',
    title='Online Order Availability'
)

fig.show()
print(df['rate (out of 5)'].describe())
top_rated = df.sort_values(by='rate (out of 5)', ascending=False)
##Top Rated Restaurants
print(top_rated[['restaurant name', 'rate (out of 5)']].head(10))
#Expensive Restaurants
expensive = df.sort_values(by='avg cost (two people)', ascending=False)

print(expensive[['restaurant name', 'avg cost (two people)']].head(10))
#####Most Common Restaurant Types
print(df['restaurant type'].value_counts().head(10))

#op Restaurant Areas Visualization
top_areas = df['area'].value_counts().head(10)

plt.figure(figsize=(10,5))
sns.barplot(x=top_areas.index, y=top_areas.values)

plt.title("Top Restaurant Areas")
plt.xticks(rotation=45)
plt.show()
#Most Popular Cuisine Types
top_cuisines = df['cuisines type'].value_counts().head(10)

plt.figure(figsize=(12,5))
sns.barplot(x=top_cuisines.index, y=top_cuisines.values)

plt.title("Most Popular Cuisines")
plt.xticks(rotation=75)
plt.show()
#Ratings Distribution
plt.figure(figsize=(8,5))

sns.histplot(df['rate (out of 5)'], bins=20)

plt.title("Restaurant Ratings Distribution")
plt.show()
#Online Order Trend
online_orders = df['online_order'].value_counts()

plt.figure(figsize=(5,5))
plt.pie(online_orders.values, labels=online_orders.index, autopct='%1.1f%%')

plt.title("Online Order Availability")
plt.show()
#Relationship Between Cost and Rating
plt.figure(figsize=(8,5))

sns.scatterplot(
    x=df['avg cost (two people)'],
    y=df['rate (out of 5)']
)

plt.title("Cost vs Rating")
plt.show()
# find cheapest with highly rated restaurants
cheap_best = df[
    (df['rate (out of 5)'] >= 4.0) &
    (df['avg cost (two people)'] <= 500)
]

print(
    cheap_best[
        ['restaurant name', 'rate (out of 5)', 'avg cost (two people)']
    ].head(10)
)
#Does Online Ordering Improve Ratings?
online_rating = df.groupby('online_order')['rate (out of 5)'].mean()

print(online_rating)
#Average Cost by Restaurant Type
restaurant_cost = df.groupby('restaurant type')['avg cost (two people)'].mean()

print(restaurant_cost.sort_values(ascending=False).head(10))

#Top Rated Cuisine Types
top_cuisine_rating = df.groupby('cuisines type')['rate (out of 5)'].mean()

print(top_cuisine_rating.sort_values(ascending=False).head(10))
#Correlation Heatmap
numeric_df = df.select_dtypes(include=['float64', 'int64'])

corr = numeric_df.corr()

fig = px.imshow(
    corr,
    text_auto=True,
    title='Correlation Heatmap'
)

fig.show()

#find best areas for food bussiness
area_analysis = df.groupby('area').agg({
    'rate (out of 5)': 'mean',
    'restaurant name': 'count'
})

area_analysis.columns = ['average_rating', 'restaurant_count']

print(
    area_analysis.sort_values(
        by='average_rating',
        ascending=False
    ).head(10)
)

#resturant recommendation
recommended = df[
    (df['rate (out of 5)'] >= 4.2) &
    (df['num of ratings'] > 1000)
]

print(
    recommended[
        ['restaurant name', 'rate (out of 5)', 'num of ratings']
    ].head(10)
)
# preimium resturant analysis

premium = df[
    df['avg cost (two people)'] > 1500
]

print(
    premium[
        ['restaurant name', 'avg cost (two people)', 'rate (out of 5)']
    ].head(10)
)
# built KPI matrics
