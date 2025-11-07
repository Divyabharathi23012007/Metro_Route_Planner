from flask import Flask, request, jsonify, send_from_directory
import os
from metro_graph import MetroGraph

app = Flask(__name__, static_folder='.', static_url_path='')

# Enable CORS to allow requests from any origin
from flask_cors import CORS
CORS(app)

def initialize_metro_system():
    """Initialize the metro system with Chennai Metro data"""
    metro = MetroGraph()
    
    # Blue Line (Washermanpet to Airport)
    blue_line = [
        ("BL01", "Washermanpet", "Blue Line"),
        ("BL02", "Mannadi", "Blue Line"),
        ("BL03", "High Court", "Blue Line"),
        ("BL04", "Central", "Blue Line"),
        ("BL05", "Government Estate", "Blue Line"),
        ("BL06", "LIC", "Blue Line"),
        ("BL07", "Thousand Lights", "Blue Line"),
        ("BL08", "AG-DMS", "Blue Line"),
        ("BL09", "Teynampet", "Blue Line"),
        ("BL10", "Nandanam", "Blue Line"),
        ("BL11", "Saidapet", "Blue Line"),
        ("BL12", "Little Mount", "Blue Line"),
        ("BL13", "Guindy", "Blue Line"),
        ("BL14", "Alandur", "Blue Line"),
        ("BL15", "Nanganallur Road", "Blue Line"),
        ("BL16", "Meenambakkam", "Blue Line"),
        ("BL17", "Airport", "Blue Line")
    ]
    
    # Green Line (Central Metro to St. Thomas Mount)
    green_line = [
        ("GN01", "Central Metro", "Green Line"),
        ("GN02", "LIC", "Green Line"),
        ("GN03", "Thousand Lights", "Green Line"),
        ("GN04", "AG-DMS", "Green Line"),
        ("GN05", "Teynampet", "Green Line"),
        ("GN06", "Nandanam", "Green Line"),
        ("GN07", "Saidapet", "Green Line"),
        ("GN08", "Little Mount", "Green Line"),
        ("GN09", "Guindy", "Green Line"),
        ("GN10", "Alandur", "Green Line"),
        ("GN11", "Nanganallur Road", "Green Line"),
        ("GN12", "Meenambakkam", "Green Line"),
        ("GN13", "Airport", "Green Line"),
        ("GN14", "Thirumangalam", "Green Line"),
        ("GN15", "Koyambedu", "Green Line"),
        ("GN16", "Arumbakkam", "Green Line"),
        ("GN17", "Vadapalani", "Green Line"),
        ("GN18", "Ashok Nagar", "Green Line"),
        ("GN19", "Ekkattuthangal", "Green Line"),
        ("GN20", "Arignar Anna Alandur", "Green Line"),
        ("GN21", "St. Thomas Mount", "Green Line")
    ]
    
    # Add all stations to the graph
    for line in [blue_line, green_line]:
        for station_id, name, line_name in line:
            metro.add_station(station_id, name, line_name)
    
    # Add connections with travel times (in minutes)
    # Blue Line connections
    for i in range(len(blue_line)-1):
        metro.add_connection(blue_line[i][0], blue_line[i+1][0], 2)
    
    # Green Line connections
    for i in range(len(green_line)-1):
        metro.add_connection(green_line[i][0], green_line[i+1][0], 2)
    
    # Interchange stations
    interchanges = [
        ("BL04", "GN01"),  # Central
        ("BL07", "GN03"),  # Thousand Lights
        ("BL08", "GN04"),  # AG-DMS
        ("BL09", "GN05"),  # Teynampet
        ("BL10", "GN06"),  # Nandanam
        ("BL11", "GN07"),  # Saidapet
        ("BL12", "GN08"),  # Little Mount
        ("BL13", "GN09"),  # Guindy
        ("BL14", "GN10"),  # Alandur
        ("BL15", "GN11"),  # Nanganallur Road
        ("BL16", "GN12"),  # Meenambakkam
        ("BL17", "GN13")   # Airport
    ]
    
    for st1, st2 in interchanges:
        metro.add_connection(st1, st2, 3)  # 3 minutes transfer time
    
    return metro

metro = initialize_metro_system()

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/stations')
def get_stations():
    stations = [
        {"id": station_id, "name": info['name'], "line": info['line']}
        for station_id, info in metro.stations.items()
    ]
    return jsonify(stations)

@app.route('/find_path', methods=['POST'])
def find_path():
    data = request.get_json()
    from_id = data.get('from_id')
    to_id = data.get('to_id')
    
    path, total_time = metro.find_shortest_path(from_id, to_id)
    
    if path:
        result = {
            'success': True,
            'path': [{
                'id': station_id,
                'name': metro.get_station_name(station_id),
                'line': metro.get_station_line(station_id)
            } for station_id in path],
            'total_time': total_time
        }
    else:
        result = {'success': False, 'message': 'No path found between the selected stations.'}
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
