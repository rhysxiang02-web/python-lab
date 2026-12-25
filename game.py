from cards import hand_value, new_deck


def show(hand):
    return " ".join(map(str, hand)) + f"  ({hand_value(hand)})"


def play(deck, ask=input, tell=print):
    player = [deck.pop(), deck.pop()]
    dealer = [deck.pop(), deck.pop()]
    tell(f"电脑明牌  {dealer[0]}  ?")
    tell("你的牌  " + show(player))
    while hand_value(player) < 21:
        action = ask("要牌 h / 停牌 s > ").strip().lower()
        if action == "s":
            break
        if action != "h":
            tell("请输入 h 或 s。")
            continue
        player.append(deck.pop())
        tell("你的牌  " + show(player))
    if hand_value(player) > 21:
        tell("你爆牌了。")
        return "负"
    while hand_value(dealer) < 17:
        dealer.append(deck.pop())
    tell("电脑  " + show(dealer))
    p, d = hand_value(player), hand_value(dealer)
    if d > 21 or p > d:
        return "胜"
    return "平" if p == d else "负"


def main():
    totals = dict.fromkeys("胜平负", 0)
    while True:
        result = play(new_deck())
        totals[result] += 1
        print("本局：" + result, "  累计：", totals)
        if input("再来一局？[y/N] ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()
