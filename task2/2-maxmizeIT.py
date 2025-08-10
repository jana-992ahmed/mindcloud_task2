# --- maxmaize it ---
# S = (f(X1) + f(X2) + . . . + f(Xk)) %M
import itertools

try:
    #print("enter the number of lists and the modules")
    k,m = map(int , input().split())
except (IOError , ValueError) as e: # if the user enter something that can not converted into int
    print(f"error reading K and M: {e}")
    exit()
all_lists = []
#print("first enter the number of elements in each list the enter the elements separetly")
for _ in range (k) : 
    try :
        elements = list(map(int , input().split())) [1:] # the list will start with index 1 because the first element is the num of elements
        all_lists.append(elements)
    except (IOError , ValueError) as e:
        print(f"error reading list{_+1} : {e}")
        exit()

max_s = 0 # error handling if the user enter 0 lists

for list in itertools.product(*all_lists):
    squares_sum = 0
    for element in list:
        squares_sum += element ** 2
    result = squares_sum % m

    if result > max_s:
        max_s = result
#print("the final result : ")
print(max_s)