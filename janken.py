import random

hands = ["グー", "チョキ", "パー"]
player = input("グー/チョキ/パー を選んでください: ")
computer = random.choice(hands)

print(f"あなた: {player}")
print(f"コンピュータ: {computer}")

if player == computer:
    print("あいこです")
elif (player == "グー" and computer == "チョキ") or \
     (player == "チョキ" and computer == "パー") or \
     (player == "パー" and computer == "グー"):
    print("あなたの勝ち！")
else:
    print("あなたの負け…")
