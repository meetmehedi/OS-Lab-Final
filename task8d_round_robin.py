def main():
    try:
        n = int(input("Enter number of processes: "))
        quantum = int(input("Enter Time Quantum: "))
    except ValueError:
        return

    bt = [0.0] * n
    rem_bt = [0.0] * n
    wt = [0.0] * n
    tat = [0.0] * n
    
    print("Enter Burst Time for each process:")
    for i in range(n):
        try:
            bt[i] = float(input(f"Process {i + 1}: "))
            rem_bt[i] = bt[i]
        except ValueError:
            print("Invalid input.")
            return

    current_time = 0
    while True:
        done = True
        for i in range(n):
            if rem_bt[i] > 0:
                done = False
                if rem_bt[i] > quantum:
                    current_time += quantum
                    rem_bt[i] -= quantum
                else:
                    current_time += rem_bt[i]
                    wt[i] = current_time - bt[i]
                    rem_bt[i] = 0
        if done:
            break

    # Calculating turnaround time
    for i in range(n):
        tat[i] = bt[i] + wt[i]

    # Calculating average waiting time and turnaround time
    avg_wt = sum(wt) / n
    avg_tat = sum(tat) / n

    # Displaying results
    print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"{i + 1}\t{bt[i]:.2f}\t\t{wt[i]:.2f}\t\t{tat[i]:.2f}")

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

if __name__ == "__main__":
    main()
