#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct Process
{
    int id;
    int arrival_time;
    int burst_time;
    int remaining_time;
    int waiting_time;
    int turnaround_time;
};

int main()
{
    int n, quantum;
    printf("Enter number of processes: ");
    if (scanf("%d", &n) != 1)
        return 1;
    printf("Enter time quantum: ");
    if (scanf("%d", &quantum) != 1)
        return 1;

    struct Process *p = (struct Process *)malloc(n * sizeof(struct Process));
    for (int i = 0; i < n; i++)
    {
        p[i].id = i + 1;
        printf("Enter arrival time and burst time for Process %d: ", p[i].id);
        if (scanf("%d %d", &p[i].arrival_time, &p[i].burst_time) != 2)
            return 1;
        p[i].remaining_time = p[i].burst_time;
    }

    // Sort by arrival time initially
    for (int i = 0; i < n - 1; i++)
    {
        for (int j = 0; j < n - i - 1; j++)
        {
            if (p[j].arrival_time > p[j + 1].arrival_time)
            {
                struct Process temp = p[j];
                p[j] = p[j + 1];
                p[j + 1] = temp;
            }
        }
    }

    int *queue = (int *)malloc(n * 100 * sizeof(int)); // Simple queue
    int front = 0, rear = 0;
    int current_time = 0;
    int completed = 0;
    bool *in_queue = (bool *)calloc(n, sizeof(bool));

    int j = 0;
    while (j < n && p[j].arrival_time <= current_time)
    {
        queue[rear++] = j;
        in_queue[j] = true;
        j++;
    }

    while (completed < n)
    {
        if (front == rear)
        {
            current_time = p[j].arrival_time;
            while (j < n && p[j].arrival_time <= current_time)
            {
                queue[rear++] = j;
                in_queue[j] = true;
                j++;
            }
        }

        int i = queue[front++];

        if (p[i].remaining_time > quantum)
        {
            current_time += quantum;
            p[i].remaining_time -= quantum;
        }
        else
        {
            current_time += p[i].remaining_time;
            p[i].remaining_time = 0;
            p[i].turnaround_time = current_time - p[i].arrival_time;
            p[i].waiting_time = p[i].turnaround_time - p[i].burst_time;
            completed++;
        }

        while (j < n && p[j].arrival_time <= current_time)
        {
            queue[rear++] = j;
            in_queue[j] = true;
            j++;
        }

        if (p[i].remaining_time > 0)
        {
            queue[rear++] = i;
        }
    }

    double total_wt = 0, total_tat = 0;
    printf("\nProcess\tArrival\tBurst\tWaiting\tTurnaround\n");
    for (int i = 0; i < n; i++)
    {
        printf("P%d\t%d\t%d\t%d\t%d\n", p[i].id, p[i].arrival_time, p[i].burst_time, p[i].waiting_time, p[i].turnaround_time);
        total_wt += p[i].waiting_time;
        total_tat += p[i].turnaround_time;
    }

    printf("\nAverage Waiting Time: %.2f", total_wt / n);
    printf("\nAverage Turnaround Time: %.2f\n", total_tat / n);

    free(p);
    free(queue);
    free(in_queue);
    return 0;
}
