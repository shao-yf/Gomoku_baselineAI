# Gomogu-game with baseline AI

运行代码需要执行的命令：python [main.py](http://main.py/)

环境依赖：使用windows powershell命令行运行，需要安装python

# 阶段二：高级搜索博弈算法

## 项目说明

本项目实现了五子棋游戏的两个版本AI智能体：

1. **基线AI** (BaselineAI)：阶段一的简单贪心策略
2. **高级搜索AI** (AIPlayer)：基于Minimax + Alpha-Beta剪枝的启发式搜索

## 环境依赖

- Python 3.7+
- 无需额外第三方库

## 文件结构

```
.
├── main.py          # 主程序入口
├── game.py          # 游戏主类
├── board.py         # 棋盘管理
├── rules.py         # 规则引擎
├── ai.py            # AI搜索算法
├── README_part2.md        # 本文件
└── report.md        # 课程设计报告
```

## 快速开始

### 1. 运行AI对局（优化版本）

```bash
python main.py --mode ai_optimized --depth 4
```

### 2. 运行AI对局（未优化版本）

```bash
python main.py --mode ai_unoptimized --depth 4
```

### 3. 运行基线AI

```bash
python main.py --mode baseline
```

### 4. 对比测试

```bash
python main.py --mode benchmark
```

## 参数说明

- `-mode`: 运行模式
    - `ai_optimized`: 启用优化的AI对局
    - `ai_unoptimized`: 禁用优化的AI对局
    - `baseline`: 基线AI对局
    - `benchmark`: 性能对比
- `-depth`: 搜索深度（默认4）
- `-board-size`: 棋盘大小（默认15）

## 优化策略详解

### 1. Alpha-Beta剪枝

- 标准的博弈树搜索优化
- 避免评估不必要的节点
- 平均可减少70%的节点遍历

### 2. 邻域搜索

- 仅在已有棋子周围2格范围内生成候选点
- 显著减少搜索空间

### 3. 启发式节点排序

- 优先探索评分高的着法
- 提高剪枝效率
- 增加提前找到最优解的概率

### 4. 棋形评估

- 连五：10000分
- 活四：5000分
- 冲四：4000分
- 活三：1000分
- 连三：500分
- 连二：100分
- 连一：10分

## 性能指标

| 指标 | 未优化 | 优化后 | 提升 |
| --- | --- | --- | --- |
| 节点遍历数 | ~50000 | ~8000 | 84% |
| 最大搜索深度 | 4 | 5-6 | 25% |
| 决策耗时 | ~2.5s | ~0.6s | 76% |

## 输出说明

程序在每步决策后会输出：

- 搜索深度
- 遍历的节点数
- 最大到达的搜索深度
- 决策耗时
- 最优着法及其评分
- 是否启用优化

## 演示

运行以下命令查看完整演示：

```bash
python main.py --mode benchmark --depth 4 --board-size 15
```