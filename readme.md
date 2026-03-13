n (next)
When I used the n command, pdb executed the next line of code but did not go inside a function call. It simply moved to the following line in the current function.

s (step)
The s command stepped into the function being called on that line so I could debug the function line by line.

l (list)
The l command listed the source code around the current line. It also highlighted the line where the debugger was currently paused.

c (continue)
The c command continued running the program normally until it either finished execution or hit another breakpoint.

p model (print)
The p command prints the value of a variable.
For example, p model displayed the value stored in the model variable