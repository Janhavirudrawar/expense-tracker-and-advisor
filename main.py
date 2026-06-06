import database
from datetime import date , timedelta
import ai_explainer
# print("program is running..")
# print("Radhe krishn")
# print("ALL INCOME ROWS:", database.get_income())


def savings_percentage():
    income = database.total_income()

    savings=database.remaining_amount()
    savingpercent = (savings/income)*100 if income != 0 else 0
    return savingpercent

def give_allcategory():
    category_wise_expense={}
    rowss = database.return_category()

    for category , amount in rowss:
        if category in category_wise_expense:
            category_wise_expense[category] += amount

        else:
            category_wise_expense[category] = amount
    return category_wise_expense

def highest_category():
    
    exm = give_allcategory()

    if not exm:
        return None , 0
    ans = 0
    answer = None


    for key , value in exm.items():
        if value > ans:
            ans = value
            answer = key

    return answer , ans

def most_spent():

    dicti = {}
    today= date.today()
    month_start_str = today.strftime("%Y-%m")
    allexpenses = database.get_expense()
    month_total=0

    for _,exp_date,_,amt in allexpenses:

        if exp_date and exp_date.startswith(month_start_str):

            if exp_date in dicti:
                dicti[exp_date] = dicti[exp_date] + amt
            else:
                dicti[exp_date]=amt

    if not dicti:
        return None
    
    most_spent_day = max(dicti , key=dicti.get)
    amt = dicti[most_spent_day]

    
    month_total = sum(dicti.values())

    return most_spent_day, amt , month_total

def month_income():

    daily_income = {}
    today= date.today()
    month_start_str = today.strftime("%Y-%m")
    allincome = database.get_income()
    month_total=0

    for _,exp_date,_,amt in allincome:

        if exp_date is not None and exp_date.startswith(month_start_str):
            amt = int(amt)
    
            if exp_date in daily_income:
                daily_income[exp_date] = daily_income[exp_date] + amt
            else:
                daily_income[exp_date]=amt

    if not daily_income:
        return 0
    
    

    for amt in daily_income.values():
        month_total = month_total + amt

    return month_total

def rem_day():
    today= date.today()
    x=today.month
    y=today.year

    if(x<12):
        newdt = date(y , x+1 , 1)
    if(x==12):
        newdt = date(y+1 , 1 ,1)

    last_day = newdt - timedelta(days=1)
    remaining_days = (last_day - today).days + 1
    return remaining_days


def monthly_insights():
    max_spent_cat , max_spent_amt = highest_category()
    result = most_spent()
    if result is None:
      return {
          "Error" : True,
          "Message" : "No expenses found for this month."   }  

    most_spent_day , most_spent_amt , total_amt_month = result
    money_left = database.remaining_amount()
   

    return {
           "Monthly_expense" : total_amt_month,
           "Remaining_balance" :money_left,
           "Most_spent_day" : most_spent_day , 
           "Most_spent_amount" : most_spent_amt,
           "Most_spent_category" : max_spent_cat,
           "Most_spent_category_amount" : max_spent_amt}

def can_i_buy_this(price):

    monthly_income = month_income()
    result = most_spent()

    
    # SAFE INITIAL VALUES
  
    monthly_expense = 0
    avg_new = 0
    decision = {}

    
    # MONTHLY EXPENSE
    
    if result is None:
        decision = {
            "Status": "INSUFFICIENT_DATA",
            "Message": "No expenses found for this month."
        }
    else:
        _, _, monthly_expense = result

  
    # BASIC CALCULATIONS
   
    left_amount = database.remaining_amount()
    today = date.today()
    dayy = today.day

    avg_now = monthly_expense / max(dayy, 1)
    after_balance = left_amount - price
    remaining_days = rem_day()

    
    # EDGE CASES FIRST
  
    if after_balance < 0:
        decision = {
            "Status": "Rejected",
            "Message": "You don't have sufficient balance to purchase it!"
        }

    elif remaining_days == 0:
        decision = {
            "Status": "MONTH_ENDED",
            "Message": "Month has ended!"
        }

    else:
        
        # NORMAL LOGIC
        
        avg_new = after_balance / remaining_days

        if avg_new >= avg_now:
            decision= {
                "Status": "SAFE",
                "Message": "The purchase does not reduce your daily spending limit."
            }

        elif avg_new >= avg_now / 2:
            decision= {
                "Status": "Warning",
                "Impact": avg_now - avg_new,
                "Message": "Your daily budget will reduce. Avoid non-essential spending."
            }

        else:
            decision= {
                "Status": "Risky",
                "Impact": avg_now - avg_new,
                "Message": "This purchase will heavily reduce your budget."
            }

   
    # FINAL SUMMARY
    
    summary = {
        "Monthly_income": monthly_income,
        "Spent_till_today": monthly_expense,
        "Balance_left": left_amount,
        "Days_passed": dayy,
        "Days_remaining": remaining_days,
        "Current_daily_avg": avg_now,
        "Daily_avg_after_purchasing": avg_new,
        "Item_price": price,
        "Balance_after_purchasing": after_balance,
        "decision": decision
    }

    return summary

def menu():

    while True:
        print("___MENU_CLI__")

        print("1. ADD INCOME")
        print("2. ADD EXPENSE")
        print("3. VIEW TOTAL INCOME")
        print("4. VIEW TOTAL EXPENSE")
        print("5. VIEW EXPENSE DETAILS")
        print("6. CATEGORY WISE EXPENSE")
        print("7.MONTHLY INSIGHTS")
        print("8. CAN I BUY THIS?")
        print("9. EXIT")


        try:
           opt = int(input("Enter the option!   "))

        except ValueError:
            print("Enter a valid number!")
            continue

        if opt == 1:
            sources = input("Enter the source ")
            amountt = int(input("Enter the amount "))
            database.add_income(sources , amountt)

        elif opt==2:
            category = input("Enter the category of expense  ")
            amount = int(input("Enter the amount you spent  "))
            database.add_expense(category , amount)

        elif opt==3:
            print(database.total_income())
            
        elif opt==4:
            print(database.total_expense())

        elif opt==5:
            print(database.get_expense())

        elif opt==6:
            print(give_allcategory())

        elif opt==7:
            print(monthly_insights())

        elif opt == 8:
            try:
                  price = int(input("Enter the price of item: "))

                  summary = can_i_buy_this(price)
                  print(summary)

                  ai_text = ai_explainer.explain_decision(summary)
                  print("AI Explanation:")
                  print(ai_text)


        # If logic returned an error
                #   if summary.get("Error", False):
                #       print("AI Explanation:")
                #     #   print(summary["Message"])
                #       print(summary["Decision"])
                #   else:
                  
            except ValueError:
                  print("Please enter a valid number.")


        

        else:
            print("EXITING THE PROGRAM...")
            break




if __name__ == "__main__":
    menu()





