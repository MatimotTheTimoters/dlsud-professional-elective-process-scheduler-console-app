import random
from models.process import Process

class ProcessGenerator:
    @staticmethod
    def generate_processes(count, max_arrival=20, max_burst=10):
        """
        Generate random processes with given count
        
        Args:
            count: Number of processes to generate
            max_arrival: Maximum arrival time
            max_burst: Maximum burst time
            
        Returns:
            List of Process objects
        """
        processes = []
        for i in range(count):
            arrival_time = random.randint(0, max_arrival)
            burst_time = random.randint(1, max_burst)
            processes.append(Process(i + 1, arrival_time, burst_time))
        return processes
    
    @staticmethod
    def generate_custom_processes(process_data):
        """
        Generate processes from custom data
        
        Args:
            process_data: List of tuples (arrival_time, burst_time)
            
        Returns:
            List of Process objects
        """
        processes = []
        for i, (arrival_time, burst_time) in enumerate(process_data):
            processes.append(Process(i + 1, arrival_time, burst_time))
        return processes