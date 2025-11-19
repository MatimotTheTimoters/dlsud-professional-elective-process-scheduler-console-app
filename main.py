#!/usr/bin/env python3
"""
Process Scheduler Console Application
A comprehensive CPU process scheduling simulator
"""

import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.app import ProcessSchedulerApp

def main():
    """Main entry point of the application"""
    print("Welcome to Process Scheduler Console App!")
    print("This application simulates CPU scheduling algorithms.")
    
    try:
        app = ProcessSchedulerApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n✗ Program interrupted by user.")
    except Exception as e:
        print(f"\n✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()