# CSC110 In- class Activity: Aunt's Shop Checkout - Conditionals 

## Overall Task
Students are the cashiers at my aunt's shop. Their goal is to calculate the final order price by evaluating a list of regular customers against specific pricing rules. Because the final outcome depends on who is buying and how much they spend, you will need to use conditional logic (if/else statements) to check each order,  applying a discount for eligible regular customers, or awarding a free coupon if the total purchase exceeds a certain amount or just selling at the stated price when no special conditions are met.

### Task 1: Ask user name and items 
List of regular Customers = [anne, kevin, Jane, amina, john] , It will be given to you. Do not modify in the main code.
- remove the 'pass' in this function
- Ask the User for first and last name
- Ask User for Total
- Do not forget to return the the items you just collected

Expected Output
```  
What is your name: jane 
What is your total: 300
```

  ### Task 2: def apply_discount(name, total)
You will have a set of customers come to you after collecting their names and total you will need to write a conditional to decide their final price:

 - If their name is on the regular customers list and their total is below 500, they get a 10% discount.
 - if the customer's name is in the list and their total is above 500 they get both the discount and a 2 free coupons.
 - If the customer's name is not on the regular customers list but his total is above 500, they get 2 free coupons but no change in their price.
 - if the customer is not a regular and their price is below 500, they get their normal price.
 - Return your final amount
  At the end of each case, write the customer's name telling them why they got the price they have. 

Your output should look like this :
```
What is your name: anne
What is your total: 400
anne, your a regular! You get 10% off
Your final bill is $360.0
Thank you for shopping with us!
Move to next client (y/n): y
What is your name: kevin
What is your total: 600
kevin, your a regular! You get 10% off
And Your total bill is over $500, so you get 2 free coupons
Your final bill is $540.0
Thank you for shopping with us!
Move to next client (y/n): y
What is your name: me
What is your total: 600
me,Your total bill is over $500, so you get 2 free coupons
Your final bill is $600
Thank you for shopping with us!
Move to next client (y/n): y
What is your name: you
What is your total: 50
Your final bill is $50
Thank you for shopping with us!
Move to next client (y/n): n
```

### For instructor:
- If a student only checks name OR total, not both they are stuck on "and"
- if a student checks the 500 case first, then the regular customer, the output will not be thesame and they will be confused on the if/ elif order
- if a student prints the discount but forgets to return the final amount, it means the are confused on how to use return and print

