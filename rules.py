class Rules:
    """规则引擎 - 用类方法统一接口"""
    
    @staticmethod
    def check_win(board, color, last_row=None, last_col=None):
        """胜负判定（检测该颜色是否形成五子连珠）"""
        if last_row is None or last_col is None:
            # 检查整个棋盘
            for row in range(board.size):
                for col in range(board.size):
                    if board.get(row, col) == ('●' if color == 'black' else '○' if color == 'white' else color):
                        if Rules._check_win_from(board, color, row, col):
                            return True
            return False
        else:
            # 只检查该位置周围
            return Rules._check_win_from(board, color, last_row, last_col)
    
    @staticmethod
    def _check_win_from(board, color, last_row, last_col):
        """从指定位置检查是否胜利"""
        color_symbol = '●' if color == 'black' else '○' if color == 'white' else color
        if board.get(last_row, last_col) != color_symbol:
            return False
        
        for dr, dc in [(0, 1), (1, 0), (1, 1), (1, -1)]:
            count = 1
            r, c = last_row + dr, last_col + dc
            while board.in_bounds(r, c) and board.get(r, c) == color_symbol:
                count += 1
                r += dr
                c += dc
            
            r, c = last_row - dr, last_col - dc
            while board.in_bounds(r, c) and board.get(r, c) == color_symbol:
                count += 1
                r -= dr
                c -= dc
            
            if count >= 5:
                return True
        
        return False
    
    @staticmethod
    def check_draw(board):
        """平局判定（棋盘是否满）"""
        for r in range(board.size):
            for c in range(board.size):
                if board.is_empty(r, c):
                    return False
        return True
