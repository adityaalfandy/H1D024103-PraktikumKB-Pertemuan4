# fakta parent (orangtua anak)
data_parent = [
    ("alya", "bima"),
    ("alya", "satria"),
    ("bima", "david"),
    ("bima", "emma"),
    ("satria", "yunita"),
    ("satria", "grace")
]

#Aturan: Sibling (Saudara Kandung)
# X dan Y adalah saudara jika memiliki orang tua (Z) yang sama dan X != Y[cite: 124, 127]
def get_siblings(target):
    parents = [p for p, c in data_parent if c == target]
    siblings = set()
    for p in parents:
        children = [c for parents, c in data_parent if parents == p and c != target]
        siblings.update(children)
    return list(siblings)

#Aturan : Grandparent (Kakek/Nenek)
# X adalah kakek/nenek Y jika X orang tua Z, dan Z orang tua Y [cite 135,137]
def get_grandparents(target_cucu):
    result = []
    #cari orang tua dari cucu
    parents = [p for p, c in data_parent if c == target_cucu]
    for p in parents:
        #Cari orang tua dari si orang tua (kakek atau nenek)
        grandparents = [gp for gp, child in data_parent if child == p ]
        result.extend(grandparents)
    return result

#uji coba query
print(f"Saudara Bima: {get_siblings('bima')}") #output: ['satria']
print(f"kakek/Nenek Emma: {get_grandparents('emma')}") #output : ['alya']