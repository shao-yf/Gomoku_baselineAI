import argparse
import time
from game import Game

def show_menu():
    print("\n" + "=" * 35)
    print("        Gomoku 五子棋")
    print("=" * 35)
    print("1. 双人对战")
    print("2. 人机对战")
    print("3. 退出游戏")
    print("=" * 35)

def main():
    parser = argparse.ArgumentParser(description='五子棋AI对局系统')
    parser.add_argument('--mode', choices=['ai_optimized', 'ai_unoptimized', 'baseline', 'benchmark'],
                       default='ai_optimized', help='运行模式')
    parser.add_argument('--depth', type=int, default=4, help='搜索深度')
    parser.add_argument('--board-size', type=int, default=15, help='棋盘大小')
    
    args = parser.parse_args()
    
    if args.mode == 'benchmark':
        print("=" * 70)
        print("性能对比测试")
        print("=" * 70)
        
        print("\n【未优化版本】")
        start_time = time.time()
        game1 = Game(board_size=args.board_size, ai_depth=args.depth, use_optimization=False)
        winner1 = game1.play_ai_vs_ai()
        time1 = time.time() - start_time
        game1.print_stats()
        
        print(f"\n总耗时: {time1:.2f}s")
        total_nodes_1 = sum(s['nodes_explored'] for s in game1.game_stats)
        
        print("\n" + "=" * 70)
        print("【优化版本】")
        start_time = time.time()
        game2 = Game(board_size=args.board_size, ai_depth=args.depth, use_optimization=True)
        winner2 = game2.play_ai_vs_ai()
        time2 = time.time() - start_time
        game2.print_stats()
        
        print(f"\n总耗时: {time2:.2f}s")
        total_nodes_2 = sum(s['nodes_explored'] for s in game2.game_stats)
        
        print("\n" + "=" * 70)
        print("【性能对比】")
        if total_nodes_1 > 0:
            print(f"节点遍历减少: {(1 - total_nodes_2/total_nodes_1)*100:.1f}%")
        if time1 > 0:
            print(f"耗时减少: {(1 - time2/time1)*100:.1f}%")
        print(f"对局轮数: {game1.move_count} vs {game2.move_count}")
        print("=" * 70)
    
    elif args.mode == 'baseline':
        print("基线AI对局")
        game = Game(board_size=args.board_size)
        game.play_ai_vs_ai()
        game.print_stats()
    
    elif args.mode == 'ai_unoptimized':
        print("AI对局 (未优化)")
        game = Game(board_size=args.board_size, ai_depth=args.depth, use_optimization=False)
        game.play_ai_vs_ai()
        game.print_stats()
    
    else:
        print("AI对局 (优化版本)")
        game = Game(board_size=args.board_size, ai_depth=args.depth, use_optimization=True)
        game.play_ai_vs_ai()
        game.print_stats()

if __name__ == '__main__':
    main()
