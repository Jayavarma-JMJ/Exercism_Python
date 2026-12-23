class Garden:
    
    def __init__(self, diagram, students = ["Alice", "Bob", "Charlie", "David", "Eve", "Fred", "Ginny", "Harriet", "Ileana", "Joseph", "Kincaid", "Larry"]):
        self.diagram = [
            plantrow for plantrow in diagram.split("\n")
        ]
        self.students = sorted(students)
        self.plant_names = {
            "G": "Grass", 
            "C": "Clover", 
            "R": "Radishes",
            "V": "Violets",
        }

    def plants(self, student):
        target_index = self.students.index(student)

        target_plants = [ plants
            for plantrow in self.diagram
            for plants in plantrow[(2*target_index):((2*target_index)+2)]
        ]

        return [ self.plant_names[plant]
                for plant in target_plants      
        ]
