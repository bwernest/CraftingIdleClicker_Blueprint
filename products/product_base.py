
class Product() :

    name : str
    need : list[str]
    give : list[str]

    coords : tuple[int, int]

    def __init__(self, name:str, need:list[str]=[], give:list[str]=[]) -> None :
        self.name = name
        self.need = need
        self.give = give
        self.coords = None

    def __repr__(self) -> str :
        return f"<Product {self.name} | {self.need} | {self.give} | {self.coords}>"

    def SetCoords(self, x:int, y:int) -> None :
        self.coords = (x, y)
