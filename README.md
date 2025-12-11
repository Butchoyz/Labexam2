Operating System Lab Exam - CPU Scheduling & Banker's Algorithm

This program simulates two key operating system concepts: CPU Scheduling algorithms (FCFS and Round Robin) and the Banker's Algorithm for deadlock avoidance.

Prerequisites

- Python 3 installed on your system
- Basic knowledge of operating system concepts
- A terminal or command prompt to run the program

How to Run the Program

1. Save the code as main.py in any directory
2. Open your terminal/command prompt
3. Navigate to the directory where you saved the file:
   cd path/to/your/folder
4. Run the program:
   py main.py
5. Follow the interactive menu prompts

Program Features

CPU Scheduling Simulation

Simulates two scheduling algorithms:

- FCFS (First Come First Serve): Non-preemptive scheduling
- Round Robin (RR): Preemptive scheduling with time quantum

Inputs Required:

- Number of processes
- Arrival time for each process
- Burst time for each process
- Time Quantum (for Round Robin only)

Outputs Generated:

- Gantt Chart (visual execution timeline)
- Average Waiting Time
- Average Turnaround Time
- Individual process details (Completion, Turnaround, Waiting times)

Banker's Algorithm

Implements deadlock avoidance using Banker's Algorithm to check if a system is in a safe state.

Inputs Required:

- Number of processes
- Number of resource types
- Allocation Matrix (resources currently allocated to each process)
- Maximum Matrix (maximum resources each process may need)
- Available Resources (resources currently available)

Outputs Generated:

- Need Matrix (Maximum - Allocation)
- Safe State determination
- Safe Sequence (if system is safe)

Sample Usage

CPU Scheduling - Round Robin Example

CPU SCHEDULING SIMULATION

Enter number of processes: 3

--- Process P0 ---
Arrival time: 0
Burst time: 10

--- Process P1 ---
Arrival time: 1
Burst time: 4

--- Process P2 ---
Arrival time: 2
Burst time: 5

Select Scheduling Algorithm:
1. First Come First Serve (FCFS)
2. Round Robin (RR)

Enter choice (1 or 2): 2
Enter Time Quantum: 3

[Round Robin with Time Quantum = 3]

Gantt Chart:
| P0 | P1 | P2 | P0 | P1 | P2 | P0 |
0    3    6    9    12   15   18   20

Round Robin Results:

Process | Arrival | Burst | Completion | Turnaround | Waiting
P0      | 0       | 10    | 20         | 20         | 10
P1      | 1       | 4     | 12         | 11         | 7
P2      | 2       | 5     | 18         | 16         | 11

Average Waiting Time: 9.33
Average Turnaround Time: 15.67

Banker's Algorithm Example

BANKER'S ALGORITHM

Enter number of processes: 5
Enter number of resource types: 3

Enter Allocation Matrix (one row at a time):
Process P0 (enter 3 numbers): 0 1 0
Process P1 (enter 3 numbers): 2 0 0
Process P2 (enter 3 numbers): 3 0 2
Process P3 (enter 3 numbers): 2 1 1
Process P4 (enter 3 numbers): 0 0 2

Enter Maximum Matrix (one row at a time):
Process P0 (enter 3 numbers): 7 5 3
Process P1 (enter 3 numbers): 3 2 2
Process P2 (enter 3 numbers): 9 0 2
Process P3 (enter 3 numbers): 2 2 2
Process P4 (enter 3 numbers): 4 3 3

Enter Available Resources: 3 3 2

Need Matrix:
P0: [7, 4, 3]
P1: [1, 2, 2]
P2: [6, 0, 0]
P3: [0, 1, 1]
P4: [4, 3, 1]

System is in a Safe State.
Safe Sequence: P1 → P3 → P4 → P0 → P2


Important Notes

- Round Robin behaves like FCFS when Time Quantum is larger than all burst times (no preemption occurs)
- IDLE time is shown in Gantt chart when CPU is idle waiting for next process
- Input validation prevents crashes from invalid data
- All matrices should be entered row by row with space-separated values
- The program automatically returns to main menu after each simulation

Error Handling

The program includes robust error handling for:

- Invalid input (non-numeric values)
- Incorrect number of resources per process
- Negative resource values
- Maximum < Allocation (invalid state)
- Time quantum that's too small/large

If any errors occur, the program displays a clear message and returns to the main menu.

Exit Program

Select option 3 from the main menu to exit the program safely.
