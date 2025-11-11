# binance前30市值币种下单数量和精度限制项目

依赖于freqtrade镜像

运行

```
docker compose up -d
```

需要代理设置在config_binance.json中

运行的结果是yaml格式保存在pair_limit.yaml中

```
AAVE/USDT:USDT:
  limits:
    amount_min: 0.1
    cost_min: 5.0
  precision:
    amount: 0.1
    price: 0.01
```

分别表示币最小数量限制
USDT最小限制
币的数量能保留的小数位数
价格能保留的小数位数