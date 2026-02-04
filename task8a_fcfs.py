import sys

class Process:
    def __init__(self, pid, arrival_time, burst_time):
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.waiting_time = 0
        self.turnaround_time = 0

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

    # Sort by arrival time
    processes.sort(key=lambda x: x.arrival_time)

    current_time = 0
    total_wt = 0
    total_tat = 0

    for p in processes:
        if current_time < p.arrival_time:
            current_time = p.arrival_time
        
        p.waiting_time = current_time - p.arrival_time
        p.turnaround_time = p.waiting_time + p.burst_time
        
        current_time += p.burst_time
        total_wt += p.waiting_time
        total_tat += p.turnaround_time

    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    # Sort back by original ID or keep as is? The C code prints them in sorted order.
    # Let's match the C code's output order (sorted by arrival).
    for p in processes:
        print(f"P{p.pid}\t{p.arrival_time}\t{p.burst_time}\t{p.waiting_time}\t{p.turnaround_time}")

    print(f"\nAverage Waiting Time: {total_wt / n:.2f}")
    print(f"Average Turnaround Time: {total_tat / n:.2f}")

if __name__ == "__main__":
    main()
