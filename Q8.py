# program to take a list in filter and gives a list of numbes which are divisble by 3 and 5

def div_by_3_5(data):
    
    if data%3==0 and data%5==0:
        return data

      
     


list_sq=lambda work_to_do, data : filter(work_to_do,data)


def main():

    no_list=[]

    times=int(input("how much numbers do you want to add :"))
    

    for i in range(0,times):
        ele=int(input("enter the number to add in list for checking : "))
        no_list.append(ele)
    print("the numbers in lisst are :",no_list)

    
    ret=list(list_sq(div_by_3_5,no_list))
    print("the numbeers which are divisible by 3 and 5 are:",ret)

if __name__=="__main__":
    main()        