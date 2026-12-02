import random
from proc import Proc

NUM_PROCS = 6              # How many concurrent processes
TOTAL_RESOURCES = 30       # Total resources in the system
MAX_PROC_RESOURCES = 13    # Highest amount of resources any process could need
ITERATIONS = 30            # How long to run the program

# 
def can_anyone_continue(held_resources,list_of_proc):

    for i in range(len(list_of_proc)):
        proc_needs = list_of_proc[i].get_max_resources - list_of_proc[i].get_held_resources
        if (proc_needs + held_resources) < TOTAL_RESOURCES:
            return True
        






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

            """
            what i will build:
                look at a proces one proces at a time 
                    check:
                    if number returned from curr_request < 0:
                        then subtract from total_held_resources
                    else:
                        if number > 0:
                            check if that number + total_held_resources > TOTAL_RESOURCES:
                                 fail that request
                        else: 
                            check if will other proceses will pas with it 
                                make function wich will check if  will pass
                
                how will i know if it will work for each proces besides for this on?
                    create function
                        function takes my list of proceses

                            we then go over each proces finding out how much they still need storing them in a library
                            then we loop over the liabrary ordering the amounts from least to grates 

                            we then check the whole proces on  them orderd.....

            """
        
            if curr_request < 0:
                total_held_resources += curr_request
                print("process sucsesful")
            else:
                throteical_curr = total_held_resources + curr_request
                if throteical_curr > TOTAL_RESOURCES:
                    print(f"process {j} requested {curr_request}, denied")
                else:
                    processes[j].add_resources(curr_request)
                    total_held_resources += curr_request
                    print(f"proces {j} requested {curr_request}, granted")


        
            
    
        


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