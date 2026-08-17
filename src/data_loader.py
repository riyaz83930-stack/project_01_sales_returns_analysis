import pandas as pd

def load_all_data(orders_path, returns_path, cost_path):
    orders = pd.read_csv(orders_path)
    returns = pd.read_csv(returns_path)
    cost = pd.read_csv(cost_path)
    return orders, returns, cost