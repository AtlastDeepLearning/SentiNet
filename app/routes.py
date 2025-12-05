from flask import Blueprint, render_template, jsonify
from app.traffic_generator import traffic_system

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/api/start')
def start_simulation():
    traffic_system.start()
    return jsonify({'status': 'started'})

@main.route('/api/stop')
def stop_simulation():
    traffic_system.stop()
    return jsonify({'status': 'stopped'})

@main.route('/api/data')
def get_data():
    data = traffic_system.get_latest_traffic()
    return jsonify(data)
