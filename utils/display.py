class ProcessDisplay:
    @staticmethod
    def display_processes(processes, algorithm_name, show_averages=True):
        """Display processes in a formatted table"""
        print(f"\n{'='*80}")
        print(f"{algorithm_name.upper()} SCHEDULING RESULTS")
        print(f"{'='*80}")
        
        headers = ["PID", "Arrival", "Burst", "Completion", "Turnaround", "Waiting", "Response"]
        print(f"{headers[0]:>4} {headers[1]:>8} {headers[2]:>6} {headers[3]:>11} "
              f"{headers[4]:>11} {headers[5]:>8} {headers[6]:>8}")
        print("-" * 80)
        
        for process in sorted(processes, key=lambda x: x.pid):
            print(f"{process.pid:4} {process.arrival_time:8} {process.burst_time:6} "
                  f"{process.completion_time:11} {process.turnaround_time:11} "
                  f"{process.waiting_time:8} {process.response_time:8}")
        
        if show_averages and processes:
            avg_turnaround = sum(p.turnaround_time for p in processes) / len(processes)
            avg_waiting = sum(p.waiting_time for p in processes) / len(processes)
            avg_response = sum(p.response_time for p in processes) / len(processes)
            
            print("-" * 80)
            print(f"Average Turnaround Time: {avg_turnaround:.2f}")
            print(f"Average Waiting Time: {avg_waiting:.2f}")
            print(f"Average Response Time: {avg_response:.2f}")
    
    @staticmethod
    def display_process_list(processes, title="Current Processes"):
        """Display basic process information"""
        if not processes:
            print("No processes available.")
            return
        
        print(f"\n{title:^40}")
        print("-" * 40)
        print(f"{'PID':>4} {'Arrival':>8} {'Burst':>6}")
        print("-" * 40)
        for process in sorted(processes, key=lambda x: x.pid):
            print(f"{process.pid:4} {process.arrival_time:8} {process.burst_time:6}")