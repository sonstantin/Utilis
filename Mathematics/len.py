def Len(var, DEBUG:bool=False):
    "Returns the lengh of the input"
    if type(var).__name__ == "int":
        if DEBUG:
            print(f"{var}: int")
        var = list(str(var))
        return len(var)
    elif type(var).__name__ == "str":
        if DEBUG:
            print(f"{var}: str")
        var = list(var)
        return len(var)
    elif type(var).__name__ == "list" or type(var).__name__ == "tuple":
        if DEBUG:
            print(f"{var}: list / tuple")
        return len(var)
    elif type(var).__name__ == "dict":
        if DEBUG:
            print(f"{var}: dict")
        count = 0
        for part in var:
            count += 1
        return count
    elif type(var).__name__ == "bool":
        if DEBUG:
            print(f"{var}: bool")
        if var == True:
            return 4
        elif var == False:
            return 5
        elif var == None:
            return 4
    elif type(var).__name__ == "float":
         if DEBUG:
             print(f"{var}: float")
         var = list(str(var))
         return len(var)
     
        
if __name__ == "__main__":
    print(Len("String"))
    
