import sys
from collections import deque

class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.waiting_time = 0
        self.turnaround_time = 0

def main():
    try:
        n = int(input("Enter number of processes: "))
        quantum = int(input("Enter time quantum: "))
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

    # Sort by arrival time initially
    processes.sort(key=lambda x: x.arrival_time)

    queue = deque()
    current_time = 0
    completed = 0
    in_queue = [False] * n

    j = 0
    # Initial arrival
    while j < n and processes[j].arrival_time <= current_time:
        queue.append(j)
        in_queue[j] = True
        j += 1

    while completed < n:
        if not queue:
            if j < n:
                current_time = processes[j].arrival_time
                while j < n and processes[j].arrival_time <= current_time:
                    queue.append(j)
                    in_queue[j] = True
                    j += 1
            else:
                break

        i = queue.popleft()
        
        if processes[i].remaining_time > quantum:
            current_time += quantum
            processes[i].remaining_time -= quantum
        else:
            current_time += processes[i].remaining_time
            processes[i].remaining_time = 0
            processes[i].turnaround_time = current_time - processes[i].arrival_time
            processes[i].waiting_time = processes[i].turnaround_time - processes[i].burst_time
            completed += 1

        # Check for new arrivals during execution
        while j < n and processes[j].arrival_time <= current_time:
            queue.append(j)
            in_queue[j] = True
            j += 1

        # If not finished, add back to queue
        if processes[i].remaining_time > 0:
            queue.append(i)

    total_wt = sum(p.waiting_time for p in processes)
    total_tat = sum(p.turnaround_time for p in processes)

    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    # For Round Robin, the C code seems to print in the same order they were stored (after initial sort by arrival)
    for p in processes:
        print(f"P{p.pid}\t{p.arrival_time}\t{p.burst_time}\t{p.waiting_time}\t{p.turnaround_time}")

    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")

if __name__ == "__main__":
    main()
