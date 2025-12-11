
from collections import deque

# ==================== INPUT VALIDATION ====================

def get_valid_int(prompt, min_value=0):
    """Get and validate integer input"""
    while True:
        try:
            value = int(input(prompt))
            if value < min_value:
                print(f"Error: Value must be at least {min_value}. Please try again.")
            else:
                return value
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")

def get_valid_list(prompt, expected_length, min_value=0):
    """Get and validate list input with exact length"""
    while True:
        try:
            user_input = input(prompt)
            values = list(map(int, user_input.split()))
            
            if len(values) != expected_length:
                print(f"Error: Expected {expected_length} numbers, but got {len(values)}. Please try again.")
                continue
                
            if any(v < min_value for v in values):
                print(f"Error: All values must be at least {min_value}. Please try again.")
                continue
                
            return values
        except ValueError:
            print("Error: Invalid input. Please enter numbers separated by spaces.")

# ==================== CPU SCHEDULING ====================

def get_processes_input(num_processes):
    """Get arrival and burst times for each process from user"""
    processes = []
    print("\nEnter Process Details:")
    for i in range(num_processes):
        pid = f"P{i}"
        print(f"\n--- Process {pid} ---")
        arrival = get_valid_int(f"Arrival time: ")
        burst = get_valid_int(f"Burst time: ", min_value=1)
        processes.append({'pid': pid, 'arrival': arrival, 'burst': burst})
    return processes

def calculate_times_fcfs(processes):
    """Calculate completion, turnaround, and waiting times for FCFS"""
    processes_sorted = sorted(processes, key=lambda x: x['arrival'])
    
    current_time = 0
    gantt_chart = []
    
    for process in processes_sorted:
        if current_time < process['arrival']:
            idle_start = current_time
            current_time = process['arrival']
            if idle_start < current_time:
                gantt_chart.append({'pid': 'IDLE', 'start': idle_start, 'end': current_time})
        
        start_time = current_time
        current_time += process['burst']
        
        process['completion'] = current_time
        process['turnaround'] = current_time - process['arrival']
        process['waiting'] = process['turnaround'] - process['burst']
        
        gantt_chart.append({'pid': process['pid'], 'start': start_time, 'end': current_time})
    
    return gantt_chart

def calculate_times_rr(processes, time_quantum):
    """Calculate completion, turnaround, and waiting times for Round Robin"""
    n = len(processes)
    
    # Create arrays to track state
    remaining_burst = [p['burst'] for p in processes]
    completion = [0] * n
    turnaround = [0] * n
    waiting = [0] * n
    
    arrived = [False] * n
    completed = 0
    current_time = 0
    gantt_chart = []
    ready_queue = deque()
    
    # Main simulation loop
    while completed < n:
        # Add newly arrived processes
        for i in range(n):
            if processes[i]['arrival'] <= current_time and not arrived[i]:
                ready_queue.append(i)
                arrived[i] = True
        
        if ready_queue:
            idx = ready_queue.popleft()
            
            # CRITICAL FIX: ALWAYS record execution in Gantt chart
            start_time = current_time
            exec_time = min(time_quantum, remaining_burst[idx])
            current_time += exec_time
            remaining_burst[idx] -= exec_time
            
            # Add segment for this execution block
            gantt_chart.append({'pid': processes[idx]['pid'], 'start': start_time, 'end': current_time})
            
            if remaining_burst[idx] == 0:
                completed += 1
                completion[idx] = current_time
                turnaround[idx] = current_time - processes[idx]['arrival']
                waiting[idx] = turnaround[idx] - processes[idx]['burst']
            else:
                ready_queue.append(idx)
            
            # Check for new arrivals during execution
            for i in range(n):
                if processes[i]['arrival'] <= current_time and not arrived[i]:
                    ready_queue.append(i)
                    arrived[i] = True
        else:
            # No process ready - find next arrival
            next_arrivals = [p['arrival'] for i, p in enumerate(processes) if not arrived[i]]
            if next_arrivals:
                next_arrival = min(next_arrivals)
                idle_start = current_time
                current_time = next_arrival
                gantt_chart.append({'pid': 'IDLE', 'start': idle_start, 'end': current_time})
            else:
                current_time += 1
        
        # Safety check
        if current_time > 10000:
            raise RuntimeError("Time limit exceeded")
    
    # Update original processes with results
    for i in range(n):
        processes[i]['completion'] = completion[i]
        processes[i]['turnaround'] = turnaround[i]
        processes[i]['waiting'] = waiting[i]
    
    return gantt_chart

def display_gantt_chart(gantt_chart):
    """Display Gantt chart in a formatted way"""
    print("\nGantt Chart:")
    print("-" * 60)
    
    if not gantt_chart:
        print("|  IDLE  |")
        print("0")
        print("-" * 60)
        return
    
    # Build timeline
    timeline = ""
    for segment in gantt_chart:
        timeline += f"|  {segment['pid']} "
    timeline += "|"
    print(timeline)
    
    # Build time row
    times = "0"
    for segment in gantt_chart:
        # Calculate spacing based on PID length
        spacing = len(segment['pid']) + 2
        times += " " * spacing + str(segment['end']).rjust(3)
    print(times)
    print("-" * 60)

def display_results(processes, algorithm_name):
    """Display process details and average times"""
    print(f"\n{algorithm_name} Results:")
    print("-" * 60)
    print(f"{'Process':<10}{'Arrival':<10}{'Burst':<10}{'Completion':<12}{'Turnaround':<12}{'Waiting':<10}")
    print("-" * 60)
    
    total_waiting = 0
    total_turnaround = 0
    
    for p in processes:
        print(f"{p['pid']:<10}{p['arrival']:<10}{p['burst']:<10}{p['completion']:<12}{p['turnaround']:<12}{p['waiting']:<10}")
        total_waiting += p['waiting']
        total_turnaround += p['turnaround']
    
    avg_waiting = total_waiting / len(processes)
    avg_turnaround = total_turnaround / len(processes)
    
    print("-" * 60)
    print(f"Average Waiting Time: {avg_waiting:.2f}")
    print(f"Average Turnaround Time: {avg_turnaround:.2f}")

def cpu_scheduling_menu():
    """CPU Scheduling main menu"""
    print("\n" + "="*50)
    print("CPU SCHEDULING SIMULATION")
    print("="*50)
    
    num_processes = get_valid_int("Enter number of processes: ", min_value=1)
    processes = get_processes_input(num_processes)
    
    print("\nSelect Scheduling Algorithm:")
    print("1. First Come First Serve (FCFS)")
    print("2. Round Robin (RR)")
    
    while True:
        choice = get_valid_int("Enter choice (1 or 2): ", min_value=1)
        if choice == 1:
            gantt_chart = calculate_times_fcfs(processes.copy())
            display_gantt_chart(gantt_chart)
            display_results(processes, "FCFS")
            break
        elif choice == 2:
            time_quantum = get_valid_int("Enter Time Quantum: ", min_value=1)
            gantt_chart = calculate_times_rr(processes, time_quantum)
            display_gantt_chart(gantt_chart)
            display_results(processes, "Round Robin")
            break
        else:
            print("Error: Please enter 1 or 2 only.")

# ==================== BANKER'S ALGORITHM ====================

def bankers_algorithm():
    """Implement Banker's Algorithm to find safe state"""
    print("\n" + "="*50)
    print("BANKER'S ALGORITHM")
    print("="*50)
    
    n = get_valid_int("Enter number of processes: ", min_value=1)
    m = get_valid_int("Enter number of resource types: ", min_value=1)
    
    allocation = []
    maximum = []
    
    print("\nEnter Allocation Matrix (one row at a time):")
    for i in range(n):
        row = get_valid_list(f"Process P{i} (enter {m} numbers): ", m)
        allocation.append(row)
    
    print("\nEnter Maximum Matrix (one row at a time):")
    for i in range(n):
        while True:
            row = get_valid_list(f"Process P{i} (enter {m} numbers): ", m)
            valid = True
            for j in range(m):
                if row[j] < allocation[i][j]:
                    print(f"Error: Maximum[{j}] must be >= Allocation[{j}] ({allocation[i][j]}). Please re-enter.")
                    valid = False
                    break
            if valid:
                maximum.append(row)
                break
    
    available = get_valid_list("Enter Available Resources: ", m)
    
    # Calculate Need matrix
    need = []
    for i in range(n):
        need_row = [maximum[i][j] - allocation[i][j] for j in range(m)]
        need.append(need_row)
    
    print("\nNeed Matrix:")
    for i in range(n):
        print(f"P{i}: {need[i]}")
    
    # Safety Algorithm
    work = available[:]
    finish = [False] * n
    safe_sequence = []
    
    while len(safe_sequence) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                finish[i] = True
                safe_sequence.append(i)
                work = [work[j] + allocation[i][j] for j in range(m)]
                found = True
        
        if not found:
            break
    
    # Display results
    print("\n" + "-" * 50)
    if len(safe_sequence) == n:
        print("System is in a Safe State.")
        print("Safe Sequence: " + " → ".join(f"P{i}" for i in safe_sequence))
    else:
        print("System is in an Unsafe State!")
    print("-" * 50)

# ==================== MAIN MENU ====================

def main():
    """Main program menu"""
    while True:
        print("\n" + "="*50)
        print("OPERATING SYSTEM LAB EXAM")
        print("="*50)
        print("1. CPU Scheduling")
        print("2. Banker's Algorithm")
        print("3. Exit")
        
        choice = input("Enter your choice (1, 2, or 3): ").strip()
        
        if choice == '1':
            try:
                cpu_scheduling_menu()
            except Exception as e:
                print(f"\nUnexpected error: {type(e).__name__}: {e}")
                print("Returning to main menu...")
        elif choice == '2':
            try:
                bankers_algorithm()
            except Exception as e:
                print(f"\nUnexpected error: {type(e).__name__}: {e}")
                print("Returning to main menu...")
        elif choice == '3':
            print("\nThank you for using the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()