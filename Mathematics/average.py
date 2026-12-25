def average(var:list):
    devider = len(var)
    Sum = 0
    for part in var:
        try:
            var = part / 2
        except Exception as e:
            print(e)
            raise TypeError("Please consider using Intsegers or Floats as Arguments!")
        Sum += part
    return sum / float(devider)
def median(var:list):
    var = sorted(var)
    return var[int(len(var) / 2)]
    
if __name__  == "__main__":
    print(average([1,2,3,4.5,5,6,7]))
    print(median([1,2,3,4.5,5,6,7]))
    
            
