# OS Lab Final 🖥️

Operating System Lab implementations including CPU Scheduling Algorithms and Shell Scripting tasks.

## 📋 Table of Contents

- [CPU Scheduling Algorithms](#cpu-scheduling-algorithms)
- [Shell Scripting Tasks](#shell-scripting-tasks)
- [How to Run](#how-to-run)
- [Project Structure](#project-structure)

---

## 🔄 CPU Scheduling Algorithms

Implementation of four fundamental CPU scheduling algorithms in both **C** and **Python**.

### 1. First Come First Serve (FCFS)

**Files**: `task8a_fcfs.c`, `task8a_fcfs.py`

Non-preemptive scheduling where processes are executed in the order they arrive.

**Characteristics**:
- Simple and easy to implement
- No starvation
- High average waiting time
- Convoy effect possible

**Usage**:
```bash
# C version
gcc task8a_fcfs.c -o task8a_fcfs
./task8a_fcfs

# Python version
python3 task8a_fcfs.py
```

---

### 2. Shortest Job First (SJF)

**Files**: `task8b_sjf.c`, `task8b_sjf.py`

Non-preemptive scheduling that selects the process with the smallest burst time.

**Characteristics**:
- Optimal average waiting time
- Can cause starvation for longer processes
- Requires knowledge of burst times

**Usage**:
```bash
# C version
gcc task8b_sjf.c -o task8b_sjf
./task8b_sjf

# Python version
python3 task8b_sjf.py
```

---

### 3. Priority Scheduling

**Files**: `task8c_priority.c`, `task8c_priority.py`

Non-preemptive scheduling based on process priority (lower number = higher priority).

**Characteristics**:
- Processes with higher priority execute first
- Can lead to starvation of low-priority processes
- Supports different priority schemes

**Usage**:
```bash
# C version
gcc task8c_priority.c -o task8c_priority
./task8c_priority

# Python version
python3 task8c_priority.py
```

---

### 4. Round Robin (RR)

**Files**: `task8d_round_robin.c`, `task8d_round_robin.py`

Preemptive scheduling using time quantum for fair CPU allocation.

**Characteristics**:
- Fair allocation of CPU time
- No starvation
- Performance depends on time quantum
- Good for time-sharing systems

**Usage**:
```bash
# C version
gcc task8d_round_robin.c -o task8d_round_robin
./task8d_round_robin

# Python version
python3 task8d_round_robin.py
```

---

## 🐚 Shell Scripting Tasks

### Task 1: User Input (`task1_input.sh`)
Basic shell script demonstrating user input handling.

### Task 2: Arithmetic Operations (`task2_arithmetic.sh`)
Performs basic arithmetic operations (addition, subtraction, multiplication, division).

### Task 3: Relational Operations (`task3_relational.sh`)
Demonstrates relational operators and comparisons.

### Task 4: Even/Odd Check (`task4_even_odd.sh`)
Checks if a number is even or odd.

### Task 5: Greatest Number (`task5_greatest.sh`)
Finds the greatest among given numbers.

### Task 6: Lowest Number (`task6_lowest.sh`)
Finds the lowest among given numbers.

### Task 7: File Existence Check (`task7_file_exists.sh`)
Checks if a file exists in the system.

**Running Shell Scripts**:
```bash
chmod +x task*.sh
./task1_input.sh
```

---

## 🚀 How to Run

### Prerequisites

**For C programs**:
- GCC compiler
- Make (optional)

**For Python programs**:
- Python 3.x

### Compilation and Execution

**C Programs**:
```bash
# Compile
gcc task8a_fcfs.c -o task8a_fcfs

# Run
./task8a_fcfs
```

**Python Programs**:
```bash
python3 task8a_fcfs.py
```

**Shell Scripts**:
```bash
chmod +x task1_input.sh
./task1_input.sh
```

---

## 📁 Project Structure

```
OSLAB/
├── task1_input.sh              # Shell: User input
├── task2_arithmetic.sh         # Shell: Arithmetic operations
├── task3_relational.sh         # Shell: Relational operations
├── task4_even_odd.sh           # Shell: Even/odd check
├── task5_greatest.sh           # Shell: Find greatest number
├── task6_lowest.sh             # Shell: Find lowest number
├── task7_file_exists.sh        # Shell: File existence check
├── task8a_fcfs.c               # C: FCFS scheduling
├── task8a_fcfs.py              # Python: FCFS scheduling
├── task8b_sjf.c                # C: SJF scheduling
├── task8b_sjf.py               # Python: SJF scheduling
├── task8c_priority.c           # C: Priority scheduling
├── task8c_priority.py          # Python: Priority scheduling
├── task8d_round_robin.c        # C: Round Robin scheduling
├── task8d_round_robin.py       # Python: Round Robin scheduling
├── Lab Report.pdf              # Lab documentation
└── README.md                   # This file
```

---

## 📊 Sample Output

### FCFS Example
```
Enter number of processes: 3
Enter Burst Time for each process:
Process 1: 5
Process 2: 3
Process 3: 8

Process Burst Time      Waiting Time    Turnaround Time
1       5.00            0.00            5.00
2       3.00            5.00            8.00
3       8.00            8.00            16.00

Average Waiting Time: 4.33
Average Turnaround Time: 9.67
```

---

## 👨‍💻 Author

**Md. Mehedi Hasan**

---

## 📝 License

This project is created for educational purposes as part of Operating System Lab coursework.

---

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for improvements.

---

## 📧 Contact

For any queries or suggestions, please reach out through GitHub.
