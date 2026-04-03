class Car:
    def __init__(self, Name:str, Year:int, Creator:str, 
                 Capacity:int, Color:str, Price:float):
        self.__Name = Name
        self.__Year = Year
        self.__Creator = Creator
        self.__Capacity = Capacity
        self.__Color = Color
        self.__Price = Price
        print("Car has created!")

    def __del__(self):
        print(f"Car: {self.Name} has been deleted")

    @property
    def Name(self)->str:
        return self.__Name
    @property
    def Year(self)->int:
        return self.__Year
    @property
    def Creator(self)->str:
        return self.__Creator
    @property
    def Capacity(self)->int:
        return self.__Capacity
    @property
    def Color(self)->str:
        return self.__Color
    @property
    def Price(self)->float:
        return self.__Price
    
    @Name.setter
    def Name(self,value:str)->None:
        self.__Name = value
    
    @Year.setter
    def Year(self,value:int)->None:
        self.__Year = value

    @Creator.setter
    def Creator(self,value:str)->None:
        self.__Creator = value

    @Capacity.setter
    def Capacity(self,value:int)->None:
        self.__Capacity = value

    @Color.setter
    def Color(self,value:str)->None:
        self.__Color = value

    @Price.setter
    def Price(self,value:float)->None:
        self.__Price = value
    
    def __str__(self)->str:
        return f'Name: {self.__Name} Year: {self.__Year} Creator: {self.__Creator} Capacity: {self.__Capacity} Color: {self.__Color} Price: {self.__Price}' 
    
Mycar = Car("Porshe", 2025, "Berlin_Factory", 5, "Red", 35500.99)
print(Mycar)