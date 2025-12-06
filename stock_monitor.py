import yfinance as yf
import pandas as pd
import time
from datetime import datetime

# --- 設定 ---
# 監視したい銘柄のティッカーシンボル（例: Apple）
TICKER = "AAPL"
# 警告を発する価格の閾値（この価格を下回ったら警告）
ALERT_PRICE = 180.00
# 監視の間隔（秒）
MONITOR_INTERVAL = 60 

def get_stock_price(ticker):
    """
    指定されたティッカーシンボルの現在の株価を取得する関数
    """
    try:
        # yfinanceを使用してTickerオブジェクトを作成
        stock = yf.Ticker(ticker)
        
        # 'info'から現在の株価を取得
        # 'regularMarketPrice'は通常取引時間の最新価格
        current_price = stock.info.get('regularMarketPrice')
        
        if current_price is None:
             # 'regularMarketPrice'がない場合、代わりに'currentPrice'などを試す
            current_price = stock.info.get('currentPrice')
        
        return current_price
    
    except Exception as e:
        print(f"エラーが発生しました: {e}")
        return None

def main_monitor():
    """
    株価監視のメインループ
    """
    print(f"--- 株価監視プログラムを開始 ---")
    print(f"対象銘柄: {TICKER}")
    print(f"警告閾値: ${ALERT_PRICE}")
    print(f"監視間隔: {MONITOR_INTERVAL}秒")
    print("--------------------------------")

    while True:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 株価を取得
        price = get_stock_price(TICKER)
        
        if price is not None:
            print(f"[{current_time}] 現在の株価: ${price:.2f}")
            
            # 閾値チェック
            if price < ALERT_PRICE:
                print("**************************************************")
                print(f"🚨 警告! {TICKER} の株価が ${ALERT_PRICE} を下回りました! (現在: ${price:.2f})")
                print("**************************************************")
            elif price >= ALERT_PRICE:
                 # 閾値以上の場合のメッセージ（任意）
                 pass
            
        else:
            print(f"[{current_time}] 株価を取得できませんでした。")
        
        # 指定された間隔だけ待機
        time.sleep(MONITOR_INTERVAL)

# スクリプトが直接実行された場合にmain_monitorを実行
if __name__ == "__main__":
    try:
        main_monitor()
    except KeyboardInterrupt:
        print("\n--- 株価監視プログラムを終了します ---")
