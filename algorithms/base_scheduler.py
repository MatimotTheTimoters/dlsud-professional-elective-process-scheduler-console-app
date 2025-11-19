from abc import ABC, abstractmethod
from models.process import Process

class BaseScheduler(ABC):
    def __init__(self):
        self.processes = []
        self.name = "Base Scheduler"
    
    def set_processes(self, processes):
        """Set the processes to be scheduled"""
        self.processes = [self._create_process_copy(p) for p in processes]
    
    def _create_process_copy(self, process):
        """Create a copy of a process with reset metrics"""
        new_process = Process(process.pid, process.arrival_time, process.burst_time)
        new_process.reset_metrics()
        return new_process
    
    @abstractmethod
    def schedule(self):
        """Main scheduling algorithm to be implemented by subclasses"""
        pass
    
    def calculate_averages(self):
        """Calculate average times for the scheduled processes"""
        if not self.processes:
            return 0, 0, 0
        
        avg_turnaround = sum(p.turnaround_time for p in self.processes) / len(self.processes)
        avg_waiting = sum(p.waiting_time for p in self.processes) / len(self.processes)
        avg_response = sum(p.response_time for p in self.processes) / len(self.processes)
        
        return avg_turnaround, avg_waiting, avg_response