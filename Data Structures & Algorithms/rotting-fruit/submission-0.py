class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        timer = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        queue = deque()

        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 1:
                    fresh += 1
                if grid[x][y] == 2:
                    queue.append([x,y])

        queue_size = len(queue)

        while fresh > 0 and len(queue) > 0:
            queue_size = len(queue)
            for num in range(queue_size):
                coords = queue.popleft()

                for num in directions:
                    newRow = coords[0] + num[0]
                    newCol = coords[1] + num[1]

                    if newCol < len(grid[0]) and newCol > -1 and newRow > -1 and newRow < len(grid):
                        if grid[newRow][newCol] == 1:
                            grid[newRow][newCol] = 2
                            fresh -= 1
                            queue.append([newRow, newCol])
            timer += 1

        if fresh == 0:
            return timer
        return -1

