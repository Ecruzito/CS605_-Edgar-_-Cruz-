
# CSCI 605 Binary Search Tree Assignment # 5

# Part 1: BST Implementation
# Note: BST is a data structure that organizes values, so it can be searched efficiently.
# Node class represents individual building blocks.
# BST class is the structure that holds all the building blocks together.
# Smaller keys are placed to the left.
# Larger keys are placed to the right.


#Create Node class
# --------------------------------------------------

import random #allows Python to generate random values and randomly rearrange elements in a list
import sys   #increase the recursion limit (trials)

sys.setrecursionlimit(10000) # Allows for deeper recursion for the ascending BST with 2000 nodes



class Node:
    def __init__(self, key):  # Stores the value (key) inside this node.

        # Before insertion, let's do the following:
        self.key = key
        self.left = None  # None means that the child does not exist on left side
        self.right = None # None means that the child does not exist on right side

# Create BST class
# --------------------------------------------------
class BST:  #The root is the first node in the tree.
    def __init__(self):
        self.root = None  # Note: root is empty when the tree is first created.

# Apply insert key into BST
# ----------------------------------------------------------------------------------
# insert key: Adds a new key (value) to BST
    def insert(self, key):
        new_node = Node(key)  # Create a new node containing the key.

        # Note: if the tree is empty, the new node becomes the root of the BST.
        if self.root is None:
            self.root = new_node
            return

        current = self.root  # Starts searching from the root.

        # Continue until there is an empty position.
        while True:
            if key < current.key:  # If the key is smaller, move to the left.

                # If the left child is empty, insert here.
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left # continue searching left

            # If the key is larger, move to the right.
            else:
                # If the right child is empty, insert here.
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right     #continue searching right.

#Apply Inorder Traversal
# --------------------------------------------------------------------------------
# Returns keys/values in ascending order
    def inordertraversal(self): #Analyze nodes from smallest to largest
        self._inorder(self.root) # start at root
    def _inorder(self, current): #visit each node

        if current is None:   # Stop when there is no node.
            return
        self._inorder(current.left) # move through (traverse) the left subtree.
        print(current.key, end=" ")

        self._inorder(current.right) # move through (traverse) the left subtree.

# Apply Search
# ---------------------------------------------------------------------------------
# Checks whether a key/value exists in BST
    def search(self, key):

        current = self.root  # Start searching from the root.

        # Include while loop until a node exists.
        while current is not None:

            # If the key/number matches, stop.
            if key == current.key:
                return True

            # If key/number is smaller, search the left subtree.
            elif key < current.key:
                current = current.left

            # If key/number is larger, search the right subtree.
            else:
                current = current.right
        return False # Once reach None, then key was not found.

    def search_comparisons(self, key): #counts how many nodes are examined when searching for a specific key in the BST.
        current = self.root   #starts searching from the root of the BST
        comparisons = 0       #initialize the comparison counter to zero

## continue searching while current node exists
        while current is not None:
            comparisons += 1

            if key == current.key:                 # If key is found, return the number of comparisons.
                return comparisons
            elif key < current.key:                #if key is smaller, search left subtree.
                current = current.left
            else:                                  #if key is larger, search right subtree.
                current = current.right

        return comparisons                  #returns the total comparisons if key is not found.
#Apply height
#---------------------------------------------------------------------------------
# Calculates the height of BST

    def height(self):
        return self._height(self.root)

    # calculate the height
    def _height(self, current):

        # If there is no node, its height is -1
        if current is None:
            return -1

        # calculates the height of the left subtree
        left_height = self._height(current.left)

        # calculates the height of the right subtree
        right_height = self._height(current.right)

        # returns the larger height plus 1
        return max(left_height, right_height) + 1

#Apply nodeDepth
#-----------------------------------------------------------------------------------------
#Note: nodeDepths() calculates the depth of each node

    def nodedepths(self):
        self._nodedepths(self.root, 0)

    # calculate node depths.
    def _nodedepths(self, current, depth):

        # Stop when there is no node.
        if current is None:
            return

        # Print the current node and its depth.
        print("Node:", current.key, "Depth:", depth)

        # Visit the left child.
        self._nodedepths(current.left, depth + 1)

        # Visit the right child.
        self._nodedepths(current.right, depth + 1)


# --------------------------------------------------
# Testing the Node class

node = Node(50)  # Create one node containing the key 50.

# Checks the node's key and its children.
print("Node key:", node.key)
print("Left child:", node.left)
print("Right child:", node.right)

# Note: A new BST's root will initially be None because the tree is empty.


# ----------------------------------------------------------------------------------------------------
#Test the insert method

# Create a new BST.
tree = BST()

# Check whether the tree has a root before insertion.
print("Initial root:", tree.root)

# Insert the keys 50, 30, 70, 20, 40, 60, 80, 35, 45
tree.insert(50)
tree.insert(30)
tree.insert(70)
tree.insert(20)
tree.insert(40)
tree.insert(60)
tree.insert(80)
tree.insert(35)
tree.insert(45)


# Check the root and its children.
print("Root:", tree.root.key)
print("Left child:", tree.root.left.key)
print("Right child:", tree.root.right.key)

print("Left child of 30:", tree.root.left.left.key)
print("Right child of 30:", tree.root.left.right.key)

print("Left child of 70:", tree.root.right.left.key)
print("Right child of 70:", tree.root.right.right.key)

print("Left child of 40:", tree.root.left.right.left.key)
print("Right child of 40:", tree.root.left.right.right.key)

# --------------------------------------------------
# Test inorder traversal

print("Inorder traversal:")
tree.inordertraversal()
print() #prints the numbers from list from lowest to greatest!

#----------------------------------------------
# Testing search comparisons
print("Search comparisons for 35:",
      tree.search_comparisons(35))

print("Search comparisons for 60:",
      tree.search_comparisons(60))

print("Search comparisons for 80:",
      tree.search_comparisons(80))

#Testing Height
#----------------------------------------------------------------------------------------
#Note tree's height is 3
print("Height of BST:", tree.height())

#Testing nodeDepth
#-----------------------------------------------------------------------------------------
print("Node depths:")
tree.nodedepths()

#Part 2
#----------------------------------------------------------------------------------------------
# Part 2: Performance Analysis
# ---------------------------------------------------------------------------------------------
def balanced_insertion_order(keys): # creates insertion for balanced BST
    if len(keys) == 0: # If there are no keys left to organize, it returns an empty list
        return []
# Note: this is the base case in recursion. It tells the function when to
# stop calling itself. Without this function it would keep trying to split empty lists forever.


    middle = len(keys) // 2                # Finds the middle key
    root = keys[middle]

# Recursively create left and right insertion orders and this is also called
# recursion and stops at the base case
    left_side = balanced_insertion_order(keys[:middle])
    right_side = balanced_insertion_order(keys[middle + 1:])

    return [root] + left_side + right_side   # Return the middle key first


#-------------------------------------------------------------------------------------
# Test balanced insertion order
test_keys = list(range(1, 8))

balanced_keys = balanced_insertion_order(test_keys)

print("Balanced insertion order:", balanced_keys)

#---------------------------------------------------------------------------------------
# Build BST by using insertion order

def build_bst(keys): #function name and keys are values given to the function
    tree = BST() # creates a new empty Binary Search Tree

    for key in keys: # for loop starts and goes through every key in the list, (one at a time).
        tree.insert(key) # inserts the current key into BST

    return tree
#---------------------------------------------------------------------------------------
# Test building balanced BST
balanced_tree = build_bst(balanced_keys)
print("Balanced BST height:", balanced_tree.height())

# --------------------------------------------------------------------------------
# Calculate average node depth
def average_node_depth(tree):  # Calculates the average depth of all nodes

    # Checks if the BST is empty
    if tree.root is None:
        return 0  # Returns 0 if there are no nodes

    # Initialize counters, typically start at 0
    total_depth = 0  # stores the sum of all node depths
    node_count = 0   # counts the number of nodes

    #Note: A stack is a data structure that stores items.
    # It follows the Last In, First Out (LIFO) principle

    # Start at the root (depth 0)
    stack = [(tree.root, 0)] # Note: # A stack stores each node and its depth

    # start while loop while stack is not empty
    while stack:


        node, depth = stack.pop() # Remove node and depth from the stack
        total_depth += depth #adds current node's depth to the total

        node_count += 1 # keeps track of the number of nodes visited
                        #increases count by 1
        if node.left is not None: # checks if left node exists
            stack.append((node.left, depth + 1)) # Adds the left child and its depth to the stack

        if node.right is not None: # checks if right node exists
            stack.append((node.right, depth + 1)) # Adds the right child and its depth to the stack

    return total_depth / node_count  # Calculates the average node depth

#Note: formula layout: average depth = total depth / number of nodes

# -----------------------------------------------------------------
# Test average node depth
print("Average node depth:", average_node_depth(balanced_tree))
# ----------------------------------------------------------------------
# Apply Ascending insertion order function
def ascending_insertion_order(N):
    return list(range(1, N + 1)) # creates keys from 1 to N in ascending order
#-----------------------------------------------------------------------
# Test the ascending insertion order function
ascending_keys = ascending_insertion_order(7) # generates 7 ascending value
print("Ascending insertion order:", ascending_keys)

# --------------------------------------------------
# Apply Random insertion order function

def random_insertion_order(N, seed):
    # Create keys from 1 to N times
    keys = list(range(1, N + 1)) # creates keys from 1 to N
    random.seed(seed)  # sets the random seed for reproducibility
    random.shuffle(keys)  # shuffle and randomized the keys
    return keys

#----------------------------------------------------------------------
# Test random insertion order

random_keys = random_insertion_order(7, 42)

print("Random insertion order:", random_keys)

# ----------------------------------------------------------------------------
# BSTs using different insertion orders

ascending_tree = build_bst(ascending_keys) # Build BST using ascending list of numbers

# Build a BST using random insertion order
random_tree = build_bst(random_keys) # Build BST using random list of numbers

# Note: Balanced BST was already created above:

# -------------------------------------------------------------------------------
# Compare BST heights

print("\nBST Height Comparison")

print("Ascending BST height:", ascending_tree.height())
print("Random BST height:", random_tree.height())
print("Balanced BST height:", balanced_tree.height())


# --------------------------------------------------
# Compare average node depths

print("\nAverage Node Depth Comparison")

print("Ascending BST average depth:",
      average_node_depth(ascending_tree))

print("Random BST average depth:",
      average_node_depth(random_tree))

print("Balanced BST average depth:",
      average_node_depth(balanced_tree))


# ----------------------------------------------------------------------------------------------
# Calculate average successful search comparisons

def average_search_comparisons(tree, N):
    total_comparisons = 0       # Stores the total number of comparisons
    for key in range(1, N + 1): # Searches for every key from 1 through N

        current = tree.root   # Start searching from the root
        comparisons = 0       # Counts comparisons for this search
        while current is not None:   # Continues searching until key/value is found

            comparisons += 1   # Each visited node counts as one key comparison

            # Stop when the key is found
            if key == current.key:
                break
            elif key < current.key:      # Search left if the key is smaller
                current = current.left
            else:                         #Else, search right
                current = current.right

        total_comparisons += comparisons    # Add this search's comparisons to the total
    return total_comparisons / N            # Calculates the average number of comparisons



#----------------------------------------------------------------------------------------------------------
# Test average successful search comparisons

print("Ascending average search comparisons:",
      average_search_comparisons(ascending_tree, 7))     #calls function to calculate the average
print("Random average search comparisons:",                 #ascending tree - which tree to examine
      average_search_comparisons(random_tree, 7))        #tells function that the tree contains 7 keys, 1 - 7
print("Balanced average search comparisons:",               # random-tree - examines the random BST
      average_search_comparisons(balanced_tree, 7))     # balanced_tree - examines the balanced BST


# --------------------------------------------------
# Run BST experiments for different tree sizes [100,500,1000,2000]

def run_experiments():
    sizes = [100, 500, 1000, 2000]  # tree sizes
    results = {}   #stores experiment results
    for N in sizes: # repeats experiment for each tree size
        print("\nRunning experiments for N =", N)
        keys = list(range(1, N + 1)) # creates the same keys from 1 through n

        # ----------------------------------------------------------------------------------------------
        # Ascending insertion order
        ascending_keys = ascending_insertion_order(N)   #Calls function to generate keys in ascending order (1, 2, 3, ..., n).
        ascending_tree = build_bst(ascending_keys) # Builds a BST by inserting the balanced keys in that order

        # -----------------------------------------------------------------------------------------------
        # Balanced insertion order

        balanced_keys = balanced_insertion_order(keys) #arranges the keys in an order that creates a balanced BST
        balanced_tree = build_bst(balanced_keys) # builds a balanced BST by inserting the keys in specific order

        # ------------------------------------------------------------------------------------------------
        # Random insertion order: 10 trials
# Store the height, average node depth, and average search comparisons for each random BST trial.
# Saves the results from all 10 trials for later comparison.
        random_heights = []
        random_depths = []
        random_comparisons = []
        random_trials = []

        for trial in range(10):   #  repeat the experiment 10 times

            seed = 42 + trial # use a different seed for each trial

            random_keys = random_insertion_order(N, seed)   # create keys in a random order
            random_tree = build_bst(random_keys)            # build a BST using the random keys

            random_heights.append(random_tree.height())  # stores the height of specific random BST
            # stores the average node depth of this random BST
            random_depths.append(
                average_node_depth(random_tree)
            )
            # stores the average search comparisons of this random BST
            random_comparisons.append(
                average_search_comparisons(random_tree, N)
            )
            random_trials.append({                                 #saves the results from random trial
                "seed": seed,                                      # Note: Saves the seed, height, average node depth,
                "height": random_tree.height(),                    # and average search comparisons for each random trial.
                "average_depth": average_node_depth(random_tree),
                "comparisons": average_search_comparisons(random_tree, N)
            })
        # ------------------------------------------
        # stores results, similar as random trial
        results[N] = {
            "ascending": {
                "height": ascending_tree.height(),
                "average_depth": average_node_depth(ascending_tree),
                "comparisons": average_search_comparisons(
                    ascending_tree, N
                )
            },
           #Stores the results for the balanced BST
            "balanced": {
                "height": balanced_tree.height(),
                "average_depth": average_node_depth(balanced_tree),
                "comparisons": average_search_comparisons(
                    balanced_tree, N
                )
            },
# Note: height, average_depth, and comparisons: Calculates the average results from the 10 random trials.
            "random": {
                "height": sum(random_heights) / 10,
                "average_depth": sum(random_depths) / 10,
                "comparisons": sum(random_comparisons) / 10,
                "trials": random_trials    # stores the individual results from all 10 random trials.
            }
        }

    return results

#--------------------------------------------------------------------------------------------------------------
# Runs BST experiments
experiment_results = run_experiments()

# Displays experiment results
for N, results in experiment_results.items():

    print("\nResults for N =", N)

    print("Ascending BST:")
    print("Height:", results["ascending"]["height"])
    print("Average depth:", results["ascending"]["average_depth"])
    print("Average search comparisons:", results["ascending"]["comparisons"])

    print("Balanced BST:")
    print("Height:", results["balanced"]["height"])
    print("Average depth:", results["balanced"]["average_depth"])
    print("Average search comparisons:", results["balanced"]["comparisons"])

    print("Random BST:")
    print("Average height:", results["random"]["height"])
    print("Average depth:", results["random"]["average_depth"])
    print("Average search comparisons:", results["random"]["comparisons"])

# Displays 10 random BST trials
for N, results in experiment_results.items():   # goes through the experiment results one tree size at a time.


    print("\nRandom trials for n =", N)    # N is the number of nodes in the BST.

    for trial in results["random"]["trials"]:    # for each individual random trial stored in the results,
        print(trial)                             # get that trial's information.


#---------------------------------------------------------------------------------------------------------
# In order to produce a graph, we need to install the matplotlib package.
import matplotlib.pyplot as plt

# Visualization Figure 1: BST Height vs. Number of Nodes

sizes = list(experiment_results.keys())  # Gets the N values from our experiment results.
                                         # N represents the number of nodes in each BST.

ascending_heights = [                               # collects the height of each ascending BST.
    experiment_results[N]["ascending"]["height"]    # gets the height for N = 100, 500, 1000, and 2000!
    for N in sizes
]

balanced_heights = [                                # Chunk collects the height of each balanced BST.
    experiment_results[N]["balanced"]["height"]     #gets the height for N = 100, 500, 1000, and 2000!
    for N in sizes
]

random_heights = [                                     #collects the average height of the random BSTs.
    experiment_results[N]["random"]["height"]          #Note: each value is the average from the 10 random trials.
    for N in sizes
]

plt.figure()    # creates a new graph

# draws lines representing the heights of the ascending, balanced, and random BST.
plt.plot(sizes, ascending_heights, marker="o", label="Ascending")
plt.plot(sizes, balanced_heights, marker="o", label="Balanced")
plt.plot(sizes, random_heights, marker="o", label="Random")

#graph labels
plt.xlabel("Number of Nodes (N)")           #x-axis
plt.ylabel("BST Height")                    #y-axis
plt.title("BST Height vs. Number of Nodes") #title of the graph

plt.legend()    #Note: displays the legend to identify each line (particular BST) on the graph.

plt.savefig("figure1_height.png")  # saves the graph as an image file named figure1_height.png
plt.show()                         # displays the graph on the screen

#--------------------------------------------------------------------------------------------------
# Figure 2: Average Successful Search Comparisons vs. Number of nodes

sizes = list(experiment_results.keys())  # gets the number of nodes used in the experiments

ascending_comparisons = [            #gets the average search comparisons for the ascending BST.
    experiment_results[N]["ascending"]["comparisons"]   #Note: ascending - selects the ascending BST results.
    for N in sizes                                      #comparisons gets the average successful search comparisons.

]

balanced_comparisons = [                 #gets the average search comparisons for the balanced BST for each N.
    experiment_results[N]["balanced"]["comparisons"]
    for N in sizes
]

random_comparisons = [                   # gets the average search comparisons for the random BST for each N.
    experiment_results[N]["random"]["comparisons"]
    for N in sizes
]

plt.figure()  # creates a new graph

# draws lines representing the heights of the ascending, balanced, and random BST.
plt.plot(sizes, ascending_comparisons, marker="o", label="Ascending")
plt.plot(sizes, balanced_comparisons, marker="o", label="Balanced")
plt.plot(sizes, random_comparisons, marker="o", label="Random")

# graph labels
plt.xlabel("Number of Nodes (N)")                    # x - axis
plt.ylabel("Average Successful Search Comparisons")  # y - axis

plt.title("Average Search Comparisons vs. Number of Nodes") # title of the graph

plt.legend()                                      #Note: displays the legend to identify each line (particular BST) on the graph.
plt.savefig("figure2_search_comparisons.png")     # saves the graph as an image file named figure2_search_comparisons.png
plt.show()                                        # displays the graph on the screen


#-----------------------------------------------------------------------------------------------------
# Create a function to collect the depth of every node in a BST
def collect_node_depths(tree):
    depths = []   #create an empty list to store node depths

    #check if the BST is empty
    if tree.root is None:
        return depths
    stack = [(tree.root, 0)]   # start at the root with a depth of 0

    while stack: # continue traverse nodes while the stack is not empty
        node, depth = stack.pop()  # gets the current node and its depth
        depths.append(depth)       # adds the current node's depth to the list

        # checks if the left node exists
        if node.left is not None:
            stack.append((node.left, depth + 1))

        # checks if the right node exists
        if node.right is not None:
            stack.append((node.right, depth + 1))
    return depths   # returns the list of node depths

#-------------------------------------------------------------------------------------------------------------
# Build the three BSTs with 1,000 nodes

N = 1000   # sets the number of nodes to 1000
keys = list(range(1, N + 1)) # creates keys from 1 to 1000

# builds the ascending bst
ascending_keys = ascending_insertion_order(N)
ascending_tree = build_bst(ascending_keys)

# builds the balanced bst
balanced_keys = balanced_insertion_order(keys)
balanced_tree = build_bst(balanced_keys)

# builds the random bst using seed 42
random_keys = random_insertion_order(N, 42) # Note: 42 helps reproduce the same random insertion order
random_tree = build_bst(random_keys)


# collects the individual node depths for each BST
ascending_depths = collect_node_depths(ascending_tree)
balanced_depths = collect_node_depths(balanced_tree)
random_depths = collect_node_depths(random_tree)


# creates figure 3 with three histograms
plt.figure(figsize=(15, 5))

# histogram for the ascending BST and labels

plt.subplot(1, 3, 1)
plt.hist(ascending_depths, bins=[i - 0.5 for i in range(max(ascending_depths) + 2)])
plt.title("Ascending BST")
plt.xlabel("Node Depth")
plt.ylabel("Number of Nodes")

# histogram for the balanced BST and labels
plt.subplot(1, 3, 2)
plt.hist(balanced_depths, bins=[i - 0.5 for i in range(max(balanced_depths) + 2)])
plt.title("Balanced BST")
plt.xlabel("Node Depth")
plt.ylabel("Number of Nodes")

# histogram for the random BST and labels
plt.subplot(1, 3, 3)
plt.hist(random_depths, bins=[i - 0.5 for i in range(max(random_depths) + 2)])
plt.title("Random BST")
plt.xlabel("Node Depth")
plt.ylabel("Number of Nodes")

plt.tight_layout()    #adjusts the spacing of the graphs.
plt.savefig("figure3_depth_histograms.png") #saves figure 3 as an figure3_depth_histograms.png
plt.show()     #displays the graph on your screen.