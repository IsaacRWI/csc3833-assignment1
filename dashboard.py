import pandas as pd
import altair as alt
from vega_datasets import data

from test.test import catColor

df = pd.read_csv("country_economics_data.csv")

catSelection = alt.selection_point(
    fields=["Region"],
    bind="legend"
)

catColor = alt.condition(
    catSelection,
    alt.Color("Region:N"),
    alt.value("lightgray")
)


chart1 = (alt.Chart(df).mark_point().encode(
    color=catColor,
        tooltip=[
            "Name",
            "Region",
            "Interest Rate_percent",
            "Jobless Rate_percent"
        ]
    ).add_params(
        catSelection
    ))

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
df["Employment Rate_percent"] = 100 - df["Jobless Rate_percent"]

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


chart4.save("chart4.html")

# chart2 = chart1.encode(x="Jobless Rate_percent", y="Interest Rate_percent")
chart3 = chart1.encode(x=alt.X("Jobless Rate_percent", title="Jobless Rate (%)"),
                       y=alt.Y("Interest Rate_percent", title="Interest Rate (%)"))
chart5 = chart1.encode(x=alt.X("Area_km2:Q", title="Land Area (Km^2)",  scale=alt.Scale(type="log")),
    y=alt.Y("GDP_billionUSD:Q", title="GDP (Billion USD)", scale=alt.Scale(type="log")))



countries = alt.topo_feature(data.world_110m.url, "countries")


#Grey background map displaying all countries
backgroundMap = alt.Chart(countries).mark_geoshape(
    fill='lightgray',
    stroke='white'
).properties(
    width=800,
    height=500,
    title="Inflation Rate by Country"
).project('equirectangular')
#Display all map layers
alt.layer(
    backgroundMap
)

# Choropleth map coloured by water quality
choropleth = alt.Chart(countries).mark_geoshape(
    stroke='white'
).encode(
    color=alt.Color(
        'Inflation Rate_percent:Q',
        title='Inflation Rate By Country',
        scale=alt.Scale(scheme='cividis',reverse=True),
    ),
    tooltip=[
        alt.Tooltip('Name:N', title='Country'),
        alt.Tooltip('Inflation Rate_percent:Q', title='Inflation Rate (%)')
    ]
).transform_lookup(
    lookup='id',
    from_=alt.LookupData(
        df,
        'ID',
        ['Name', 'Inflation Rate_percent']
    )
).properties(
    width=800,
    height=500
).project('equirectangular')

# Combine map layers
mapChart = alt.layer(
    backgroundMap,
    choropleth
)


lowe = alt.hconcat(chart5, chart6, )




final = alt.vconcat(chart4, chart3).resolve_legend(
    color='independent'
)
mapChart = alt.vconcat(mapChart, chart5).resolve_legend(
    color='independent')

final = alt.hconcat(mapChart, final).resolve_legend(
    color='independent'
)

final.save("final.html")
