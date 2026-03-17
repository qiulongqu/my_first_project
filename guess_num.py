import random

print("欢迎来到猜数字游戏！")
# 让电脑随机生成一个 1 到 100 之间的数字
secret_number = random.randint(1, 100)
attempts = 0

while True:
    # 接收玩家输入的数字
    guess_str = input("猜猜我心里想的是哪个数字 (1-100)：")
    
    # 防止用户输入非数字内容导致程序崩溃
    if not guess_str.isdigit():
        print("请输入有效的数字哦！")
        continue
        
    guess = int(guess_str)
    attempts += 1

    # 核心判断逻辑
    if guess < secret_number:
        print("太小了，再往大猜一点！")
    elif guess > secret_number:
        print("太大了，往小猜一点！")
    else:
        print(f"🎉 恭喜你，猜对了！数字就是 {secret_number}。")
        print(f"你一共猜了 {attempts} 次。")
        break # 猜对了就退出游戏