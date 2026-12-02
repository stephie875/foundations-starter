#CSC110 Homework: Classroom Seating Chart- Nested Loops

## Overall Task
students are creating a seating chart  for a classroom. 
- you are the new class prefec, and today is a monday morning. your teacher walks in and wants to know the number of students present in class and asks you to make a presence sheet for the class.
- you look around and notice the classroom arrangement is in a row and column manner, where some seats are full and others empty. YOur job job is to build a program that can draw the whole classroom, for any given class size.

## what to know 
By the end of this, students will be able to see how one loop inside another loop can draw a whole room.
thinking of the outer loop as walking down the rows. One row at a time, while the inner loop walks across the seas in that row. one seat at a time

### Task 1: get_class_size() 
In "get_class_size ()" use python function "input" to ask the user for numerical information about the class:
1.Ask the user the number of rows.
2.Ask the user the number of columns
3.Return both numbers to main as "rows" and "cols"


### Task 2 : print_seating_chart(n, m)
Use returned numbers to make a nested loop that prints the full classroom. it is a perfect day, where everyone came to class. Every seat in the room should showP for Present. Your ideal classroom should have 4 rows and 5 columns.

1. create a loop for row that prints all rows from 1 to rows
2. Create another loop for columns that prints all columns
3. Use code inside inner loop to print "p" for each seat.
4. print outcomes(tables)

   Your print should look like this:
```
Students Presence 1
P P P P P 
P P P P P 
P P P P P 
P P P P P 
 ```

   ### Task 3:def print_seating_chart_with_absence(n,m)
   print seating chart with an absent student.
   imagine the next day, one person fell sick and didn't come to class.
   That person is in Row 3, Column 4.

   Modify the code generated above to include absences to create a new version of the chart:
   1. For this task, your instructor tells you which student is absent. ( EXAMPLE the person in row 3, column 4 is absent).
   2. Inside the inner loop, add code to print the absent student:
      - If the student is absent print "A"
      - Else, print "P"


    Your Print should look like this:
```
Students Presence 2
P P P P P 
P P P P P 
P P P A P 
P P P P P
   ```
   ### Task 4: print_seating_chart_even_absence(n,m)
   on friday, the rule changes again.
   this time, if your seat us on an even row and an even column you are absent.
   In this task, you draw the third chart with this new rule, using thesame nested loop from the task above, only the inside rule changes still using the same class size from the beginning.

   ```
Students Presence 3
P P P P P 
P A P A P 
P P P P P 
P A P A P
```
