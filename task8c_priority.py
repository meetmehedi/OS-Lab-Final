def main():
    try:
        n = int(input("Enter number of processes: "))
    except ValueError:
        return

    bt = [0.0] * n
    priority = [0] * n
    wt = [0.0] * n
    tat = [0.0] * n
    p_id = list(range(1, n + 1))
    avg_wt = 0.0
    avg_tat = 0.0

    print("Enter Burst Time and Priority (lower = higher) for each process:")
    for i in range(n):
        try:
            line = input(f"Process {i + 1} (Burst Priority): ").split()
            if len(line) != 2:
                print("Invalid input.")
                return
            bt[i] = float(line[0])
            priority[i] = int(line[1])
        except ValueError:
            print("Invalid input.")
            return

    # Sorting processes based on Priority
    process_data = sorted(zip(p_id, bt, priority), key=lambda x: x[2])
    sorted_p_id, sorted_bt, sorted_priority = zip(*process_data)
    
    bt = list(sorted_bt)
    p_id = list(sorted_p_id)
    priority = list(sorted_priority)

    # Waiting time for first process is 0
    wt[0] = 0

    # Calculating waiting time for each process
    for i in range(1, n):
        wt[i] = wt[i - 1] + bt[i - 1]

    # Calculating turnaround time for each process
    for i in range(n):
        tat[i] = bt[i] + wt[i]

    # Calculating average waiting time and turnaround time
    for i in range(n):
        avg_wt += wt[i]
        avg_tat += tat[i]
    
    avg_wt /= n
    avg_tat /= n

    # Displaying results
    print("\nProcess\tBurst Time\tPriority\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"{p_id[i]}\t{bt[i]:.2f}\t\t{priority[i]}\t\t{wt[i]:.2f}\t\t{tat[i]:.2f}")

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

if __name__ == "__main__":
    main()
