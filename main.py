
from cartographie.carte_build import Map
from products.product_dict import ProdDict

from engine import Engine

prodict = ProdDict
map = Map

eng = Engine(map, prodict)

for prod in eng.prods.values() :
    print(prod)

eng.CreateMap()

print("\n=============================\n")
for prod in eng.prods.values() :
    print(prod)
