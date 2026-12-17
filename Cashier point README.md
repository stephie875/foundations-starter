# CSC110 In- class Activity: Aunt's Shop Checkout - Conditionals 

## Overall Task
Students are the cashiers at my aunt's shop. Their goal is to calculate the final order price by evaluating a list of regular customers against specific pricing rules. Because the final outcome depends on who is buying and how much they spend, you will need to use conditional logic (if/else statements) to check each order, applying a discount for eligible regular customers, or awarding a free coupon if the total purchase exceeds a certain amount or just selling at the stated price when no special conditions are met.

### Task 1: Ask user name and items 
List of regular Customers = [anne, kevin, Jane, amina, john] , It will be given to you. Do not modify in the main code.
- remove the 'pass' in this function
- Ask the User for customer's name
- Ask User for Total
- Do not forget to return the the items you just collected

Expected Output
```  
What is your name: jane 
What is your total: 300
```

### Task 2: def decide_Final_Price(name, total)
You will have a set of customers come to you after collecting their names and total you will need to write a conditional to decide their final price:
#### Task 2A: Only think about WHOis buying 
When you come to the shop there is only rule for that day:
 -  Regular customers, get a 10% discount.
 -  Everyone else pays the normal price.
   How would you check if a name is on the regular list?
   What should you return in each case?
Test: `("jane", 100)` should become `90.0`, while a certain `("bob", 100)` should stay `100`

#### Task 2B: Only think about How much they spend 
Now forget about regulars. The shop has only ONE rule for today:
- A bill over 500 gets 2 free coupons
- A bill of 500 or less gets nothing
  How would you check the total?
  What should happen when the total is over 500? What about when it is not?
  Test: `("bob", 600)` gets coupons, `("bob", 100)` gets nothing

 #### Task 2C: Now both rules are true at the same time 
 This is the real shop. A customer can be BOTH  a regular AND have a big bill. There are 4 kinds of Customers. Each customer should get ONLY ONE outcome:
 -  Regular + total 500 or less: gets a 10% discount
 -  Regular + total over 500: 10% discount and 4 free coupons
 -  Not regular + total over 500: 2 free coupons, no change in price
 -  Not regular + total 500 or less: no change in price normal price)
  How can you make python check the cases in order, and stop as soon as it finds the one that fits the listed customer

At the end of each case, write the customer's name telling them why they got the price they have. 
return your final amount 

Your output should look like this :
 Expected output Task 2A:
```
What is your name: jane
What is your total: 100
jane, your a regular! You get 10% off
Your final bill is $90.0
Thank you for shopping with us!

What is your name: bob
What is your total: 100
Your final bill is $100.0
Thank you for shopping with us!
```

Expected output Task 2B: 
```
What is your name: bob
What is your total: 600
bob,Your total bill is over $500, so you get 2 free coupons
Your final bill is $600
Thank you for shopping with us!

What is your name: bob
What is your total: 100
Your final bill is $100.0
Thank you for shopping with us!
```

Expected Output Task 2C:
```
What is your name: anne
What is your total: 600
anne, you're a regular! You get 10% off and your total is over $500, so you get 4 free coupons too!!
Your final bill is $540.0
Thank you for shopping with us!

What is your name: anne
What is your total: 400
anne, you're a regular! You get 10% off
Your final bill is $360.0
Thank you for shopping with us!

What is your name: bob
What is your total: 600
bob,Your total bill is over $500, so you get 2 free coupons
Your final bill is $600
Thank you for shopping with us!
```

### For instructor:
- If a student only checks name OR total, not both they are stuck on "and"
- if a student checks the 500 case first, then the regular customer, the output will not be thesame and they will be confused on the if/ elif order
- if a student prints the discount but forgets to return the final amount, it means the are confused on how to use return and print

