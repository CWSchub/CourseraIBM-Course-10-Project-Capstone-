# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px


url='https://raw.githubusercontent.com/Hamed-Hasan/Data-Science-Capstone-SpaceXLaunchAnalysis/main/spacex_launch_dash.csv'
csv=pd.read_csv(url)

csv.to_csv('spacex_launch_dash.csv',index=False)

# Read the airline data into pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()
launch_sites=spacex_df['Launch Site'].unique()
launch_sites=spacex_df['Launch Site'].unique()
options1=[{'label':'All Sites','value':'All'}]
options1.extend([{'label':label,'value':label} for label in launch_sites])
# Create a dash application
app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[html.H1('SpaceX Launch Records Dashboard',
                                        style={'textAlign': 'center', 'color': '#503D36',
                                               'font-size': 40}),
                                # TASK 1: Add a dropdown list to enable Launch Site selection
                                # The default select value is for ALL sites
                                dcc.Dropdown(id='site-dropdown',
                                            options=options1,
                                            value='ALL',
                                            placeholder='Placeholder here',
                                            searchable=True
                                            ),
                        
                                html.Br(),

                                # TASK 2: Add a pie chart to show the total successful launches count for all sites
                                # If a specific launch site was selected, show the Success vs. Failed counts for the site
                                html.Div(dcc.Graph(id='success-pie-chart')),
                                html.Br(),

                                html.P("Payload range (Kg):"),
                                # TASK 3: Add a slider to select payload range
                                dcc.RangeSlider(id='payload-slider',
                                min=0,
                                max=10000,
                                step=1000,
                                value=[min_payload,max_payload]),

                                # TASK 4: Add a scatter chart to show the correlation between payload and launch success
                                html.Div(dcc.Graph(id='success-payload-scatter-chart')),
                                html.Br()
                                ])



# TASK 2:
# Add a callback function for `site-dropdown` as input, `success-pie-chart` as output
# Function decorator to specify function input and output
@app.callback(Output(component_id='success-pie-chart', component_property='figure'),
              Input(component_id='site-dropdown', component_property='value'))
def get_pie_chart(entered_site):
    
    if entered_site == 'All':
        filtered_df = spacex_df.loc[spacex_df['class']==1,['Launch Site','class']]
        fig = px.pie(filtered_df, values='class', 
        names='Launch Site', 
        title='Successful Launches')
    
        
    else:
        filtered_df = spacex_df.loc[spacex_df['Launch Site']==entered_site,['Launch Site','class']]
        filtered_df['Outcome']=filtered_df['class'].map({1:'Success',0:'Failure'}) 
        fig = px.pie(filtered_df, names='Outcome',
        title=f'Success Rate for {entered_site}')
    return fig

        # return the outcomes piechart for a selected site
# TASK 4:
# Add a callback function for `site-dropdown` and `payload-slider` as inputs, `success-payload-scatter-chart` as output
@app.callback(Output(component_id='success-payload-scatter-chart',component_property='figure'),
              [Input(component_id='site-dropdown',component_property='value'),
              Input(component_id='payload-slider',component_property='value')])

def get_scatter_plot(entered_site,entered_payload):
    if entered_site == 'All':
        scatter_df=spacex_df.loc[spacex_df['Payload Mass (kg)'].between(*entered_payload),:]
        fig = px.scatter(scatter_df,
        x='Payload Mass (kg)',
        y='class',
        color='Booster Version Category',
        title='Correlation between Payload and Success for all Sites')
    else:
        scatter_df=spacex_df.loc[(spacex_df['Launch Site']==entered_site) & (spacex_df['Payload Mass (kg)'].between(*entered_payload)),:]
        fig = px.scatter(scatter_df,
        x='Payload Mass (kg)',
        y='class',
        color='Booster Version Category',
        title=f'Correlation between Payload and Success for {entered_site}')
    
    return fig
# Run the app
if __name__ == '__main__':
    app.run()
