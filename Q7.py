# program to take a list in filter and gives a str which have len>5

def chkstr(data):
    if len(data)>5:
        return data
      
     


list_sq=lambda work_to_do, data : filter(work_to_do,data)


def main():

    name_list=[]

    times=int(input("how much names do you want to add :"))
    

    for i in range(0,times):
        ele=input("enter the names to add in list : ")
        name_list.append(ele)
    print("the elements in list are :",name_list)

    
    ret=list(list_sq(chkstr,name_list))
    print("the list of names  are :",ret)

if __name__=="__main__":
    main()        