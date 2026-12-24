# You are given a 2D grid initialized with three possible values:
# -1 - A wall or an obstacle.
# 0 - A gate.
# INF - Infinity, representing an empty room.

# You need to fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, the distance should remain as INF.

# Example:
# Input: 
# ```
# [[0,-1,INF,INF],
#  [INF,INF,INF,-1],
#  [INF,-1,INF,-1]]
# ```
# Output:
# ```
# [[0,-1,1,2],
#  [1,2,3,-1],
#  [2,-1,4,-1]]

class Solution:
    def mapAndGate(self, rooms: list[list[int]]) -> None:
        ROWS, COLS = len(rooms), len(rooms[0])
        visit = set()
        q = deque()

        def addRoom(r,c):
            if (r < 0 or r == ROWS or c < 0 or c == COLS or
                (r,c) in visit or rooms[r][c] == -1):
                return
        visit.add((r,c))
        q.append([r,c])

        for r in range(ROWS):
            for c in range(COLS):
                if rooms[r][c] == 0:
                    q.append([r,c])
                    visit.add((r,c))
        dist = 0
        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                rooms[r][c] = dist
                addRoom(r+1,c)
                addRoom(r-1,c)
                addRoom(r,c+1)
                addRoom(r,c-1)
            dist += 1