import os
import yaml


class AnalyseCoinList(object):
    def __init__(self):
        self.exchange_name_list = [
            'binance',
            'bybit',
            'okx',
            'bitget'
        ]
        self.type_list = [
            'spot',
            'futures'
        ]

    def read_coins(self):
        self.coin_lists = {}
        for exchange_name in self.exchange_name_list:
            for type in self.type_list:
                file_key = f"{exchange_name}_{type}"
                file_path = f"./market_list/{file_key}_list.yaml"
                if os.path.exists(file_path):
                    with open(file_path, "r", encoding="utf-8") as f:
                        pairs = yaml.safe_load(f)
                        # 如果 pairs 是 None，则保存为空列表
                        self.coin_lists[file_key] = pairs if pairs else []
                else:
                    print(f"文件不存在: {file_path}")
                    self.coin_lists[file_key] = []

    def filter_usdt_suffix(self):
        """
        处理 self.coin_lists 字典，将每个币对中的 '/USDT' 和 '/USDT:USDT' 去掉，
        结果保存在 self.coin_lists_filtered 字典中。
        """
        self.coin_lists_filtered = {}
        for key, pairs in self.coin_lists.items():
            filtered_pairs = []
            for pair in pairs:
                if pair.endswith('/USDT:USDT'):
                    filtered_pair = pair.replace('/USDT:USDT', '')
                elif pair.endswith('/USDT'):
                    filtered_pair = pair.replace('/USDT', '')
                else:
                    filtered_pair = pair
                filtered_pairs.append(filtered_pair)
            self.coin_lists_filtered[key] = filtered_pairs

        # 可选：打印结果检查
        for key, filtered in self.coin_lists_filtered.items():
            print(f"{key} 过滤后币对示例: {filtered[:10]}")


if __name__ == "__main__":
    analyse = AnalyseCoinList()
    analyse.read_coins()
    analyse.filter_usdt_suffix()