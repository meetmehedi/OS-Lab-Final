#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

struct Process
{
    int id;
    int arrival_time;
    int burst_time;
    int waiting_time;
    int turnaround_time;
    bool completed;
};

int main()
{
    int n;
    printf("Enter number of processes: ");
    if (scanf("%d", &n) != 1)
        return 1;

    struct Process *p = (struct Process *)malloc(n * sizeof(struct Process));
    for (int i = 0; i < n; i++)
    {
        p[i].id = i + 1;
        printf("Enter arrival time and burst time for Process %d: ", p[i].id);
        if (scanf("%d %d", &p[i].arrival_time, &p[i].burst_time) != 2)
            return 1;
        p[i].completed = false;
    }

    int completed_count = 0;
    int current_time = 0;
    double total_wt = 0, total_tat = 0;

    while (completed_count < n)
    {
        int idx = -1;
        int min_burst = 1e9;

        for (int i = 0; i < n; i++)
        {
            if (p[i].arrival_time <= current_time && !p[i].completed)
            {
                if (p[i].burst_time < min_burst)
                {
                    min_burst = p[i].burst_time;
                    idx = i;
                }
                else if (p[i].burst_time == min_burst)
                {
                    if (idx == -1 || p[i].arrival_time < p[idx].arrival_time)
                    {
                        idx = i;
                    }
                }
            }
        }

        if (idx != -1)
        {
            p[idx].waiting_time = current_time - p[idx].arrival_time;
            p[idx].turnaround_time = p[idx].waiting_time + p[idx].burst_time;
            current_time += p[idx].burst_time;
            p[idx].completed = true;
            completed_count++;
            total_wt += p[idx].waiting_time;
            total_tat += p[idx].turnaround_time;
        }
        else
        {
            current_time++;
        }
    }

    printf("\nProcess\tArrival\tBurst\tWaiting\tTurnaround\n");
    for (int i = 0; i < n; i++)
    {
        printf("P%d\t%d\t%d\t%d\t%d\n", p[i].id, p[i].arrival_time, p[i].burst_time, p[i].waiting_time, p[i].turnaround_time);
    }

    printf("\nAverage Waiting Time: %.2f", total_wt / n);
    printf("\nAverage Turnaround Time: %.2f\n", total_tat / n);

    free(p);
    return 0;
}
