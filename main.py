# main.py
import yaml
import time
import random # 引入随机模块
from tools.basic_tools import available_tools # 导入我们的工具箱

class SimulationEnvironment:
    def __init__(self, config_path):
        print(f"1. AI'健身房'已开张，正在加载场景配置文件: {config_path}")
        self.scene = self._load_scene(config_path)
        self.cash = self.scene.get('initial_cash', 0)
        self.economic_cycle = self.scene.get('economic_cycle', '未知')
        self.total_steps = self.scene.get('total_steps', 10)
        self.current_step = 0
        self.tools = available_tools
        print(f"场景加载成功: {self.scene.get('scene_name')}, 初始现金: {self.cash}, 经济周期: {self.economic_cycle}")
        print(f"工具加载成功: {list(self.tools.keys())}")

    def _update_environment(self):
        # 这里可以增加一个简单的逻辑
        print(f"环境：当前经济周期为 '{self.economic_cycle}'。")


    def _load_scene(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)



    def run(self):
        print("\n2. 模拟开始！")
        while self.current_step < self.scene['total_steps']:
            self.current_step += 1
            print(f"\n--- 第 {self.current_step} 天 ---")

            # 1. 模拟环境自身的演化（长期运行逻辑）
            self._update_environment()
            
            # 2. 等待并处理智能体的行动
            self._get_and_process_agent_action()

            # 3. 结算并评分
            self._calculate_score()

            time.sleep(1)

        print("\n--- 模拟结束 ---")
        print(f"最终得分 (现金值): {self.cash}")

    def _update_environment(self):
        # 核心升级：让经济周期可以随机变化
        if random.random() < 0.3: # 有30%的概率发生变化
            old_cycle = self.economic_cycle
            self.economic_cycle = random.choice(["繁荣", "平稳", "衰退"])
            print(f"环境：注意！经济周期从 '{old_cycle}' 变为 '{self.economic_cycle}'。")
        else:
            print(f"环境：当前经济周期为 '{self.economic_cycle}'，保持稳定。")


    def _calculate_score(self):
        print(f"结算：当前现金值为 {self.cash}")

    def _get_and_process_agent_action(self):
        # 核心升级：方法名改变，并且现在会处理工具返回的结果
        action = input("智能体，请输入你的行动 (可选工具: '查询余额', '现金流预测', '工作赚钱', 或 '跳过'): ")
        
        if action in self.tools:
            tool_to_call = self.tools[action]
            
            # 动态地根据工具需要传递参数
            params = {
                'current_cash': self.cash,
                'economic_cycle': self.economic_cycle,
            }
            cash_change, message = tool_to_call(**params)
            
            # 核心升级：根据工具返回的结果，更新世界状态
            self.cash += cash_change
            
            print(f"工具返回结果: {message}")
        else:
            print(f"智能体执行了非工具行动: {action}")

    def _calculate_score(self):
        print(f"结算：今天结束，当前现金值为 {self.cash}")


if __name__ == "__main__":
    env = SimulationEnvironment(config_path='configs/scene_config.yaml')
    env.run()
