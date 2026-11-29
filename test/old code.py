"""
chart4 = alt.Chart(df).mark_boxplot(extent=1.5,outliers=False).encode(
    x=alt.X("Region:N",title="Region",axis=alt.Axis(labelAngle=0)),
    y=alt.Y("GDP Growth_percent", title="GDP Growth (%)"),
    color=alt.Color('Region:N', legend=None),
    tooltip=["Region:N"],
).properties(
    width=300,
    height=300,
    title='GDP Growth by Region'
)
"""
"""
chart5 = alt.Chart(df).mark_point().encode(
    x=alt.X("Area_km2:Q", title="Land Area (Km^2)",  scale=alt.Scale(type="log")),
    y=alt.Y("GDP_billionUSD:Q", title="GDP (Billion USD)", scale=alt.Scale(type="log")),
    color=alt.Color('Region:N', legend=None),
    tooltip=["Name",
            "Region",
            "GDP_billionUSD",
            "Area_km2"]
).properties(
    width=300,
    height=300,
    title='GDP vs Landmass',

)
"""

"""
chart6 = alt.Chart(df).mark_point().encode(
    x=alt.X("GDP Growth_percent:Q", title="GDP Growth (%)", scale=alt.Scale(domain=[-5, 12], clamp=True)),
    y=alt.Y("Employment Rate_percent", title="Employment Rate",scale=alt.Scale(domain=[65, 100])),
    color=alt.Color('Region:N', legend=None),
    tooltip=["Name",
            "Region",
            "GDP Growth_percent",
            "Employment Rate_percent"]
).properties(
    width=300,
    height=300,
    title='Employment Rate vs GDP Growth Rate',

)

chart6.save("chart6.html")
"""