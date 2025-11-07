import heapq
from collections import defaultdict

class MetroGraph:
    def __init__(self):
        self.graph = defaultdict(dict)
        self.stations = {}
    
    def add_station(self, station_id, name, line):
        """Add a station to the metro graph"""
        self.stations[station_id] = {'name': name, 'line': line}
        if station_id not in self.graph:
            self.graph[station_id] = {}
    
    def add_connection(self, station1, station2, time):
        """Add a bidirectional connection between two stations with travel time"""
        self.graph[station1][station2] = time
        self.graph[station2][station1] = time
    
    def find_shortest_path(self, start, end):
        """Find the shortest path using Dijkstra's algorithm with min-heap"""
        if start not in self.stations or end not in self.stations:
            return None, float('inf')
        
        # Priority queue: (total_time, current_station, path)
        heap = [(0, start, [start])]
        visited = set()
        
        while heap:
            current_time, current_station, path = heapq.heappop(heap)
            
            if current_station == end:
                return path, current_time
                
            if current_station in visited:
                continue
                
            visited.add(current_station)
            
            for neighbor, time in self.graph[current_station].items():
                if neighbor not in visited:
                    heapq.heappush(heap, (current_time + time, neighbor, path + [neighbor]))
        
        return None, float('inf')
    
    def get_station_name(self, station_id):
        """Get station name by ID"""
        return self.stations.get(station_id, {}).get('name', 'Unknown Station')
    
    def get_station_line(self, station_id):
        """Get station line by ID"""
        return self.stations.get(station_id, {}).get('line', 'Unknown Line')
