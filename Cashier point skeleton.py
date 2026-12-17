
regular_customers = ["anne", "kevin", "jane", "amina","john"]
#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________
def get_info(): 
    """ Add Your DocString Here """
    #Task 1 ask for name and total, then return them 
    #TODO: Add you own code here
    pass
    
def Decide_final_price(name, total): 
    """ Add Your DocString Here """
    #Task 2A:Deal only with the regular customer 
    #Task 2B: Deal only with the total,
    #Task 2C: when both rules apply together, remember only one outcome per customer
    pass  
    
# Do not modify this function
def main():
        name, total = get_info()
        final = apply_discount(name, total)
        print(f"Your final bill is ${final}")
        print("Thank you for shopping with us!")                
    
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________   
if __name__ == "__main__":
    main()
 
