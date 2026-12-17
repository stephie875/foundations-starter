# Name
regular_customers = ["anne", "kevin", "jane", "amina","john"]
def get_info():
    """ asks the user for their name and total and returns the value"""
    name = input("What is your name: ")
    total = float(input("What is your total: "))
        
    return(name, total)

def decide_final_price(name, total):
    """ Applies some rules to decide the final price or reward of the client if any is applied  """
    if name in regular_customers and total < 500:
        discount = total * 0.10
        final = total - discount
        print(f"{name}, your a regular! You get 10% off")
        
    elif name in regular_customers and total > 500 :
        print(f"{name}, your a regular! You get 10% off")
        print("And Your total bill is over $500, so you get 4 free coupons")
        discount = total * 0.10
        final = total - discount
           
    elif total > 500:
        print(f"{name},Your total bill is over $500, so you get 2 free coupons")
        final = total
         
    else:
        final = total
            
    return (final) 
                   
# Do not modify this function
def main():
    while True:
        name, total = get_info()
        final = decide_final_price(name, total)
        print(f"Your final bill is ${final}")
        print("Thank you for shopping with us!")
        next = input("Move to next client (y/n): ")
        if next == "y":
            continue
    
        else:
             break 
              
# Do not modify these two lines
if __name__ == "__main__":
    main()
