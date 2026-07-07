def main():
    a=[1,2,3,4,5,6,7,8,9,10]
    
    result=list(map(lambda x:x*x,a))
    print(f"number of {a}  square is ",result)

if __name__=="__main__":
    main()