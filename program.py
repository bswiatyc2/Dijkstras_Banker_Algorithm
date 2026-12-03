import random
from proc import Proc

NUM_PROCS = 6              # How many concurrent processes
TOTAL_RESOURCES = 30       # Total resources in the system
MAX_PROC_RESOURCES = 13    # Highest amount of resources any process could need
ITERATIONS = 30            # How long to run the program

# function that checks if will work in a posibble order i sort instead of going over each posibelty because does the same thing
def can_anyone_continue(give_proc, request, held_resources,list_of_proc):
    
    # find out how many resources each proces needs
    proc_left = []
    temp_held_resources = held_resources + request

    for proc in list_of_proc:
        if give_proc == proc:
            need = proc.get_max_resources() - (proc.get_held_resources()+request)
            held = proc.get_held_resources()+request
            proc_left.append((proc, held, need))
        else:
            need = proc.get_max_resources() - proc.get_held_resources()
            held = proc.get_held_resources()
            proc_left.append((proc, held, need))
    
    # note to self: lambda means tiny function whos result im handing to key
    orderd_proc = sorted(proc_left, key=lambda item: item[2])

    for proc in orderd_proc:

        if proc[2] == 0:
            temp_held_resources -= proc[1]
        else:
            throteical_curr = temp_held_resources + proc[2]
            if throteical_curr > TOTAL_RESOURCES:
                return (False, f"requsted {proc[1]}, denied.")
            else:
                temp_held_resources -= proc[1]

    return((True,))


def main():
    # The list of processes:
    processes = []
    for i in range(NUM_PROCS):
        processes.append(Proc(MAX_PROC_RESOURCES - random.randint(0, 2)))  # small range for its max

    total_held_resources = 0  # NOTE: you are responsible for keeping this updated 
                               # as you grant requests / processes finish below

    # Run the simulation:
    for i in range(ITERATIONS):
        # loop through the processes and for each one get its request
        for j in range(len(processes)):
            # Get the request
            #    resource_request - can return how much it is freing up
            #                     - a random number of resources up to the max, or the available number
            #                     - if not running will return 0
            curr_request = processes[j].resource_request(TOTAL_RESOURCES - total_held_resources)

            # just ignore processes that don't ask for resources
            if curr_request == 0:
                continue

            # ***** KEEP THIS COMMENT IN YOUR FINAL SUBMISSION *****
            # Here you have to enter code to determine whether or not the request can be granted,
            # and then grant the request if possible. Remember to give output to the console
            # that indicates what the request is, and whether or not it's granted.
            # Remember to also keep total_held_resources updated as you grant requests
            # and as processes finish and relinquish resources.
            # ***** KEEP THIS COMMENT IN YOUR FINAL SUBMISSION *****


            # i cahnged it a bit while keeping dejenkers the only thing i cahnged is that instead of looping over each 
            # posibility I sorted them first. this solves the same isuue because the only way a larger one could go through
            # is if it has the space this slowlly adds the space and allows the program to run more effectivly. i saw this 
            # pattern when looking at problums ad decided to implememt it.

        
            if curr_request < 0:
                total_held_resources += curr_request
                print(f"Proc {j} finished, returned {curr_request*-1}")
            else:
                throteical_curr = total_held_resources + curr_request
                if throteical_curr > TOTAL_RESOURCES:
                    print(f"Process {j} requested, {curr_request} denied")
                    
                else:
                    allowed = can_anyone_continue(processes[j], curr_request, total_held_resources, processes)
                    if allowed[0]:
                        print(f"Process {j} requested {curr_request}, granted")
                        processes[j].add_resources(curr_request)
                        total_held_resources += curr_request
                    else:
                        print(f"Process {j} requested {curr_request}, denied")
                        


    


            # At the end of each iteration, give a summary of the current status:
            print("\n***** STATUS *****")
            print("Total Available:", TOTAL_RESOURCES - total_held_resources)
            for k in range(len(processes)):
                print("Process", k, "holds:", processes[k].get_held_resources(),
                      ", max:", processes[k].get_max_resources(),
                      ", claim:", processes[k].get_max_resources() - processes[k].get_held_resources())
            print("***** STATUS *****\n")


if __name__ == "__main__":
    main()