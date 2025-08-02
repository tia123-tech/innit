class abc:
    def sum(self, n , target):
        lookUp = {}
        for i, j in enumerate(n):
            if target-j in lookUp:
                return (lookUp[target-j],i)
            lookUp[j] = i 
value = int(input("Enter a number you want to search"))
print("index1 = %d , index2 = %d " % abc() .sum((10,20,30,40,50,60,70),value))