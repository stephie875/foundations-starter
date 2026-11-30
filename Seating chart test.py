# Name
#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________
def get_class_size():
    """ Ask user to input the number of rows and columns
        then makes a class setup using s as the number of students present for that day
       """

    n = int(input("How many rows are in class: "))
    m = int(input("How many columns are in class: "))
    return(n, m)
    
def print_seating_chart(n, m):
    """ Add your Docstring Here """
    print()
    print("Students Presence 1")  
    for row in range(1, n+1):
        for col in range(1, m+1):
            print("P", end=" ")
        print()
    
                      
def print_seating_chart_with_absence(n, m):
    """ Add your Docstring Here """
    print("Students Presence 2")  
    for row in range(1, n+1):
        for col in range(1, m+1):
            if row % 3 == 0 and col % 4 == 0:
                print("A", end=" ")
            else:
                print("P", end=" ")
        print()
        
def Class_absence (n, m):
    """ Add your Docstring Here """
    print("Students Presence 3")  
    for row in range(1, n+1):
        for col in range(1, m+1):
            if row % 2 == 0 and col % 2 == 0:
                print("A", end=" ")
            else:
                print("P", end=" ")
        print()

def main():
    n, m = get_class_size()
    print_seating_chart(n, m)
    print()
    
    print_seating_chart_with_absence(n, m)
    print()
    
    Class_absence (n, m)
 
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________   
if __name__ == "__main__":
    main()

    

    
