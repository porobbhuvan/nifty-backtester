def total_return(equity):

    return equity.iloc[-1] - 1

def annualized_return(equity):

    years = len(equity) / 252

    return (
        equity.iloc[-1]
        **
        (1/years)
    ) - 1

import numpy as np


def annualized_volatility(returns):

    return returns.std() * np.sqrt(252)

def sharpe_ratio(returns):

    return (
        returns.mean()
        /
        returns.std()
    ) * np.sqrt(252)

def max_drawdown(equity):

    running_max = equity.cummax()


    drawdown = (
        equity / running_max
    ) - 1


    return drawdown.min()

def win_rate(strategy_returns):

    trades = strategy_returns[
        strategy_returns != 0
    ]


    return (
        (trades > 0).sum()
        /
        len(trades)
    )

def avg_win_loss(strategy_returns):

    trades = strategy_returns[
        strategy_returns != 0
    ]


    avg_win = trades[
        trades > 0
    ].mean()


    avg_loss = trades[
        trades < 0
    ].mean()


    return avg_win, avg_loss

def momentum_signal(m):

    if m > 0:
        return 1

    elif m < 0:
        return -1

    else:
        return 0


multi_stock_df["Momentum_Signal"] = (
    multi_stock_df["Momentum_20"]
    .apply(momentum_signal)
)