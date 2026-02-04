import sys

class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.waiting_time = 0
        self.turnaround_time = 0
        self.completed = False

def main():
    try:
        n = int(input("Enter number of processes: "))
    except ValueError:
        return

    processes = []
    for i in range(n):
        try:
            line = input(f"Enter arrival time and burst time for Process {i+1}: ").split()
            if len(line) != 2:
                print("Invalid input.")
                return
            arrival_time, burst_time = map(int, line)
            processes.append(Process(i + 1, arrival_time, burst_time))
        except ValueError:
            print("Invalid input.")
            return

    completed_count = 0
    current_time = 0
    total_wt = 0
    total_tat = 0

    while completed_count < n:
        idx = -1
        min_burst = float('inf')

        for i in range(n):
            if processes[i].arrival_time <= current_time and not processes[i].completed:
                if processes[i].burst_time < min_burst:
                    min_burst = processes[i].burst_time
                    idx = i
                elif processes[i].burst_time == min_burst:
                    if idx == -1 or processes[i].arrival_time < processes[idx].arrival_time:
                        idx = i
        
        if idx != -1:
            p = processes[idx]
            p.waiting_time = current_time - p.arrival_time
            p.turnaround_time = p.waiting_time + p.burst_time
            current_time += p.burst_time
            p.completed = True
            completed_count += 1
            total_wt += p.waiting_time
            total_tat += p.turnaround_time
        else:
            # Jump to next arrival time if no process is available
            # Or just increment by 1 as in C code
            # Let's match C code exactly
            current_time += 1

    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    # C code prints in original order (P1, P2, ...)
    for p in processes:
        print(f"P{p.pid}\t{p.arrival_time}\t{p.burst_time}\t{p.waiting_time}\t{p.turnaround_time}")

    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")

if __name__ == "__main__":
    main()
