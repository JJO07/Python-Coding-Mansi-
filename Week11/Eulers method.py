def f(x,y):
    return 2*x**2*y

# store initial parameters
num_steps = 15
t0 = 1

tn = t0 # first value of t n
for i in range(0,num_steps):
    tnext = 2 * tn + 1 # calculate t n+1
    print(tnext)
    tn = tnext # store t n+1 as t n ready for next
