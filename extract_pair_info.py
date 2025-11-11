import yaml
from freqtrade.exchange import Exchange
from freqtrade.resolvers import ExchangeResolver
from freqtrade.configuration import Configuration

# 您的交易对列表
pairs = [
    "BTC/USDT:USDT", "ETH/USDT:USDT", "BNB/USDT:USDT", "XRP/USDT:USDT", "SOL/USDT:USDT",
    "DOGE/USDT:USDT", "TRX/USDT:USDT", "ADA/USDT:USDT", "LINK/USDT:USDT",
    "SUI/USDT:USDT", "HYPE/USDT:USDT", "XLM/USDT:USDT", "AVAX/USDT:USDT",
    "BCH/USDT:USDT", "HBAR/USDT:USDT", "LTC/USDT:USDT", "TON/USDT:USDT",
    "DOT/USDT:USDT", "XMR/USDT:USDT", "WLFI/USDT:USDT", "UNI/USDT:USDT",
    "AAVE/USDT:USDT", "ENA/USDT:USDT", "NEAR/USDT:USDT", "APT/USDT:USDT",
    "TAO/USDT:USDT", "ASTER/USDT:USDT", "ETC/USDT:USDT", "ONDO/USDT:USDT",
    "IP/USDT:USDT", "ZEC/USDT:USDT", "WLD/USDT:USDT", "POL/USDT:USDT"
]

config = Configuration.from_files(["/workspace/config_binance.json"])

# 加载交易所
exchange = ExchangeResolver.load_exchange(config)

# 提取市场信息
pair_info = {}
for pair in pairs:
    if pair in exchange.markets:
        market = exchange.markets[pair]
        pair_info[pair] = {
            "limits": {
                "amount_min": market["limits"]["amount"]["min"],
                "cost_min": market["limits"]["cost"]["min"],
            },
            "precision": {
                "amount": market["precision"]["amount"],
                "price": market["precision"]["price"]
            },
        }
print(pair_info)
# 保存到 YAML 文件
with open("/workspace/pair_limits.yaml", "w") as f:
    yaml.dump(pair_info, f, default_flow_style=False, allow_unicode=True)