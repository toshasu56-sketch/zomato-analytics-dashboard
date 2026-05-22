import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------
# PAGE CONFIG
# -------------------------

st.set_page_config(
    page_title="Zomato Analytics Dashboard",
    layout="wide"
)

# -------------------------
# CUSTOM CSS
# -------------------------

st.markdown("""
<style>

body {
    background-color: #0E1117;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.3);
}

h1 {
    color: #FF4B4B;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# LOAD DATA
# -------------------------

df = pd.read_csv("data/zomato.csv")

# -------------------------
# CLEAN DATA
# -------------------------

df.drop("Unnamed: 0", axis=1, inplace=True)

df = df[df['rate (out of 5)'] != 'NEW']
df = df[df['rate (out of 5)'] != '-']

df['rate (out of 5)'] = df['rate (out of 5)'].astype(float)

# Convert numeric columns
df['avg cost (two people)'] = pd.to_numeric(
    df['avg cost (two people)'],
    errors='coerce'
)

df['num of ratings'] = pd.to_numeric(
    df['num of ratings'],
    errors='coerce'
)

# -------------------------
# SIDEBAR FILTERS
# -------------------------

st.sidebar.header("Filter Restaurants")

selected_area = st.sidebar.selectbox(
    "Select Area",
    ['All'] + list(df['area'].dropna().unique())
)

selected_online = st.sidebar.selectbox(
    "Online Order",
    ['All'] + list(df['online_order'].dropna().unique())
)

search_restaurant = st.sidebar.text_input(
    "Search Restaurant"
)

# -------------------------
# FILTERING LOGIC
# -------------------------

filtered_df = df.copy()

if selected_area != 'All':
    filtered_df = filtered_df[
        filtered_df['area'] == selected_area
    ]

if selected_online != 'All':
    filtered_df = filtered_df[
        filtered_df['online_order'] == selected_online
    ]

if search_restaurant:
    filtered_df = filtered_df[
        filtered_df['restaurant name']
        .str.contains(search_restaurant, case=False)
    ]

# -------------------------
# TITLE
# -------------------------

st.title("🍽️ Zomato Restaurant Analytics Dashboard")

# -------------------------
# KPI SECTION
# -------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Restaurants",
    filtered_df.shape[0]
)

col2.metric(
    "Average Rating",
    round(filtered_df['rate (out of 5)'].mean(), 2)
)

col3.metric(
    "Top Cuisine",
    filtered_df['cuisines type'].mode()[0]
)

online_percentage = 0

if 'Yes' in filtered_df['online_order'].value_counts():
    online_percentage = round(
        (
            filtered_df['online_order']
            .value_counts(normalize=True)['Yes']
        ) * 100,
        2
    )

col4.metric(
    "Online Orders %",
    str(online_percentage) + "%"
)

# -------------------------
# TOP AREAS CHART
# -------------------------

top_areas = filtered_df['area'].value_counts().head(10)

fig = px.bar(
    x=top_areas.index,
    y=top_areas.values,
    color=top_areas.values,
    title="Top Restaurant Areas"
)

st.plotly_chart(fig, use_container_width=True)

# -------------------------
# TOP CUISINES CHART
# -------------------------

top_cuisines = (
    filtered_df['cuisines type']
    .value_counts()
    .head(10)
)

fig2 = px.bar(
    x=top_cuisines.index,
    y=top_cuisines.values,
    color=top_cuisines.values,
    title="Top Cuisine Types"
)

fig2.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# RATINGS DISTRIBUTION
# -------------------------

fig3 = px.histogram(
    filtered_df,
    x='rate (out of 5)',
    nbins=20,
    title='Ratings Distribution'
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------
# 3D ANALYTICS GRAPH
# -------------------------

fig3d = px.scatter_3d(
    filtered_df,
    x='avg cost (two people)',
    y='rate (out of 5)',
    z='num of ratings',
    color='online_order',
    hover_name='restaurant name',
    title='3D Restaurant Analytics'
)

st.plotly_chart(fig3d, use_container_width=True)
st.subheader("📋 Restaurant Explorer")

st.dataframe(
    filtered_df[
        [
            'restaurant name',
            'restaurant type',
            'rate (out of 5)',
            'avg cost (two people)',
            'online_order',
            'table booking',
            'area'
        ]
    ],
    use_container_width=True
)
# -------------------------
# DOWNLOAD FILTERED DATA
# -------------------------

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name='filtered_restaurants.csv',
    mime='text/csv'
)
# -------------------------
# TOP RATED RESTAURANTS
# -------------------------

st.subheader("⭐ Top Rated Restaurants")

top_restaurants = filtered_df.sort_values(
    by='rate (out of 5)',
    ascending=False
).head(10)

st.table(
    top_restaurants[
        [
            'restaurant name',
            'rate (out of 5)',
            'num of ratings',
            'avg cost (two people)'
        ]
    ]
)
# -------------------------
# AREA PERFORMANCE ANALYSIS
# -------------------------

st.subheader("📍 Area Performance Analysis")

area_rating = filtered_df.groupby('area')['rate (out of 5)'].mean()

fig_area = px.bar(
    x=area_rating.index,
    y=area_rating.values,
    color=area_rating.values,
    title="Average Ratings by Area"
)

fig_area.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(fig_area, use_container_width=True)
# -------------------------
# TOP CUISINE LEADERBOARD
# -------------------------

st.subheader("🍽️ Top Cuisine Types")

top_cuisine = (
    filtered_df['cuisines type']
    .value_counts()
    .head(10)
)

fig_cuisine = px.pie(
    names=top_cuisine.index,
    values=top_cuisine.values,
    title="Cuisine Market Share"
)

st.plotly_chart(fig_cuisine, use_container_width=True)
