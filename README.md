# Dijkstra's Banker's Algorithm Simulation

A Python simulation of an operating system that uses **Dijkstra's Banker's Algorithm** to avoid deadlock. Built for **MCON 243: Operating Systems** (Module 11, individual assignment).

## What the Algorithm Does

Processes request resources from a shared pool. Before granting a request, the OS checks whether the resulting state would be **safe**, meaning there is still a way for every process to get its full remaining claim, finish, and return its resources. If granting would lead to an unsafe state, the request is **denied**.

Key terms used in the program:

| Term | Meaning |
|---|---|
| **Available** | Resources currently not held by any process |
| **Holds** | Resources a process has right now |
| **Max** | The most a process will ever need |
| **Claim** | `max - holds`, how much more it might still ask for |

## What the Professor Provided

- `proc.py`: a `Proc` class that simulates a process. It has a maximum resource need, getters for held and max resources, a method to grant resources (`add_resources`), and a method that returns a random request (`resource_request`). When a process finishes, it returns a negative number to signal that it is releasing everything it holds.
- `program.py` (starter version): the simulation loop that represents the OS. It creates the processes, polls each one for a request over many iterations, and prints a status summary. A marked comment shows where the Banker's logic goes.

`proc.py` was **not modified**.

## What I Built

All of my work is in `program.py`.

1. **Handling finished processes.** When a process returns a negative number, the OS takes back its resources, updates `total_held_resources`, and prints a message.
2. **Quick check.** A request larger than what is available is denied right away.
3. **Safety check (`can_anyone_continue`).** For a request, it simulates the state **after** granting it, using temporary data only:
   - The requester's holds are increased and its claim reduced by the request amount.
   - Each process is paired with its claim and holds.
   - The processes are checked in order of smallest claim first. If a process's full claim can be covered by the resources available, it is treated as finished and returns everything it holds.
   - The state is **safe** only if every process can finish.
4. **Granting or denying.** If the state is safe, the request is granted for real (the process and `total_held_resources` are updated). Otherwise it is denied, and nothing changes.
5. **Console output.** Every request is printed as granted or denied, followed by a status summary of all processes.

### A deliberate difference from the course version

The course version of the algorithm rescans the list of processes after each one finishes. Instead, my version **sorts the processes by claim once, then checks them in order**. This gives the same safe/unsafe result:

- If the process with the smallest claim cannot finish, no other process can, so the state is unsafe.
- If a process can finish, doing so only increases the available resources, so checking the next smallest claim loses nothing.

The improvement is efficiency: one sort plus one pass instead of repeated scans. The real `Proc` objects are never modified during the check, so a denied request needs no undo.

## How to Run

```bash
python program.py
```

Requires Python 3. `proc.py` must be in the same folder.

## Sample Output

```
proces 3 requested 8, granted

***** STATUS *****
Total Available: 5
Process 0 holds: 8 , max: 11 , claim: 3
Process 1 holds: 6 , max: 11 , claim: 5
Process 2 holds: 0 , max: 13 , claim: 13
Process 3 holds: 11 , max: 13 , claim: 2
Process 4 holds: 0 , max: 12 , claim: 12
Process 5 holds: 0 , max: 11 , claim: 11
***** STATUS *****

proces 4 requested 5, rejected

***** STATUS *****
Total Available: 5
Process 0 holds: 8 , max: 11 , claim: 3
Process 1 holds: 6 , max: 11 , claim: 5
Process 2 holds: 0 , max: 13 , claim: 13
Process 3 holds: 11 , max: 13 , claim: 2
Process 4 holds: 0 , max: 12 , claim: 12
Process 5 holds: 0 , max: 11 , claim: 11
***** STATUS *****

proces 5 requested 5, rejected

***** STATUS *****
Total Available: 5
Process 0 holds: 8 , max: 11 , claim: 3
Process 1 holds: 6 , max: 11 , claim: 5
Process 2 holds: 0 , max: 13 , claim: 13
Process 3 holds: 11 , max: 13 , claim: 2
Process 4 holds: 0 , max: 12 , claim: 12
Process 5 holds: 0 , max: 11 , claim: 11
***** STATUS *****

proces 1 requested 5, granted

***** STATUS *****
Total Available: 0
Process 0 holds: 8 , max: 11 , claim: 3
Process 1 holds: 11 , max: 11 , claim: 0
Process 2 holds: 0 , max: 13 , claim: 13
Process 3 holds: 11 , max: 13 , claim: 2
Process 4 holds: 0 , max: 12 , claim: 12
Process 5 holds: 0 , max: 11 , claim: 11
***** STATUS *****

process sucsesful
```

## Files

| File | Description |
|---|---|
| `proc.py` | Process simulation class (provided, unchanged) |
| `program.py` | OS simulation with the Banker's Algorithm (my implementation) |

## What I Learned

- The difference between **deadlock prevention** and **deadlock avoidance**
- How a safe state is defined and tested
- Why the safety check should work on temporary data and not change the real system
- How to sort a list of tuples in Python with `sorted()` and a `key`
