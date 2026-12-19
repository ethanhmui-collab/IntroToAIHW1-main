"""
Ethan Mui
2063559
CSC 380 - 910
HW #1
No collaborators or GenAI

node.py (2025 Spring)
=====================
This file contains definitions of critical container data structures used in  
the algorithms -- Stack, Queue, PriorityQueue and PriorityQueueWithFunction.

"""
import copy
import utils

class State:
    """ 
    A class that represents a board for the 8 Puzzle problem.
    A 3x3 board of tiles is represented by a 1x9 flat list of nine numbers, 
    0-9 (both inclusive), where 0 represents the empty cell.  For example,
    
      1 3 4  
      8 6 2  is represented by [1,3,4,8,6,2,7,0,5]
      7 0 5
    """
    # class/static variables
    num_rows, num_cols = 3, 3  # 3x3 grid
    directions = ['up', 'down', 'left', 'right']  # possible directions in a grid from any tile
    direction_offsets = {'up': -3, 'down': 3, 'left': -1, 'right': 1} # offsets in 1D list for each dir
    empty_val = 0  # value that indicates empty cell
    
    # instance methods
    def __init__(self, st = [0,0,0,0,0,0,0,0,0]):
        """ initializes the 1D list representing a 2D (num_rows x num_cols) grid """
        self.st_list = st  # 'st' is a flat/1D list

    def empty_index(self):
        """ returns the 0-based index for the empty cell """
        ##
        ## Write your code
        ##
        return self.st_list.index(self.empty_val)
        pass # remove this line after you write your code

    def find_next_states(self):
        """
        Returns a list of legal states from the current state, considering all directions.
        A legal state should be in the form (direction, next_state), for example ('down', next State object), 
        where 'down' is the direction (to which the empty tile was moved) and 'next State object'  
        is a _NEW_ State object which represenets the empty tile is moved to the direction.
        The function checks all directions and return ONLY the legal new states.
        """
        ##
        ## Write your code
        ##
        next = list()
        empty=self.empty_index()
        if empty+self.direction_offsets["up"]>=0:
            state = self.st_list.copy()
            state[empty]=state[empty+self.direction_offsets["up"]]
            state[empty+self.direction_offsets["up"]]=self.empty_val
            next.append((self.directions[0],State(state)))
            
        if empty+self.direction_offsets["down"]<self.num_rows*self.num_cols:
            state = self.st_list.copy()
            state[empty]=state[empty+self.direction_offsets["down"]]
            state[empty+self.direction_offsets["down"]]=self.empty_val
            next.append((self.directions[1],State(state)))
        
        if (empty+self.direction_offsets["left"])%self.num_cols<self.num_cols-1:
            state = self.st_list.copy()
            state[empty]=state[empty+self.direction_offsets["left"]]
            state[empty+self.direction_offsets["left"]]=self.empty_val
            next.append((self.directions[2],State(state)))
            
        if (empty+self.direction_offsets["right"])%self.num_cols>0:
            state = self.st_list.copy()
            state[empty]=state[empty+self.direction_offsets["right"]]
            state[empty+self.direction_offsets["right"]]=self.empty_val
            next.append((self.directions[3],State(state)))
        return next
        pass  # remove this line after you write your code
    
    def __eq__(self, other):
        """ return True if two State's are equal -->
            self.st_list and other are the same list """
        ##
        ## Write your code
        ##
        if other.__class__==self.__class__:
            for i in range(0,len(self.st_list)):
                if self.st_list[i]!=other.st_list[i]:
                    return False
            return True
        return False
        pass  # remove this line after you write your code
        
    def __repr__(self):
        """ 
        Returns a string where the 1D list is formatted as a 2D grid, e.g.
          1 3 4  
          8 6 2
          7 0 5
        """
        ##
        ## Write your code
        ##
        s=""
        
        for i in range(0,self.num_rows):
            j = i*self.num_cols
            s = s + repr(self.st_list[j:j+self.num_cols])[1:-1].replace(", "," ")+"\n"

        return s
        pass  # remove this line after you write your code
        

class Node:
    """ 
    A class that represents a node in a search tree.  Instance members are straight-forward.
    The self.status is a dictionary containing the values for 'action' (consistent with
    directions in State, 'up', 'down', 'left' or 'right'), 'depth' (counted from 0 at the root),
    'p_cost' (length or cost for the path for this node from the root), and 'ex' (whether
    or not this node has been expanded).
    """
    def __init__(self, state, parent = None, act = None, dep = -1, p_cost = -1, ex = False):
        """ initializes the instance variables """
        self.state = state         # a 'State' object
        self.parent_node = parent  # a parent 'Node'
        self.children = []         # list of child/successor 'Nodes'
        self.status = {'action': act, 'depth': dep, 'path_cost': p_cost, 'expanded': ex}
        
    def print_state(self): 
        """ prints just the state, directly to the terminal """
        print (self.state)

    def find_successors(self):
        """
        Returns the successor nodes in a list.
        """
        ##
        ## Write your code
        ##
        nextNodes = list()
        nextStates = self.state.find_next_states()
        for (i,j) in nextStates:
            nextNodes.append(Node(state=j,parent=self,act=i,dep=self.status.get("depth")+1,p_cost=self.status.get("path_cost")))
        self.status["expanded"]=True
        self.children = nextNodes
        return nextNodes
        pass  # remove this line after you write your code       
        
    def in_frontier(self,frontier):
        for i in frontier.heap:
            if i[2].state == self.state:
                return i
        return -1
    
##====================================================
## Additional code, just in case you want to use them.
## It is not required; only for your reference/convenience.
##====================================================
class Problem:
    """ 
    A class that defines various parameters and functions for 8-Puzzle Problem.
    It defines (and creates) the start and goal states (given a 1D list).
    It also defines the cost function -- a cost of each _STEP_ (e.g. always 1 
    or the value of the tile moved).
    """
    def __init__(self, start = None, goal = None, cost_fn = None):
        self.initial = State(start)  # a State object
        self.goal = State(goal)      # ditto
        self.cost_fn = cost_fn
        
    def is_goal(self, other_state):
        return self.goal == other_state
    
    def solve(self,steps=20,filename="output.txt"):
        space = 0
        file = open(filename,"w")
        frontier = utils.PriorityQueue()
        exploredSet = utils.Stack()
        current = Node(self.initial,dep=0,p_cost=0)
        frontier.push(item=current,priority=0)
        i = 0
        while (i<steps+1):
            if frontier.isEmpty():
                break
            current = frontier.pop()[2]
            file.write("count={0}, depth={1}, cost={2}\n".format(i,current.status["depth"],current.status["path_cost"]))
            file.write(repr(current.state))
            if(current==self.goal):
                break
            exploredSet.push(current.state)
            for j in current.find_successors():
                duplicate = j.in_frontier(frontier)
                j_cost=self.cost_fn(j)
                duplicate_cost = None
                if(duplicate!=-1):
                    duplicate_cost=self.cost_fn(duplicate[2])
                if duplicate==-1 and not j.state in exploredSet.stack:
                    frontier.push(j,j_cost)
                if duplicate!=-1 and not duplicate_cost > j_cost:
                    frontier.update(duplicate[2],j_cost)
                    duplicate[2].parent_node=current
                    duplicate[2].status["path_cost"]=j.status["path_cost"]
                    duplicate[2].status["depth"]=j.status["depth"]
                    duplicate[2].status["action"]=j.status["action"]
            space=max(space,len(frontier.heap))
            i+=1
        print("{0}'s space:{1}".format(filename,space))
        file.close()
        return current
