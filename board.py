class Board:
    EMPTY = '.'
 
    def __init__(self, size=15):
        self.size = size
        self.grid = [[self.EMPTY] * size for _ in range(size)]
 
    def place_stone(self, row, col, color):
        """放置棋子（支持 'black'/'white' 颜色）"""
        if color == 'black':
            self.grid[row][col] = '●'
        elif color == 'white':
            self.grid[row][col] = '○'
        else:
            self.grid[row][col] = color

    def remove_stone(self, row, col):
        """移除棋子"""
        self.grid[row][col] = self.EMPTY
 
    def get(self, row, col):
        """获取某个位置的值"""
        return self.grid[row][col]
    
    def is_empty(self, row, col):
        """判断某位置是否空"""
        return self.grid[row][col] == self.EMPTY

    def in_bounds(self, row, col):
        """判断是否越界"""
        return 0 <= row < self.size and 0 <= col < self.size
 
    def display(self):
        """打印棋盘"""
        size = self.size
 
        for r in range(size):
            row_num = size - r
            row_str = f"{row_num:<2}"
            for c in range(size):
                cell = self.grid[r][c]
                if cell == self.EMPTY:
                    if r == 0 and c == 0:
                        ch = '┌'
                    elif r == 0 and c == size - 1:
                        ch = '┐'
                    elif r == size - 1 and c == 0:
                        ch = '└'
                    elif r == size - 1 and c == size - 1:
                        ch = '┘'
                    elif r == 0:
                        ch = '┬'
                    elif r == size - 1:
                        ch = '┴'
                    elif c == 0:
                        ch = '├'
                    elif c == size - 1:
                        ch = '┤'
                    else:
                        ch = '┼'
                else:
                    ch = cell
                row_str += ch + ' '
            print(row_str)
 
        col_labels = '  ' + ' '.join(chr(65 + i) for i in range(size))
        print(col_labels)
