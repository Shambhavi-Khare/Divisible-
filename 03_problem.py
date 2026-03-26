def divisible5(n):
    if(n%5==0):
        return True
    return False

a=[1,3,46,666,457,3333,65]

f=list(filter(divisible5,a))
print(f)