class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        order =[]
        g = defaultdict(list)

        for a,b in prerequisites:
            g[a].append(b)

        UNVISITED, VISTING, VISITED = 0, 1, 2
        state = [UNVISITED] * numCourses

        def dfs(i):
            if state[i] == VISTING:
                return False
            elif state[i] == VISITED:
                return True
            state[i] = VISTING

            for child in g[i]:
                if not dfs(child):
                    return False

            state[i] = VISITED
            order.append(i)
            return True
            
        for i in range(numCourses):
            if not dfs(i):
                return []

        return order