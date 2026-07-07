def main():
    number=[1,2,3,4,5,6,7,8,9,10]
    Even_Number=list(filter(lambda x:x%2==0,number))
    
    print(Even_Number)
    print("count of even number is:",len(Even_Number))
    
if __name__=="__main__":
    main()