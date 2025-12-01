
from products.product_base import Product

import numpy as np
from numpy.random import randint as rd

class Engine() :

    map : dict
    prods : dict[str:Product]
    origin : str = None
    links : list[list[tuple[int, int]]]

    maxX : int
    minX : int
    maxY : int
    minY : int

    range : int
    
    def __init__(self, Map:dict, ProdDict:dict[str:Product]) -> None :
        self.map = Map
        self.prods = ProdDict
        self.links = []

        self.maxX = 20
        self.minX = -20
        self.maxY = 20
        self.minY = -20

        self.range = 5
    
    def SetOrigin(self, origin:str) -> None :
        self.origin = origin

    def InitializeMap(self) -> None :
        if self.origin is None :
            for name, prod in self.prods.items() :
                if len(prod.need) == 0 :
                    self.SetOrigin(name)
                    break

    def CreateMap(self) -> None :
        
        # Initialisation
        self.InitializeMap()
        assert self.origin is not None, "No origin defined"
        self.prods[self.origin].SetCoords(0, 0)
        CountPin = 1
        CountProd = len(list(self.prods.keys()))

        # Loop
        while CountPin < CountProd :
            for name, prod in self.prods.items() :
                # Not pinned
                if prod.coords is None :
                    # All needs pinned
                    PinnedNeeds = [self.prods[subprod].coords is not None for subprod in prod.need]
                    if False not in PinnedNeeds :

                        self.PlaceProd(name)
                        while not self.PlacementValid(name) :
                            self.PlaceProd(name)
                        CountPin += 1
    
    def PlaceProd(self, name) -> None :
        NeedCoords = []
        for subprod in self.prods[name].need :
            NeedCoords.append([subprod, [self.prods[subprod].coords]])

        if len(NeedCoords) == 0 :
            coords = (self.getX(), self.getY())
            self.prods[name].coords = coords
        
        else :
            elem = rd(0, len(NeedCoords))
            InitCoords = self.prods[NeedCoords[elem][0]].coords
            X = rd(max(InitCoords[0]-self.range, self.minX), min(InitCoords[0]+self.range+1, self.maxX))
            Y = rd(max(InitCoords[1]-self.range, self.minY), min(InitCoords[1]+self.range+1, self.maxY))
            self.prods[name].coords = (X, Y)
    
    def PlacementValid(self, name:str) -> bool :
        prod = self.prods[name]
        ProdCoords = prod.coords
        for NeedName in prod.need :
            need = self.prods[NeedName]
            NeedCoords = need.coords
            if not self.CheckNewLink(ProdCoords, NeedCoords) :
                return False
        
        for NeedName in prod.need :
            need = self.prods[NeedName]
            NeedCoords = need.coords
            self.links.append([ProdCoords, NeedCoords])

        return True

    def CheckNewLink(self,
                  coords1:tuple[int, int], coords2:tuple[int, int]
                  ) -> bool :
        NewLink = [coords1, coords2]
        for link in self.links :
            if not self.CheckLinks(NewLink, link) :
                return False
        return True

    def CheckLinks(self, link1:list, link2:list) -> bool :
        # a1*x + b1*y + c1 = 0
        (x1, y1), (x2, y2) = link1
        a1 = y2 - y1
        b1 = x1 - x2
        c1 = -a1*x1 - b1*y1

        # a2*x + b2*y + c2 = 0
        (x3, y3), (x4, y4) = link2
        a2 = y4 - y3
        b2 = x3 - x4
        c2 = -a2*x1 - b2*y3

        xc = ( b2/b1*c1-c2 ) / ( a2-b2/b1*c1 )
        yc = ( a1*xc + c1 ) / -b1

        allX = [xc, x1, x2, x3, x4]
        allY = [yc, y1, y2, y3, y4]

        if xc != min(allX) and xc != max(allX) :
            return False
        if yc != min(allY) and xc != max(allY) :
            return False

        return True

    def getX(self) -> int :
        return rd(self.minX, self.maxX+1)
    
    def getY(self) -> int :
        return rd(self.minY, self.maxY+1)