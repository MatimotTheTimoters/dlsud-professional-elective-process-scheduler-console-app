from utils.process_generator import ProcessGenerator
from algorithms import FCFSScheduler, SJFScheduler, SRTFScheduler
from utils.display import ProcessDisplay

class ProcessSchedulerApp:
    def __init__(self):
        self.processes = []
        self.schedulers = {
            '1': FCFSScheduler(),
            '2': SJFScheduler(),
            '3': SRTFScheduler()
        }
    
    def generate_random_processes(self):
        """Generate random processes based on user input"""
        try:
            count = int(input("Enter number of processes to generate: "))
            if count <= 0:
                print("Please enter a positive number.")
                return
            
            self.processes = ProcessGenerator.generate_processes(count)
            print(f"✓ Generated {count} random processes.")
            ProcessDisplay.display_process_list(self.processes, "Generated Processes")
            
        except ValueError:
            print("✗ Please enter a valid number.")
    
    def display_current_processes(self):
        """Display current set of processes"""
        ProcessDisplay.display_process_list(self.processes, "Current Processes")
    
    def run_scheduling_algorithm(self):
        """Run a selected scheduling algorithm"""
        if not self.processes:
            print("✗ No processes available. Generate some first.")
            return
        
        print("\nAvailable Scheduling Algorithms:")
        print("1. First Come First Served (FCFS)")
        print("2. Shortest Job First (SJF) - Non-preemptive")
        print("3. Shortest Remaining Time First (SRTF) - Preemptive")
        print("4. Compare All Algorithms")
        
        try:
            choice = input("Select algorithm (1-4): ").strip()
            
            if choice == '4':
                self.compare_all_algorithms()
            elif choice in self.schedulers:
                scheduler = self.schedulers[choice]
                scheduler.set_processes(self.processes)
                scheduler.schedule()
                ProcessDisplay.display_processes(scheduler.processes, scheduler.name)
            else:
                print("✗ Invalid choice. Please select 1-4.")
                
        except ValueError:
            print("✗ Please enter a valid number.")
    
    def compare_all_algorithms(self):
        """Run and compare all scheduling algorithms"""
        if not self.processes:
            return
        
        print(f"\n{' COMPARING ALL ALGORITHMS ':=^60}")
        
        results = []
        for scheduler_name, scheduler in self.schedulers.items():
            scheduler.set_processes(self.processes)
            scheduler.schedule()
            avg_tat, avg_wt, avg_rt = scheduler.calculate_averages()
            results.append({
                'name': scheduler.name,
                'avg_turnaround': avg_tat,
                'avg_waiting': avg_wt,
                'avg_response': avg_rt
            })
        
        # Display comparison table
        print(f"\n{'ALGORITHM':<35} {'Avg TAT':<12} {'Avg WT':<12} {'Avg RT':<12}")
        print("-" * 75)
        for result in results:
            print(f"{result['name']:<35} {result['avg_turnaround']:<12.2f} "
                  f"{result['avg_waiting']:<12.2f} {result['avg_response']:<12.2f}")
    
    def run(self):
        """Main application loop"""
        while True:
            print(f"\n{' PROCESS SCHEDULER CONSOLE APP ':=^50}")
            print("1. Generate Random Processes")
            print("2. Display Current Processes")
            print("3. Run Scheduling Algorithm")
            print("4. Compare All Algorithms")
            print("5. Exit")
            
            try:
                choice = input("Select option (1-5): ").strip()
                
                if choice == '1':
                    self.generate_random_processes()
                elif choice == '2':
                    self.display_current_processes()
                elif choice == '3':
                    self.run_scheduling_algorithm()
                elif choice == '4':
                    self.compare_all_algorithms()
                elif choice == '5':
                    print("✓ Goodbye!")
                    break
                else:
                    print("✗ Invalid choice. Please select 1-5.")
                    
            except Exception as e:
                print(f"✗ An error occurred: {e}")