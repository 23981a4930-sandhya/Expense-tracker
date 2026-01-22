expenses=[]
def  Expense_add(amount,category):
  expeneses.append({"Amount":amount,"Category":category})
def total():
  t=0
  for i in expenses:
    t+=expenses["Amount"]
  print("Total expenses",t)
Expense_add("Food",2000)
Expense_add("Cloths",1500)
Expenses_add("Grocerocies",6000)
total()
  
