import time
from typing import Tuple, List, Dict
from board import Board
from rules import Rules

class AIPlayer:
    """五子棋AI玩家 - 支持Minimax + Alpha-Beta剪枝"""
    
    def __init__(self, color: str, search_depth: int = 4, use_optimization: bool = True):
        self.color = color
        self.opponent_color = "white" if color == "black" else "black"
        self.search_depth = search_depth
        self.use_optimization = use_optimization
        self.nodes_explored = 0
        self.max_depth_reached = 0
        self.eval_cache = {}
        
        # 棋形权重配置
        self.pattern_weights = {
            "five": 10000,
            "live_four": 5000,
            "four": 4000,
            "live_three": 1000,
            "three": 500,
            "two": 100,
            "one": 10,
        }
    
    def get_best_move(self, board: Board) -> Tuple[int, int, float]:
        """获取最优着法"""
        self.nodes_explored = 0
        self.max_depth_reached = 0
        self.eval_cache.clear()
        
        start_time = time.time()
        
        candidates = self._get_candidate_moves(board)
        if not candidates:
            size = board.size
            return (size // 2, size // 2, 0.0)
        
        best_move = None
        best_score = float('-inf')
        
        for move in candidates:
            board.place_stone(move[0], move[1], self.color)
            score = self._alpha_beta(board, self.search_depth - 1, 
                                    float('-inf'), float('inf'), False)
            board.remove_stone(move[0], move[1])
            
            if score > best_score:
                best_score = score
                best_move = move
        
        elapsed_time = time.time() - start_time
        
        print(f"\n=== AI决策信息 ===")
        print(f"搜索深度: {self.search_depth}")
        print(f"遍历节点数: {self.nodes_explored}")
        print(f"最大到达深度: {self.max_depth_reached}")
        print(f"决策耗时: {elapsed_time:.3f}s")
        print(f"最优着法: {best_move}, 评分: {best_score:.1f}")
        print(f"优化启用: {'是' if self.use_optimization else '否'}")
        print(f"=================\n")
        
        return (best_move[0], best_move[1], best_score)
    
    def _alpha_beta(self, board: Board, depth: int, alpha: float, 
                   beta: float, is_max: bool) -> float:
        """Alpha-Beta剪枝搜索"""
        self.nodes_explored += 1
        self.max_depth_reached = max(self.max_depth_reached, 
                                     self.search_depth - depth)
        
        if depth == 0:
            return self._evaluate_board(board)
        
        if Rules.check_win(board, self.color):
            return 10000 + depth
        if Rules.check_win(board, self.opponent_color):
            return -10000 - depth
        
        candidates = self._get_candidate_moves(board)
        if not candidates:
            return self._evaluate_board(board)
        
        if self.use_optimization:
            candidates = self._order_moves(board, candidates)
        
        if is_max:
            max_eval = float('-inf')
            for move in candidates:
                board.place_stone(move[0], move[1], self.color)
                eval_score = self._alpha_beta(board, depth - 1, alpha, beta, False)
                board.remove_stone(move[0], move[1])
                
                max_eval = max(max_eval, eval_score)
                alpha = max(alpha, eval_score)
                
                if beta <= alpha:
                    break
            return max_eval
        else:
            min_eval = float('inf')
            for move in candidates:
                board.place_stone(move[0], move[1], self.opponent_color)
                eval_score = self._alpha_beta(board, depth - 1, alpha, beta, True)
                board.remove_stone(move[0], move[1])
                
                min_eval = min(min_eval, eval_score)
                beta = min(beta, eval_score)
                
                if beta <= alpha:
                    break
            return min_eval
    
    def _evaluate_board(self, board: Board) -> float:
        """局面评估函数 - 综合评估棋形"""
        score = 0.0
        
        ai_patterns = self._analyze_patterns(board, self.color)
        for pattern, count in ai_patterns.items():
            score += self.pattern_weights.get(pattern, 0) * count
        
        opponent_patterns = self._analyze_patterns(board, self.opponent_color)
        for pattern, count in opponent_patterns.items():
            score -= self.pattern_weights.get(pattern, 0) * count * 0.9
        
        return score
    
    def _analyze_patterns(self, board: Board, color: str) -> Dict[str, int]:
        """分析棋盘中的棋形"""
        patterns = {
            "five": 0, "live_four": 0, "four": 0,
            "live_three": 0, "three": 0, "two": 0, "one": 0
        }
        
        color_symbol = '●' if color == 'black' else '○' if color == 'white' else color
        directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
        
        for row in range(board.size):
            for col in range(board.size):
                if board.grid[row][col] != color_symbol:
                    continue
                
                for dr, dc in directions:
                    count = 1
                    
                    r, c = row + dr, col + dc
                    while 0 <= r < board.size and 0 <= c < board.size:
                        if board.grid[r][c] == color_symbol:
                            count += 1
                            r += dr
                            c += dc
                        else:
                            break
                    
                    r, c = row - dr, col - dc
                    empty_reverse = False
                    while 0 <= r < board.size and 0 <= c < board.size:
                        if board.grid[r][c] == color_symbol:
                            count += 1
                            r -= dr
                            c -= dc
                        elif board.grid[r][c] == ".":
                            empty_reverse = True
                            break
                        else:
                            break
                    
                    r, c = row + dr * count, col + dc * count
                    empty_forward = (0 <= r < board.size and 0 <= c < board.size 
                                   and board.grid[r][c] == ".")
                    
                    if count >= 5:
                        patterns["five"] += 1
                    elif count == 4:
                        if empty_reverse and empty_forward:
                            patterns["live_four"] += 1
                        else:
                            patterns["four"] += 1
                    elif count == 3:
                        if empty_reverse and empty_forward:
                            patterns["live_three"] += 1
                        else:
                            patterns["three"] += 1
                    elif count == 2:
                        patterns["two"] += 1
                    elif count == 1:
                        patterns["one"] += 1
        
        return patterns
    
    def _get_candidate_moves(self, board: Board) -> List[Tuple[int, int]]:
        """获取候选着法"""
        candidates = set()
        
        if self.use_optimization:
            # 邻域搜索策略
            for row in range(board.size):
                for col in range(board.size):
                    if board.grid[row][col] != ".":
                        for dr in range(-2, 3):
                            for dc in range(-2, 3):
                                r, c = row + dr, col + dc
                                if (0 <= r < board.size and 
                                    0 <= c < board.size and 
                                    board.grid[r][c] == "."):
                                    candidates.add((r, c))
        else:
            # 暴力搜索：所有空位
            for row in range(board.size):
                for col in range(board.size):
                    if board.grid[row][col] == ".":
                        candidates.add((row, col))
        
        return list(candidates)
    
    def _order_moves(self, board: Board, moves: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        """启发式节点排序"""
        move_scores = []
        
        for move in moves:
            score = 0
            row, col = move
            
            board.place_stone(row, col, self.color)
            ai_patterns = self._analyze_patterns(board, self.color)
            for pattern, count in ai_patterns.items():
                score += self.pattern_weights.get(pattern, 0) * count
            board.remove_stone(row, col)
            
            board.place_stone(row, col, self.opponent_color)
            opponent_patterns = self._analyze_patterns(board, self.opponent_color)
            for pattern, count in opponent_patterns.items():
                score += self.pattern_weights.get(pattern, 0) * count * 0.8
            board.remove_stone(row, col)
            
            move_scores.append((move, score))
        
        move_scores.sort(key=lambda x: x[1], reverse=True)
        return [move for move, _ in move_scores]


class BaselineAI(AIPlayer):
    """基线AI - 阶段一中的简单贪心策略"""
    
    def __init__(self, color: str):
        super().__init__(color, search_depth=1, use_optimization=False)
    
    def get_best_move(self, board: Board) -> Tuple[int, int, float]:
        """贪心策略：选择能形成最多连子的位置"""
        self.nodes_explored = 0
        
        best_move = None
        best_score = -1
        
        for row in range(board.size):
            for col in range(board.size):
                if board.grid[row][col] == ".":
                    board.place_stone(row, col, self.color)
                    score = self._evaluate_board(board)
                    board.remove_stone(row, col)
                    self.nodes_explored += 1
                    
                    if score > best_score:
                        best_score = score
                        best_move = (row, col)
        
        if best_move is None:
            size = board.size
            best_move = (size // 2, size // 2)
        
        print(f"\n=== 基线AI决策信息 ===")
        print(f"遍历节点数: {self.nodes_explored}")
        print(f"最优着法: {best_move}, 评分: {best_score:.1f}")
        print(f"====================\n")
        
        return (best_move[0], best_move[1], best_score)
