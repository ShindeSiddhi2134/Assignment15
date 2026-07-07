from functools import reduce
def main():
    a=[1,2,3,4,5,6,7,8,9,10]
    MinimumElement=reduce(lambda x,y:x if x<y else y,a)
    print(MinimumElement)
if __name__=="__main__":
    main()