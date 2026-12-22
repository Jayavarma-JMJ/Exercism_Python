class Matrix:
    def __init__(self, matrix_string):
        
        self.rows = [
            [int(row_item) for row_item in row.strip().split(" ")]
            for row in matrix_string.split("\n")
        ]
                          
        self.columns = [
            [row[col_index] for row in self.rows]
            for col_index in range(len(self.rows[0]))
        ]
            

    def row(self, index):
        return self.rows[index - 1]

    def column(self, index):
        return self.columns[index - 1]
