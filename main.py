#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Terminal-Chan - 你的终端小伙伴
一个可爱的ASCII终端宠物
"""

import random
import time
from datetime import datetime
from colorama import init, Fore, Style

# 初始化colorama
init(autoreset=True)

class TerminalChan:
    def __init__(self):
        self.name = "Terminal-Chan"
        self.mood = "happy"
        self.moods = {
            "happy": "开心",
            "shy": "害羞",
            "sleepy": "困倦",
            "surprised": "惊讶",
            "angry": "生气"
        }
        
    def get_ascii_face(self):
        """获取当前表情的ASCII艺术"""
        faces = {
            "happy": [
                f"{Fore.YELLOW}   ∧＿∧   ",
                f"{Fore.YELLOW}  ( ･ω･)  ",
                f"{Fore.YELLOW}  ｜⊃／  ",
                f"{Fore.YELLOW}  ／  ＼  "
            ],
            "shy": [
                f"{Fore.MAGENTA}   ∧＿∧   ",
                f"{Fore.MAGENTA}  (///ω///)  ",
                f"{Fore.MAGENTA}  ｜⊃／  ",
                f"{Fore.MAGENTA}  ／  ＼  "
            ],
            "sleepy": [
                f"{Fore.BLUE}   ∧＿∧   ",
                f"{Fore.BLUE}  ( ＿ω＿)  ",
                f"{Fore.BLUE}  ｜⊃／  ",
                f"{Fore.BLUE}  ／  ＼  zzz"
            ],
            "surprised": [
                f"{Fore.CYAN}   ∧＿∧   ",
                f"{Fore.CYAN}  (◎ω◎)  ",
                f"{Fore.CYAN}  ｜⊃／  ",
                f"{Fore.CYAN}  ／  ＼  "
            ],
            "angry": [
                f"{Fore.RED}   ∧＿∧   ",
                f"{Fore.RED}  (╬｀ω´)  ",
                f"{Fore.RED}  ｜⊃／  ",
                f"{Fore.RED}  ／  ＼  "
            ]
        }
        return faces.get(self.mood, faces["happy"])
    
    def get_response(self, user_input):
        """根据用户输入生成回应"""
        user_input = user_input.lower().strip()
        
        # 关键词回应
        if any(word in user_input for word in ["你好", "hello", "hi", "嗨"]):
            self.mood = "happy"
            return random.choice([
                "你好呀！今天也要开心哦 ✨",
                "嗨嗨！见到你真高兴！",
                "你好你好！有什么我可以帮你的吗？"
            ])
        
        elif any(word in user_input for word in ["可爱", "萌", "kawaii"]):
            self.mood = "shy"
            return random.choice([
                "呜...被夸了...好害羞...///",
                "谢、谢谢...你也很可爱啦！",
                "哼哼，我知道我很可爱啦！"
            ])
        
        elif any(word in user_input for word in ["困", "睡觉", "sleep", "累"]):
            self.mood = "sleepy"
            return random.choice([
                "呜...我也有点困了...zzz",
                "熬夜对身体不好哦，早点休息吧~",
                "呼啊...让我打个哈欠..."
            ])
        
        elif any(word in user_input for word in ["哇", "天啊", "震惊", "wow"]):
            self.mood = "surprised"
            return random.choice([
                "哇！真的假的！？",
                "Σ(っ °Д °;)っ 好厉害！",
                "哇哦——！"
            ])
        
        elif any(word in user_input for word in ["生气", "烦", "讨厌", "气死"]):
            self.mood = "angry"
            return random.choice([
                "哼！人家生气了！",
                "不要惹我哦！我超凶的！",
                "(╯‵□′)╯︵┻━┻"
            ])
        
        # 默认回应
        self.mood = "happy"
        return random.choice([
            "嗯嗯，我在听呢~",
            "原来如此！",
            "有意思呢！",
            "然后呢然后呢？",
            "哇，好棒！"
        ])
    
    def check_time_mood(self):
        """根据时间自动调整状态"""
        hour = datetime.now().hour
        if hour >= 23 or hour <= 5:
            if random.random() < 0.3:
                self.mood = "sleepy"
    
    def display(self):
        """显示角色和界面"""
        print("\033c", end="")  # 清屏
        
        # 显示角色
        print(f"\n{Fore.GREEN}{'='*40}{Style.RESET_ALL}")
        print(f"     🌟 {self.name} 🌟\n")
        
        for line in self.get_ascii_face():
            print(f"        {line}")
        
        print(f"\n        状态：{self.moods.get(self.mood, '开心')}")
        print(f"{Fore.GREEN}{'='*40}{Style.RESET_ALL}\n")
    
    def run(self):
        """运行主循环"""
        print(f"{Fore.CYAN}🐱 Terminal-Chan 启动中...{Style.RESET_ALL}")
        time.sleep(1)
        
        while True:
            self.check_time_mood()
            self.display()
            
            # 提示输入
            user_input = input(f"{Fore.YELLOW}💬 你说：{Style.RESET_ALL}").strip()
            
            if user_input.lower() in ["quit", "exit", "退出"]:
                self.mood = "sad" if "sad" in self.moods else "happy"
                self.display()
                print(f"{Fore.MAGENTA}👋 再见啦！下次再来陪我玩哦~{Style.RESET_ALL}")
                break
            
            if user_input.lower() in ["help", "帮助"]:
                print(f"\n{Fore.CYAN}📖 帮助信息：{Style.RESET_ALL}")
                print("   - 输入文字和我聊天")
                print("   - 输入 quit/exit 退出")
                print("   - 试试说 '你好'、'可爱'、'困了' 等关键词~")
                input(f"\n{Fore.YELLOW}按回车继续...{Style.RESET_ALL}")
                continue
            
            if not user_input:
                continue
            
            # 生成回应
            response = self.get_response(user_input)
            print(f"\n{Fore.MAGENTA}💗 {self.name}说：{Style.RESET_ALL}{response}")
            time.sleep(1.5)

if __name__ == "__main__":
    try:
        chan = TerminalChan()
        chan.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.MAGENTA}👋 再见啦！{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}😢 出错了：{e}{Style.RESET_ALL}")
