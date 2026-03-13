import sys

def count_students():

    while True:
  
        n = int(input())
        
        if n == 0:
            break

        disciplines = {}
        

        for i in range(n):
            line  = input().split()
            line_int = [int(char) for char in line]
            line_int = tuple(sorted(line_int))

            if line_int in disciplines:
                disciplines[line_int] += 1
            else :
                disciplines[line_int] = 1


        frequencies = list(disciplines.values())
 
        max_value = max(frequencies)
        all_equal = all(f == frequencies[0] for f in frequencies)

        if all_equal :
            print(n)
        else:
            print(max_value)
        
    

        

        
  
  
        


  
        
    
    

        
    

if __name__ == "__main__":
    count_students()