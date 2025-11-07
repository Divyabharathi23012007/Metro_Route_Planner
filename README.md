# Chennai Metro Route Planner

A web application that helps users find the shortest path between two metro stations in Chennai using Dijkstra's algorithm.

## Features

- Find the shortest route between any two metro stations
- View estimated travel time
- Clean and intuitive user interface
- Real-time path calculation
- Support for both Blue Line and Green Line stations

## Prerequisites

- Docker (for containerized deployment)
- Python 3.9 or higher (for local development)

## Getting Started

### Using Docker (Recommended)

1. Build the Docker image:
   ```bash
   docker build -t chennai-metro .
   ```

2. Run the container:
   ```bash
   docker run -d -p 5000:5000 --name chennai-metro-app chennai-metro
   ```

3. Open your browser and visit:
   ```
   http://localhost:5000
   ```

### Local Development

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and visit:
   ```
   http://localhost:5000
   ```

## Project Structure

- `app.py` - Main Flask application
- `metro_graph.py` - Graph implementation with Dijkstra's algorithm
- `index.html` - Frontend interface
- `requirements.txt` - Python dependencies
- `Dockerfile` - Container configuration

## API Endpoints

- `GET /` - Serve the main application
- `GET /stations` - Get list of all metro stations
- `POST /find_path` - Find path between two stations
  - Request body: `{"from_id": "station_id_1", "to_id": "station_id_2"}`
  - Response: `{"success": true, "path": [...], "total_time": minutes}`

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Chennai Metro Rail Limited (CMRL) for the station data
- Flask for the web framework
- Dijkstra's algorithm for pathfinding
