# Name:
regular_customers = ["anne", "kevin", "jane", "amina","john"]
#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def get_info(): 
    """ Add Your DocString Here """
    #Task 1
    name = input()
    total = input()
    #TODO: Add you own code here
    pass


def apply_discount(name, total): 
    """ Add Your DocString Here """
    #Task 2 
    #TODO: Add you own code here
    pass  
    

# Do not modify this function
def main():
    while True:
        name, total = get_info()
        final = apply_discount(name, total)
        print(f"Your final bill is ${final}")
        print("Thank you for shopping with us!")
        next = input("Move to next client (y/n): ")
        if next == "y":
            continue
        else:
             break
            
    
             
    
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________   
if __name__ == "__main__":
    main()
 
