from algorithms.base_scheduler import BaseScheduler

class SJFScheduler(BaseScheduler):
    def __init__(self):
        super().__init__()
        self.name = "Shortest Job First (Non-preemptive)"
    
    def schedule(self):
        if not self.processes:
            return
        
        processes_copy = self.processes.copy()
        completed = []
        current_time = 0
        ready_queue = []
        
        while processes_copy or ready_queue:
            # Add arrived processes to ready queue
            ready_queue.extend([p for p in processes_copy if p.arrival_time <= current_time])
            processes_copy = [p for p in processes_copy if p.arrival_time > current_time]
            
            if not ready_queue:
                if processes_copy:
                    current_time = processes_copy[0].arrival_time
                    continue
                else:
                    break
            
            # Sort ready queue by burst time
            ready_queue.sort(key=lambda x: x.burst_time)
            current_process = ready_queue.pop(0)
            
            # Response time
            current_process.response_time = current_time - current_process.arrival_time
            current_process.start_time = current_time
            
            # Execute process
            current_process.completion_time = current_time + current_process.burst_time
            current_time = current_process.completion_time
            
            # Calculate metrics
            current_process.turnaround_time = current_process.completion_time - current_process.arrival_time
            current_process.waiting_time = current_process.turnaround_time - current_process.burst_time
            
            completed.append(current_process)