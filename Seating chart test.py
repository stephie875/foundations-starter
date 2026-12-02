
#_______________________________________
#DO NOT MODIFY ABOVE THIS LINE:

def get_class_size():
    """ Ask user how big the cclassroom is by asking for rows and columns 
    returns:
    n (int): number of rows in the class
    m (int): number of columns in class
       """

    n = int(input("How many rows are in class: "))
    m = int(input("How many columns are in class: "))
    return(n, m)
    
def print_seating_chart(n, m):
    """ print the first seating chart where everyone is present.
    every seat gets "P" FOR PRESENT. THIS IS THE BASIC NESTED LOOP: one loop for rows, one loop inside it for columns.
    usinf the class size asked above"""
    print()
    print("Students Presence 1")  
    for row in range(1, n+1):
        for col in range(1, m+1):
            print("P", end=" ")
        print()
    
                      
def print_seating_chart_with_absence(n, m):
    """ Prints the second chart and a seat is absent 
    "A" this represents an absent person from a seat
    if the peson is in a row divisible by 3 and a colun divisible  by 4. the person is absent while everyone else is present 
    this shows how an if/elsw inside a nested loop can change just one seat at a time
    using the same class size from above"""
    print("Students Presence 2")  
    for row in range(1, n+1):
        for col in range(1, m+1):
            if row % 3 == 0 and col % 4 == 0:
                print("A", end=" ")
            else:
                print("P", end=" ")
        print()
        
def print_seating_chart_even_absence (n, m):
    """ this prints a third chart, with a different pattern for absence 
    a seat is absent "A" if it is in an even row and an even column. every other seat is present"""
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
    
    print_seating_chart_even_absence (n, m)
 
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________   
if __name__ == "__main__":
    main()

    

    
