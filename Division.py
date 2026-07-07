def main():
    numbers=[1,2,3,4,5,6,7,8,9,10]
    DivisibleBy3=list(filter(lambda x:x%3==0 ,numbers))
    DivisibleBy5=list(filter(lambda x:x%5==0 ,numbers))
    print("divisible by 3 ",DivisibleBy3)
    print("divisible by 5 ",DivisibleBy5)
    
if __name__=="__main__":
    main()