from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

class Data(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.Integer, nullable=False)

with app.app_context():
    db.create_all()

@app.route('/api/data', methods=['GET'])
def get_data():
    data = Data.query.all()
    return jsonify([{'id': d.id, 'value': d.value} for d in data])
@app.route('/api/data', methods=['POST'])
def add_data():
    value = request.json['value']
    new_data = Data(value=value)
    db.session.add(new_data)
    db.session.commit()
    return jsonify({'message':'Data added'}), 201
dash_app = dash.Dash(__name__, server=app, url_base_pathname='/dashboard/')
def serve_layout():
    with app.app_context():
        # This is the updated line to query only the last 3 values.
        # It orders by id in descending order (newest first) and takes the top 3.
        data = Data.query.order_by(Data.id.desc()).limit(4).all()
        # The data is returned in reverse order, so we need to reverse the list
        # to plot it correctly (oldest to newest among the last 3).
        data.reverse()
        df = pd.DataFrame([{'id': d.id, 'value': d.value} for d in data])
        
    if df.empty:
        df = pd.DataFrame({'id': [], 'value': []})
    fig = px.bar(df, x='id', y='value', title="Values")
    return html.Div([dcc.Graph(figure=fig)])

dash_app.layout=serve_layout

if __name__=='__main__':
    app.run(debug=True)
