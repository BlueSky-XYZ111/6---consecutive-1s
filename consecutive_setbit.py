def consecutive_setbit(n):
    count = 0
    max_count = 0 
    while n != 0 :
        n = n & (n << 1)
        count += 1
        max_count += 1 
    
    return max_count
    
print(consecutive_setbit(int(input("Enter the number: "))))