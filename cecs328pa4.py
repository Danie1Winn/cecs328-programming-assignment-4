class OceanNode:
    def __init__(self, animal=set(), left=None, right=None):
        self.animal = animal
        self.left = left
        self.right = right

def ocean_explore(area, search_animals):
    # prevent edge of where empty tree is passed
    if not area:
        return (False, 0)