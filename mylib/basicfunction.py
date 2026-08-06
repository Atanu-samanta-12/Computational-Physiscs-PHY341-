# Function for evaluation of factorial 

def fact(n):
    if n == 1 or n == 0 :
        return  1
    else:
        return n * fact(n-1)

# sum of first n even and odd number

def sum_even_odd(n,str): # str should be either odd or even 
    if str == "even":
        sum_even = 0 # assigning some initial value 
        for i in range(2,(n*2)+1,2):
            sum_even += i 
        return sum_even
    elif str =="odd":
        sum_odd = 0
        for j in range(1,(n*2)+1,2):
            sum_odd += j
        return sum_odd
    else:
        return " error : syntax is not correct "
    

