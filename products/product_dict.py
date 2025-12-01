
from .product_base import Product

ProdRaws = [
    ("wood", [], []),
    ("arrow", ["wood"], []),    
    ("bow", ["wood", "arrow"], []),
    ("massue", ["wood"], []),
    ("cuir brut", [], []),
    ("cuir", ["cuir brut"], []),
    ("garde", ["cuir"], []),
    ("épée en bronze", ["garde", "lames de bronze"], []),
    ("lames de bronze", ["lingots de bronze"], []),
    ("lingots de bronze", ["minerai de cuivre", "minerai d'étain"], []),
    ("minerai d'étain", [], []),
    ("minerai de cuivre", [], []),
]

def get_ProdDict() :
    ProdDict = {}
    for ProdRaw in ProdRaws :
        ProdDict[ProdRaw[0]] = Product(ProdRaw[0], ProdRaw[1], ProdRaw[2])
    return update_give(ProdDict)

def update_give(ProdDict:dict[str:Product]) -> list[Product] :
    NeedCount = 0
    for Prod in ProdDict.values() :
        NeedCount += len(Prod.need)
    GiveCount = 0
    while GiveCount < NeedCount :

        for name, Prod in ProdDict.items() :

            for need in Prod.need :
                if name not in ProdDict[need].give :
                    ProdDict[need].give.append(name)

            GiveCount += len(Prod.give)

    return ProdDict

ProdDict = get_ProdDict()
