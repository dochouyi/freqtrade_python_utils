from freqtrade.resolvers import ExchangeResolver
from freqtrade.configuration import Configuration
import yaml
import os


def get_all_market(exchange_name,type):
    config_path = f"/workspace/config/config_{exchange_name}.json"
    config = Configuration.from_files([config_path])
    exchange = ExchangeResolver.load_exchange(config, validate=False)
    available_pairs=None
    if type == 'spot':
        available_pairs = exchange.get_markets(
            quote_currencies=["USDT"],  # 添加这一行
            spot_only=True,  # 只要现货
            tradable_only=False,
            active_only=True  # 或 False 来包含非活跃市场
        ).keys()
    else:
        available_pairs = exchange.get_markets(
            quote_currencies=["USDT"],  # 添加这一行
            futures_only=True,  # 只要合约
            tradable_only=False,
            active_only=True  # 或 False 来包含非活跃市场
        ).keys()

    available_pairs=list(available_pairs)
    os.makedirs("/workspace/market_list/", exist_ok=True)
    with open(f"/workspace/market_list/{exchange_name}_{type}_list.yaml", "w", encoding="utf-8") as f:
        yaml.dump(available_pairs, f, allow_unicode=True)



if __name__ == "__main__":
    exchange_name_list=[
        'binance',
        'bybit',
        'okx',
        'bitget'
    ]
    type_list=[
        'spot',
        'futures'
    ]
    for exchange_name in exchange_name_list:
        for type in type_list:
            get_all_market(exchange_name,type)


