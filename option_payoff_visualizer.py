# Option Payoff Visualizer
def payoff(kind,strike,premium,spot):
    intrinsic=max(spot-strike,0) if kind=="call" else max(strike-spot,0)
    return intrinsic-premium
def breakeven(kind,strike,premium):
    return strike+premium if kind=="call" else strike-premium
def max_loss(premium):return -premium
def max_profit(kind,strike,premium):
    return float("inf") if kind=="call" else strike-premium
def table(kind,strike,premium,spots):
    return [(s,payoff(kind,strike,premium,s)) for s in spots]
def chart(kind,strike,premium,lo,hi,steps=21):
    lines=[]
    for i in range(steps):
        spot=lo+(hi-lo)*i/(steps-1);p=payoff(kind,strike,premium,spot)
        bar="#"*int(max(p,0)/5);neg="-"*int(max(-p,0)/5)
        lines.append(f"{spot:7.0f} | {neg:10s}{bar} {p:+.0f}")
    return "\n".join(lines)
if __name__=="__main__":
    for kind in ("call","put"):
        print(f"\n{kind.title()} strike 100 premium 6: breakeven {breakeven(kind,100,6)}, max loss {max_loss(6)}, max profit {max_profit(kind,100,6)}")
        print(chart(kind,100,6,70,140))
