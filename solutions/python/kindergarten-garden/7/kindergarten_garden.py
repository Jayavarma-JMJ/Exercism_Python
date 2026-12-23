""" Dummy  """

# pylint: disable=too-few-public-methods
class Garden:
    """ Dummy """
    STUDENT_LIST = ("Alice", "Bob", "Charlie", "David", "Eve", "Fred", "Ginny", "Harriet", "Ileana", "Joseph", "Kincaid", "Larry")
    PLANT_NAMES = {
            "G": "Grass", 
            "C": "Clover", 
            "R": "Radishes",
            "V": "Violets",
        }
    
    def __init__(self, diagram, students = STUDENT_LIST ):
        """ Dummy """
        self.diagram =  diagram.split("\n")
        self.students = sorted(students)

    def plants(self, student):
        """ DUmmy """
        target_index = self.students.index(student)

        target_plants = [ plants
            for plantrow in self.diagram
            for plants in plantrow[(2*target_index):((2*target_index)+2)]
        ]

        return [ self.PLANT_NAMES[plant]
                for plant in target_plants      
        ]
