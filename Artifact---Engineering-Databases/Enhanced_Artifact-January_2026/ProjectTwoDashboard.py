# Cody Joens
# ProjectTwoDashboard.py
# View/Controller for full stack interactive dashboard

# Revised Jan, 2026 - enhancements for ePortfolio and CS Capstone
# MongoDB database moved to cloud // Additional functionality added to dashboard
# Cleaned up messy library import section, added additional comments explaining
# functionality, respaced code blocks for readability, removed hardcoded connection variables,
# added a try/exception catch for missing logo,added html structure and UI enhancements to support new functionality,
# adjusted data table to support new multi-select functionality, added pop-up window for add record,
# greatly altered callbacks to support new functionalities, updated execution block for
# compatibility with plans to containerize using Docker

# Setup Dash
from dash import Dash, dcc, html, dash_table, Output, Input, State, callback_context  # consolidate dash imports for cleanliness
import dash_leaflet as dl  # interactive map
import plotly.express as px  # charts/graphs
import pandas as pd  # plotting
import base64  # encoding for image logo
from AnimalShelter import AnimalShelter  # CRUD module
from bson.objectid import ObjectId  # MongoDB unique ID

# Initialize database connection using AnimalShelter class
db = AnimalShelter()

#########################
# Dashboard Layout / View
#########################

# Initialize Dash app
app = Dash(__name__)

# Add client logo to dashboard
image_filename = 'GS_Logo.png'  # logo filename
try:
    encoded_image = base64.b64encode(open(image_filename, 'rb').read())
except FileNotFoundError:
    encoded_image = ""  # prevent crash if logo not found

# User Interface
app.layout = html.Div([
    # Header
    html.Center(html.B(html.H1('Grazioso Salvare Dashboard by Cody Joens'))),

    # Display image
    html.Div(
        html.Img(src='data:image/png;base64,{}'.format(encoded_image.decode()), style={'width': '200px', 'height': 'auto'}), style={'textAlign': 'center'}),
    html.Hr(),

    # Drop-down menu for filtering data table
    html.Div([
        html.Label("Rescue Type Data Filter:", style={'fontWeight': 'bold', 'marginRight': '10px'}),
        dcc.Dropdown(
            id='filter-dropdown',
            options=[
                {'label': 'Water Rescue', 'value': 'WATER'},
                {'label': 'Mountain or Wilderness Rescue', 'value': 'MOUNTAIN'},
                {'label': 'Disaster or Individual Tracking', 'value': 'DISASTER'},
                {'label': 'RESET FILTER', 'value': 'RESET'}
            ],
            value='RESET', style={'width': '250px'}
        ),

        # New CRUD
        html.Div([
            html.Button("Add New Record", id="add-btn", n_clicks=0),  # Add button
            html.Button("Delete Selected Records", id="delete-btn", n_clicks=0),  # Delete button
            # Drop-down to update multiple outcomes
            dcc.Dropdown(
                id="multi-outcome",
                # Show menu options
                options=[{'label': i, 'value': i} for i in ['New Intake', 'Transfer', 'Adopotion', 'Return to Owner', 'Euthanasia', 'Died']],
                # Display action
                placeholder="Update Outcomes for Selected Records", style={'width': '400px'}
            ),
            html.Button("Confirm Outcomes Update", id="update-btn", n_clicks=0)  # Update button
        ], style={'display': 'flex', 'gap':  '15px', 'alignItems': 'center', 'marginLeft': 'auto'})
    ], style={'display': 'flex', 'alignItems': 'center', 'padding': '10px'}),

    html.Hr(),

    # Data Table to display MongoDB records
    dash_table.DataTable(
        id='datatable-id',
        columns=[],  # to be populated by callback
        data=[],  # to be populated by callback
        row_selectable="multi",  # select multiple rows for new update/delete mechanisms
        selected_rows=[],  # list to hold selected rows
        page_size=25,  # show 25 records per page
        filter_action="native",  # table filtering
        sort_action="native",  # table sorting
    ),

    # New pop-up window for adding records to database
    html.Div(id='add-window', style={'display': 'none', 'position': 'fixed', 'zIndex': 100, 'left': 0, 'top': 0, 'width': '100%', 'height': '100%', 'backgroundColor': 'rgba(0,0,0,0.5)'}, children=[
        html.Div(style={'margin': '5% auto', 'padding': '20px', 'width': '40%', 'borderRadius': '10px', 'backgroundColor': 'white', 'border': '2px solid #333'}, children=[
            html.H3("Add New Record"),  # header
            # Input fields for database
            dcc.Input(id='id', placeholder='Animal ID', style={'width': '90%', 'margin': '5px'}),
            dcc.Input(id='type', placeholder='Animal Type', style={'width': '90%', 'margin': '5px'}),
            dcc.Input(id='breed', placeholder='Breed', style={'width': '90%', 'margin': '5px'}),
            dcc.Dropdown(id='outcome', options=[{'label': i, 'value': i} for i in ['New Intake', 'Transfer', 'Adopotion', 'Return to Owner', 'Euthanasia', 'Died']], placeholder="Outcome"),
            dcc.Dropdown(id='sex', options=[{'label': i, 'value': i} for i in ['Intact Male', 'Intact Female', 'Neutered Male', 'Spayed Female', 'Unknown']], placeholder="Sex"),
            dcc.Input(id='age_weeks', placeholder='Age in Weeks', type='number', style={'width': '90%', 'margin': '5px'}),
            dcc.Input(id='lat', placeholder='Latitude', type='number', style={'width': '45%', 'margin': '5px'}),
            dcc.Input(id='long', placeholder='Longitude', type='number', style={'width': '45%', 'margin': '5px'}),
            html.Br(),
            html.Button("Commit", id="commit-btn", n_clicks=0),
            html.Button("Cancel", id="cancel-btn", n_clicks=0, style={'marginLeft': '10px'})
        ])
    ]),

    # Set Graph and Map side-by-side
    html.Div(className='row', style={'display': 'flex'}, children=[
        html.Div(id='graph-id', className='col s12 m6'),
        html.Div(id='map-id', className='col s12 m6')
    ])
])


#############################################
# Interaction Between Components / Controller
#############################################

# Toggle pop-up window for adding records to database
@app.callback(
    Output('add-window', 'style'),
    [Input('add-btn', 'n_clicks'), Input('cancel-btn', 'n_clicks')],
    prevent_initial_call=True  # parameter to prevent window from displaying at startup
)
# Method to toggle pop-up window
def toggle_window(*args):
    # determine what triggered the callback to toggle window
    trigger = callback_context.triggered[0]['prop_id'].split('.')[0]  # split prop_id as add-btn/cancel-btn . n_clicks - assign to trigger
    # display window if add-btn was clicked, else (if cancel-btn clicked) hide window
    return {'display': 'block', 'position': 'fixed', 'zIndex': 100, 'left': 0, 'top': 0, 'width': '100%', 'height': '100%'} if trigger == "add-btn" else {'display': 'none'}


# New CRUD functionality and Dashboard
@app.callback(
    [Output('datatable-id', "data"), Output('datatable-id', "columns"), Output('datatable-id', "selected_rows")],
    [Input('filter-dropdown', 'value'),
        Input('commit-btn', 'n_clicks'),
        Input('delete-btn', 'n_clicks'),
        Input('update-btn', 'n_clicks')],
    # Remember state of data table fields for actions
    [State('datatable-id', 'selected_row_ids'),
     State('multi-outcome', 'value'),
     State('id', 'value'), State('type', 'value'),
     State('breed', 'value'), State('outcome', 'value'),
     State('sex', 'value'), State('age_weeks', 'value'),
     State('lat', 'value'), State('long', 'value')],
)
# Method to update dashboard
def update_dashboard(filter_value, add, delete, update, selected_ids, multi_outcome, aid, animal_type, breed, outcome, sex, age_weeks, lat, long):  # pass arguments
    # Determine what triggered the callback - CRUD function or filter-dropdown
    trigger = callback_context.triggered[0]['prop_id'].split('.')[0] if callback_context.triggered else 'filter-dropdown'

    # Add record
    if trigger == 'commit-btn' and aid:
        db.create({"animal_id": aid, "animal_type": animal_type, "breed": breed, "outcome_type": outcome, "sex_upon_outcome": sex, "age_upon_outcome_in_weeks": age_weeks, "location_lat": lat, "location_long": long})

    # Delete record(s)
    elif trigger == 'delete-btn' and selected_ids:
        id_objs = [ObjectId(i) for i in selected_ids]  # convert string back to ObjectId for MongoDB; string conversion was necessary for selection logic
        db.delete({"_id": {"$in": id_objs}}, multiple=True)

    # Update record(s)
    elif trigger == 'update-btn' and selected_ids and multi_outcome:
        id_objs = [ObjectId(i) for i in selected_ids]  # convert string back to ObjectId for MongoDB; string conversion was necessary for selection logic
        db.update({"_id": {"$in": id_objs}}, {"outcome_type": multi_outcome}, multiple=True)

    # Set up filter queries
    query = {}  # return all records
    # Water rescue query
    if filter_value == 'WATER':
        query = {"breed": {"$in": ["Labrador Retriever Mix", "Chesapeake Bay Retriever", "Newfoundland"]}, "sex_upon_outcome": "Intact Female", "age_upon_outcome_in_weeks": {"$lte": 156, "$gte": 26}}
    # Mountain rescue query
    elif filter_value == 'MOUNTAIN':
        query = {"breed": {"$in": ["German Shephard", "Alaskan Malamute", "Old English Sheepdog", "Siberian Husky", "Rottweiler"]}, "sex_upon_outcome": "Intact Male", "age_upon_outcome_in_weeks": {"$lte": 156, "$gte": 26}}
    # Disaster rescue query
    elif filter_value == 'DISASTER':
        query = {"breed": {"$in": ["Doberman Pinscher", "German Shephard", "Golden Retriever", "Bloodhound", "Rottweiler"]}, "sex_upon_outcome": "Intact Male", "age_upon_outcome_in_weeks": {"$lte": 300, "$gte": 20}}

    # Clear Checkboxes
    reset_selection = []

    # Refresh data table
    data = db.read(query)

    # Set columns
    all_columns = ['age_upon_outcome', 'animal_id', 'animal_type', 'breed', 'color', 'date_of_birth', 'datetime', 'monthyear', 'name', 'outcome_subtype', 'outcome_type', 'sex_upon_outcome', 'location_lat', 'location_long', 'age_upon_outcome_in_weeks']
    columns = [{"name": i, "id": i} for i in all_columns]

    return data, columns, reset_selection


# Graph to show breed breakdown
@app.callback(
    Output('graph-id', "children"),
    [Input('datatable-id', "derived_virtual_data")])
# Method to update graph
def update_graphs(viewData):
    if not viewData:
        return []
    # Convert viewData to DataFrame
    df = pd.DataFrame(viewData)
    # Create pie chart
    pie_chart = px.pie(df, names='breed', title='Percentage of Each Breed')
    return [dcc.Graph(figure=pie_chart)]


# Map showing geolocation based on table selection
@app.callback(
    Output('map-id', "children"),
    [Input('datatable-id', "derived_virtual_data"),
     Input('datatable-id', "derived_virtual_selected_rows")])
# Method to update map
def update_map(viewData, index):
    # if no data or selection, default to Austin, TX per Grazioso Salvare request
    if not viewData or not index:
        # Austin TX is at [30.75,-97.48]
        return [dl.Map(style={'width': '1000px', 'height': '500px'}, center=[30.75, -97.48], zoom=10, children=[dl.TileLayer()])]
    # Determine selected row to return in map
    display_row = viewData[index[0]]
    # Set map properties, uses latitude and longitude of selected row
    return [
        dl.Map(style={'width': '1000px', 'height': '500px'},
               center=[display_row['location_lat'], display_row['location_long']], zoom=12, children=[
                dl.TileLayer(),
                dl.Marker(position=[display_row['location_lat'], display_row['location_long']], children=[
                    dl.Tooltip(display_row.get('breed', 'Animal')),
                    dl.Popup([
                        html.H4("Animal Name"),
                        html.P(display_row.get('name', 'Unknown'))
                    ])
                ])
            ])
    ]


if __name__ == '__main__':
    # Run app through port 8080, 0.0.0.0 for docker container, turn debug off
    app.run(host='0.0.0.0', port=8080, debug=False)
