import random
import time
a = ["大安", "留连", "速喜", "赤口", "小吉", "空亡"]
b = {
    "大安": "大安事事昌.代表大吉大利",
    "留连": "留连事难成.代表有阻力.拖延",
    "速喜": "速喜喜来临，表示好事在眼前",
    "赤口": "赤口主口舌，执有官讼，事态不和",
    "小吉": "小吉最吉昌，事情有好结果",
    "空亡": "空亡事不祥，凶卦，事情不利"
}
def wait_space():
    input("")

def game():
    a = random.randint(1,10)
    chance = 3
    history = []
    while chance > 0:
        b = int(input("猜妲今天的幸运数，剩余{}次机会： ".format(chance)))
        history.append(b)
        if b == a:
            print("花车颠呀颠纳西妲睁开眼awa")
            wait_space()
            print("恭喜你呀喵（妲对你眨了眨眼awa）！")
            wait_space()
            print("恭喜你通过了考验（妲笑了笑拉起你的手awa）！")
            wait_space()
            print("跟着我去下一关叭（妲缓缓牵起你的手awa）！")
            return True
        else:
            chance = chance - 1
            if len(history) == 2:
                pool = [num for num in range(1,11) if num not in history and num != a]
                tip_candidates = random.sample(pool,2) + [a]
                random.shuffle(tip_candidates)
                print(f"喵提示你！在这三个数里面选出正确答案哟awa！：{tip_candidates}")
            if chance > 0:
                print("纳西妲对你回眸一笑awa! ")
            else:
                print("机会用完啦，答案是",a)
                return False
def d(e):
    f = (e - 1) % 6
    return a[f]

def g():
    print("妲常言:生死有命，富贵在天awa！")
    input("按下回车，让纳西妲为你抽今天的签awa！")
    print("纳西妲为你抽取中……")
    num1 = random.randint(1,12)
    num2 = random.randint(1,12)
    num3 = random.randint(1,12)

    gua1 = d(num1)
    gua2 = d(num2)
    gua3 = d(num3)

    time.sleep(1.2)
    print(f"\n卦象：{gua1}，{gua2}，{gua3}")
    time.sleep(1.5)
    print(f"【{gua1}】{b[gua1]}")
    time.sleep(1.5)
    print(f"【{gua2}】{b[gua2]}")
    time.sleep(1.5)
    print(f"【{gua3}】{b[gua3]}")
    print("呐呐~祝你生活万事顺遂awa！")
while True:
    win = game()
    if win:
        c = input("\n准备进入下一关awa！")
        Mumutoyao = ""
        g()
        break
    c = input("\n请选择：1继续游戏 / 2结束程序\n输入数字：")
    if c == "2":
        print("下次再来找纳西妲玩吧awa~")
        break
    elif c == "1":
        print("新一轮游戏开始了喵awa！")
    else:
        print("输入不对qwq！")
        break