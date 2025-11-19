from algorithms.base_scheduler import BaseScheduler
from models.process import Process

class SRTFScheduler(BaseScheduler):
    def __init__(self):
        super().__init__()
        self.name = "Shortest Remaining Time First (Preemptive)"
    
    def schedule(self):
        if not self.processes:
            return
        
        # Create deep copies for scheduling
        processes_copy = [Process(p.pid, p.arrival_time, p.burst_time) for p in self.processes]
        for p in processes_copy:
            p.reset_metrics()
            p.remaining_time = p.burst_time
        
        current_time = 0
        completed = []
        ready_queue = []
        
        while len(completed) < len(processes_copy):
            # Add arrived processes to ready queue
            for p in processes_copy:
                if p.arrival_time <= current_time and p not in completed and p not in ready_queue:
                    ready_queue.append(p)
            
            if not ready_queue:
                current_time += 1
                continue
            
            # Sort by remaining time
            ready_queue.sort(key=lambda x: x.remaining_time)
            current_process = ready_queue[0]
            
            # Set start time if not set
            if current_process.start_time == -1:
                current_process.start_time = current_time
                current_process.response_time = current_process.start_time - current_process.arrival_time
            
            # Execute for 1 time unit
            current_process.remaining_time -= 1
            current_time += 1
            
            # Check if process completed
            if current_process.remaining_time == 0:
                current_process.completion_time = current_time
                current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
                current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
                completed.append(current_process)
                ready_queue.remove(current_process)
        
        # Update original processes with results
        completed.sort(key=lambda x: x.pid)
        for i, original in enumerate(self.processes):
            completed_process = completed[i]
            original.completion_time = completed_process.completion_time
            original.turnaround_time = completed_process.turnaround_time
            original.waiting_time = completed_process.waiting_time
            original.response_time = completed_process.response_time