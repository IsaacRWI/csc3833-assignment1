import pandas as pd
import altair as alt
from vega_datasets import data

df = pd.read_csv("country_economics_data.csv")

brush = alt.selection_interval()

catSelection = alt.selection_point(
    fields=["Region"],
    bind="legend"
)
regionColors = alt.Scale(
    domain=["Africa", "Americas", "Asia", "Europe", "Oceania"],
    range=["#0072B2", "#E69F00", "#D55E00", "#009E73", "#CC79A7"]
)
catColor = alt.condition(
    catSelection,
    alt.Color("Region:N", scale=regionColors, legend=alt.Legend(
            title="Select a Region"
        )),
    alt.value("lightgray"),
)

catShape = alt.condition(
    catSelection,
    alt.Shape(
        "Region:N",
        ),
    alt.value("circle")
)

nonIntCatColor = alt.Color("Region:N", scale=alt.Scale(
        domain=["Africa", "Americas", "Asia", "Europe", "Oceania"],
        range=["#0072B2", "#E69F00", "#D55E00", "#009E73", "#CC79A7"]
    ),
    legend=None
)


chart1 = (alt.Chart(df).mark_point().encode(
    color=catColor,
    shape=alt.Shape("Region:N", legend=None),
    tooltip=[
            "Name",
            "Region",
            "Interest Rate_percent",
            "Jobless Rate_percent",
            "GDP_billionUSD",
            "Area_km2",
            "GDP Growth_percent",
            "Employment Rate_percent"
    ],opacity=alt.condition(
        brush,
        alt.value(1),
        alt.value(0.15)
    )
    ).add_params(
        catSelection,
        brush
    ))


"""
box and whisker chart
"""
chart4 = alt.Chart(df).mark_boxplot(extent=1.5,outliers=False).encode(
    x=alt.X("Region:N",title="Region",axis=alt.Axis(labelAngle=0)),
    y=alt.Y("GDP Growth_percent", title="GDP Growth (%)"),
    color=nonIntCatColor,
    tooltip=["Region:N"],
).properties(
    width=400,
    height=400,
    title='GDP Growth by Region'
)

df["Employment Rate_percent"] = 100 - df["Jobless Rate_percent"]



"""interactive scatter plots
working off of the practicals
"""
# chart2 = chart1.encode(x="Jobless Rate_percent", y="Interest Rate_percent")
chart3 = chart1.encode(x=alt.X("Jobless Rate_percent", title="Jobless Rate (%)", scale=alt.Scale(domain=[0,35])),
                       y=alt.Y("Interest Rate_percent", title="Interest Rate (%)")).properties(title="Interest Rate(%) vs Jobless Rate(%)")
chart5 = chart1.encode(x=alt.X("Area_km2:Q", title="Land Area (Km^2)",  scale=alt.Scale(type="log")),
    y=alt.Y("GDP_billionUSD:Q", title="GDP (Billion USD)", scale=alt.Scale(type="log"))).properties(title="GDP vs Landmass")
chart6 = chart1.encode(x=alt.X("GDP Growth_percent:Q", title="GDP Growth (%)", scale=alt.Scale(domain=[-5, 12], clamp=True)),
    y=alt.Y("Employment Rate_percent", title="Employment Rate",scale=alt.Scale(domain=[65, 100]))).properties(title="Employment Rate(%) vs GDP Growth(%)")

"""
pie chart
had to ask ai to help troubleshoot implementing labels on top of the pie chart
"""
pieData = alt.Chart(df).transform_aggregate(
    totalPopulation="sum(Population_millions)",
    groupby=["Region"]
).transform_joinaggregate(
    worldPopulation="sum(totalPopulation)"
).transform_calculate(
    populationPercentage="datum.totalPopulation / datum.worldPopulation * 100"
)

chart7 = (pieData.mark_arc().encode(
    theta = alt.Theta(
        "totalPopulation:Q",
        stack=True
    ),
    color = nonIntCatColor,
    tooltip = [
        alt.Tooltip("Region:N", title="Region"),
        alt.Tooltip("totalPopulation:Q", title="Population (millions)"),
        alt.Tooltip(
            "populationPercentage:Q",
            title="Share of World Population (%)",
            format=".2f",
            formatType="number"
    )

    ]
))
labels = pieData.mark_text(
    radius=120,
    size=12,
    color="black"
).encode(
    theta=alt.Theta(
        "totalPopulation:Q",
        stack=True,
        scale=alt.Scale(reverse=True)
    ),
    text=alt.Text("Region:N")
)
chart7 = alt.layer(
    chart7,
    labels
).properties(
    width=400,
    height=400,
    title="Global Population by Continent"
).resolve_scale(
    theta="independent"  # this line too so long to figure out, i had to go read documentation for it
)





countries = alt.topo_feature(data.world_110m.url, "countries")

"""
map chart
ripped from practical
"""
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

"""
nested concatenation 
"""
lower = alt.hconcat(chart5, chart6, chart3).resolve_legend(color="shared",
    shape="shared")

# lower.save("lower.html")

map1 = alt.vconcat(mapChart, lower).resolve_legend(shape="independent")

# map1.save("map1.html")

right_stack = alt.vconcat(chart7, chart4).resolve_legend(color="independent")

final = alt.hconcat(map1, right_stack).resolve_legend(color="independent", shape="independent").configure_axis(
    grid=False)

final.save("dashboard.html")