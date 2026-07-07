def main():
    String=["apple","banana","Mango","chiku","watermelone","maskmelone","cat"]
    Even_Number=list(filter(lambda x:len(x)>5,String))
    print(Even_Number)
    
if __name__=="__main__":
    main()