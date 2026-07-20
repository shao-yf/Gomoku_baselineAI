import time
from board import Board
from rules import Rules
from ai import AIPlayer, BaselineAI

class Game:
    """五子棋游戏主类"""
    
    def __init__(self, board_size: int = 15, ai_depth: int = 4, use_optimization: bool = True):
        self.board = Board(board_size)
        self.black_player = AIPlayer("black", search_depth=ai_depth, use_optimization=use_optimization)
        self.white_player = AIPlayer("white", search_depth=ai_depth, use_optimization=use_optimization)
        self.current_player = "black"
        self.move_count = 0
        self.game_stats = []
    
    def play_ai_vs_ai(self):
        """AI vs AI 对局"""
        print(f"=== 五子棋对局开始 ===")
        print(f"优化策略启用: {self.black_player.use_optimization}\n")
        
        while True:
            self.board.display()
            print(f"轮次: {self.move_count + 1}, 当前玩家: {self.current_player}")
            
            if self.current_player == "black":
                row, col, score = self.black_player.get_best_move(self.board)
            else:
                row, col, score = self.white_player.get_best_move(self.board)
            
            stats = {
                "move_num": self.move_count + 1,
                "player": self.current_player,
                "position": (row, col),
                "score": score,
                "nodes_explored": (self.black_player.nodes_explored if self.current_player == "black" 
                                  else self.white_player.nodes_explored),
                "max_depth": (self.black_player.max_depth_reached if self.current_player == "black"
                             else self.white_player.max_depth_reached)
            }
            self.game_stats.append(stats)
            
            self.board.place_stone(row, col, self.current_player)
            self.move_count += 1
            
            if Rules.check_win(self.board, self.current_player, row, col):
                self.board.display()
                print(f"\n{'黑方' if self.current_player == 'black' else '白方'}胜利！")
                print(f"总轮次: {self.move_count}")
                return self.current_player
            
            if self.move_count >= self.board.size * self.board.size:
                print("\n平局！")
                return None
            
            self.current_player = "white" if self.current_player == "black" else "black"
    
    def print_stats(self):
        """打印对局统计信息"""
        print("\n=== 对局统计 ===")
        print(f"{'轮次':<6} {'玩家':<8} {'着点':<10} {'评分':<10} {'节点数':<10} {'深度':<6}")
        print("-" * 60)
        for stat in self.game_stats:
            print(f"{stat['move_num']:<6} {stat['player']:<8} {str(stat['position']):<10} "
                  f"{stat['score']:<10.1f} {stat['nodes_explored']:<10} {stat['max_depth']:<6}")
        
        total_nodes = sum(s['nodes_explored'] for s in self.game_stats)
        print(f"\n总遍历节点数: {total_nodes}")
