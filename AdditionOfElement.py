from functools import reduce

def main():
    a=[1,2,3,4,5,6,7,8,9,10]
    Addition_Of_Element=reduce(lambda x,y:x+y,a)
    print(Addition_Of_Element)
if __name__=="__main__":
    main()