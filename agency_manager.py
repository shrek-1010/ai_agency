from datetime import datetime
client_name=input("Client's name is:")

# service_history
service_history=[]
menu=['ai','web','data']
print("menu:AI_Chatbot,Web Scraping,Data Cleaning")
#services
grand_total=0
# for looping through the number of services we provide at the --pro_start
pro_start=0 
project_num=int(input("no. of services being provided:"))

while pro_start<=project_num:
    menu_input=input("Choose services from menu").lower()

    
   
    if menu_input=='done':
        for i in service_history:
            print(i)
        print(f"grand total:{grand_total}")
        break

    # undo part
    elif menu_input=='undo':
        if service_history:
            removed=service_history.pop()
            print(f"removed:{removed}")
            removed_cost=int(removed.split(":$")[1])
            grand_total-=pro_cost
        else:
            print("nothing to be removed")
        continue

    # menu_input actually in menu

    if menu_input in menu:
        try:
             pro_cost=int(input("cost for service:"))
        except ValueError:
            print("INVALID INPUT,please enter a number")
            continue
       
        pro_start+=1
        service_history.append(f"{menu_input}:${pro_cost}")
        grand_total+=pro_cost
        # print(grand_total)
    
    
        
    
# service list program
def show_menu():
    print(menu)

show_menu()

# calculating discount
def calculate_discount(bill_amount):
    if bill_amount>1000:
        return bill_amount*0.9
    else:
        return bill_amount
    return bill_amount

# printing the final recipt
def print_receipt(history,total):
    for item in service_history:
        print(item)
    print(f"Issued on:{datetime.now()}")
    return grand_total

print_receipt(service_history,grand_total)
calculate_discount(grand_total)



         
        
# print(f'grand total is: {grand_total}')

# # discount
# if grand_total>1000:
#     grand_total_d=grand_total-grand_total*0.15
#     print("after discount",grand_total_d)

# hourly_rate=float(input("Hourly rate for service:"))
# estimated_hours=float(input("estimated hours for service:"))
# total_cost=float(hourly_rate*estimated_hours)
# print(f"total cost for {client_name}: ${total_cost:.2f}")
# is_discounted=total_cost>5
# print("Discount applied:",is_discounted)
# discount=total_cost*0.1
# final_price=total_cost-discount
# print(f"final price for{client_name}:${final_price:.2f}")
# vip_list=['A','B','C']
# if client_name in vip_list:
#     print("VIP eligible discount")
