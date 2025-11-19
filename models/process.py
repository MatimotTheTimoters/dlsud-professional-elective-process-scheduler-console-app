class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = 0
        self.remaining_time = burst_time
        self.start_time = -1
    
    def reset_metrics(self):
        """Reset all timing metrics"""
        self.completion_time = 0
        self.turnaround_time = 0
        self.waiting_time = 0
        self.response_time = 0
        self.remaining_time = self.burst_time
        self.start_time = -1
    
    def __str__(self):
        return f"Process {self.pid}: AT={self.arrival_time}, BT={self.burst_time}"
    
    def __repr__(self):
        return self.__str__()