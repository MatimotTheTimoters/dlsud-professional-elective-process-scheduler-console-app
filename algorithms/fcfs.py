from algorithms.base_scheduler import BaseScheduler

class FCFSScheduler(BaseScheduler):
    def __init__(self):
        super().__init__()
        self.name = "First Come First Served"
    
    def schedule(self):
        if not self.processes:
            return
        
        # Sort by arrival time
        sorted_processes = sorted(self.processes, key=lambda x: x.arrival_time)
        current_time = 0
        
        for process in sorted_processes:
            if current_time < process.arrival_time:
                current_time = process.arrival_time
            
            # Response time (first time process gets CPU)
            process.response_time = current_time - process.arrival_time
            process.start_time = current_time
            
            # Completion time
            process.completion_time = current_time + process.burst_time
            current_time = process.completion_time
            
            # Turnaround time
            process.turnaround_time = process.completion_time - process.arrival_time
            
            # Waiting time
            process.waiting_time = process.turnaround_time - process.burst_time