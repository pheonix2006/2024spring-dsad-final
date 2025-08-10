class AVLNode:
    def __init__(self, product_id, price, description):
        self.product_id = product_id
        self.price = price
        self.description = description
        self.height = 1
        self.left = None
        self.right = None

class AVLTree:
    def __init__(self):
        self.root = None
    
    def height(self, node):
        if node is None:
            return 0
        return node.height
    
    def balance_factor(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)
    
    def update_height(self, node):
        if node is None:
            return
        node.height = max(self.height(node.left), self.height(node.right)) + 1
    
    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        self.update_height(y)
        self.update_height(x)
        
        return x
    
    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        self.update_height(x)
        self.update_height(y)
        
        return y
    
    def insert(self, product_id, price, description):
        self.root = self._insert(self.root, product_id, price, description)
    
    def _insert(self, node, product_id, price, description):
        if node is None:
            return AVLNode(product_id, price, description)
        
        if product_id < node.product_id:
            node.left = self._insert(node.left, product_id, price, description)
        elif product_id > node.product_id:
            node.right = self._insert(node.right, product_id, price, description)
        else:
            node.price = price
            node.description = description
            return node
        
        self.update_height(node)
        
        balance = self.balance_factor(node)
        
        if balance > 1 and product_id < node.left.product_id:
            return self.right_rotate(node)
        
        if balance < -1 and product_id > node.right.product_id:
            return self.left_rotate(node)
        
        if balance > 1 and product_id > node.left.product_id:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        
        if balance < -1 and product_id < node.right.product_id:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        
        return node
    
    def get_min_value_node(self, node):
        current = node
        
        while current.left is not None:
            current = current.left
        
        return current
    
    def delete(self, product_id):
        self.root = self._delete(self.root, product_id)
    
    def _delete(self, node, product_id):
        if node is None:
            return node
        
        if product_id < node.product_id:
            node.left = self._delete(node.left, product_id)
        elif product_id > node.product_id:
            node.right = self._delete(node.right, product_id)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            successor = self.get_min_value_node(node.right)
            
            node.product_id = successor.product_id
            node.price = successor.price
            node.description = successor.description
            
            node.right = self._delete(node.right, successor.product_id)
        
        if node is None:
            return node
        
        self.update_height(node)
        
        balance = self.balance_factor(node)
        
        if balance > 1 and self.balance_factor(node.left) >= 0:
            return self.right_rotate(node)
        
        if balance > 1 and self.balance_factor(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        
        if balance < -1 and self.balance_factor(node.right) <= 0:
            return self.left_rotate(node)
        
        if balance < -1 and self.balance_factor(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        
        return node
    
    def lookup(self, product_id):
        node = self._search(self.root, product_id)
        if node:
            return node.price
        return None
    
    def _search(self, node, product_id):
        if node is None or node.product_id == product_id:
            return node
        
        if product_id < node.product_id:
            return self._search(node.left, product_id)
        return self._search(node.right, product_id)
    
    def range_query(self, id1, id2, price_threshold=None, pattern=None):
        result = []
        self._range_query(self.root, id1, id2, result, price_threshold, pattern)
        return sorted(result)
    
    def _range_query(self, node, id1, id2, result, price_threshold, pattern):
        if node is None:
            return
        
        if node.product_id > id1:
            self._range_query(node.left, id1, id2, result, price_threshold, pattern)
        
        if id1 <= node.product_id <= id2:
            if price_threshold is not None:
                if node.price <= price_threshold:
                    result.append(node.product_id)
            elif pattern is not None:
                if bm_search(node.description, pattern):
                    result.append(node.product_id)
        
        if node.product_id < id2:
            self._range_query(node.right, id1, id2, result, price_threshold, pattern)


def build_bad_char_table(pattern):
    bad_char = {}
    m = len(pattern)
    
    for i in range(m):
        bad_char[pattern[i]] = i
    
    return bad_char

def build_good_suffix_table(pattern):
    m = len(pattern)
    suffix = [m] * m
    
    for i in range(m-2, -1, -1):
        j = i
        while j >= 0 and pattern[j] == pattern[m-1-(i-j)]:
            j -= 1
        suffix[i] = i - j
    
    good_suffix = [m] * m
    
    for i in range(m-1):
        if suffix[i] == i + 1:
            for j in range(m-1-i):
                if good_suffix[j] == m:
                    good_suffix[j] = m - 1 - i
    
    for i in range(m-1):
        good_suffix[m-1-suffix[i]] = m - 1 - i
    
    return good_suffix

def bm_search(text, pattern):
    if not pattern:
        return True
    
    if not text:
        return False
    
    n = len(text)
    m = len(pattern)
    
    if m > n:
        return False
    
    bad_char = build_bad_char_table(pattern)
    good_suffix = build_good_suffix_table(pattern)
    
    i = m - 1
    
    while i < n:
        j = m - 1
        k = i
        
        while j >= 0 and pattern[j] == text[k]:
            j -= 1
            k -= 1
        
        if j < 0:
            return True
        
        char_skip = j - bad_char.get(text[k], -1)
        
        suffix_skip = good_suffix[j]
        
        i += max(char_skip, suffix_skip)
    
    return False

avl_tree = AVLTree()

with open("test_file.txt", "r", encoding='utf-8-sig') as f:
    lines = f.readlines()

n, q = map(int, lines[0].split())

line_index = 1
for i in range(n):
    parts = lines[line_index].strip().split()
    line_index += 1
    
    product_id = int(parts[0])
    price = float(parts[1])
    description = " ".join(parts[2:])
    description = description.strip('"')
    
    avl_tree.insert(product_id, price, description)

with open("output.txt", "w", encoding='utf-8-sig') as out_file:
    for i in range(q):
        query = lines[line_index].strip().split()
        line_index += 1
        
        operation = query[0]
        
        if operation == "LOOKUP":
            product_id = int(query[1])
            price = avl_tree.lookup(product_id)
            
            if price is not None:
                out_file.write(f"{price:.2f}\n")
            else:
                out_file.write("Product ID not found.\n")

        
        elif operation == "INSERT":
            product_id = int(query[1])
            price = float(query[2])
            description = " ".join(query[3:])
            
            avl_tree.insert(product_id, price, description)
        
        elif operation == "DELETE":
            product_id = int(query[1])
            avl_tree.delete(product_id)
        
        elif operation == "RANGE_PRICE":
            id1 = int(query[1])
            id2 = int(query[2])
            price_threshold = float(query[3])
            
            result = avl_tree.range_query(id1, id2, price_threshold=price_threshold)
            
            if result:
                out_file.write(" ".join(map(str, result)) + "\n")
            else:
                out_file.write("No products found in the given range with the specified price.\n")

        elif operation == "RANGE_PATTERN":
            id1 = int(query[1])
            id2 = int(query[2])
            pattern = " ".join(query[3:])
            pattern = pattern.strip('"')
            
            result = avl_tree.range_query(id1, id2, pattern=pattern)
            
            if result:
                out_file.write(" ".join(map(str, result)) + "\n")
            else:
                out_file.write("No products found in the given range with the specified pattern.\n")