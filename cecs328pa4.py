class OceanNode:
    def __init__(self, animal=set(), left=None, right=None):
        self.animal = animal
        self.left = left
        self.right = right

def ocean_explore(area, search_animals):
    # prevent edge of where empty tree is passed
    if not area:
        return (False, 0)
    
    # list to act as a queue for breadth first search
    # stores tuples (current_node, current_depth)
    queue = [(area, 0)]

    while queue:
        # pop first element from front of queue
        current_node, current_depth = queue.pop(0)

        # issubset to check if one set is fully contained within another
        if search_animals.issubset(current_node.animal):
            return (True, current_depth)
        
        # when theres no match, add children to queue to search next depth level
        if current_node.left: queue.append((current_node.left, current_depth + 1))
        if current_node.right: queue.append((current_node.right, current_depth + 1))

    # when queue is empty and no match was found
    return (False, 0)