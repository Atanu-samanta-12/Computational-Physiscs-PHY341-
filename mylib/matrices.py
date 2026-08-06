# matrix operation

class Matrices:
    '''
    This class is use to perform different matrices operations  
    '''
    def __init__(self,data):
        self.data = data
        self.row = len(data)
        self.col = len(data[0])


    def display(self):
        width = max(len(str(x)) for row in self.data for x in row)
        for i in range(self.row):
            for j in range(self.col):
                print(f"{self.data[i][j]:>{width}}" , end=" ")
            print()

    def multiply(self,other):
        c = [[0 for p in range(self.row)]for q in range(other.col)]
        if self.col == other.row:
            for i in range(self.row):
                for j in range(other.col):
                    for k in range(self.col):
                        c[i][j] += self.data[i][k]*other.data[k][j]

            return Matrices(c)

        else:
            return ("error: dimension mismatch!")






    
        


