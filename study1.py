#爬取近5年英伟达的股价，并且查看其走势
import yfinance as yf
import matplotlib.pyplot as plt
# 获取英伟达的股票数据
nvidia = yf.Ticker("NVDA")
# 获取近5年的历史数据
hist = nvidia.history(period="5y")
# 绘制股价走势
plt.figure(figsize=(12, 6))
plt.plot(hist.index, hist['Close'], label='NVDA Close Price')
plt.title('NVIDIA Stock Price Over the Last 5 Years')
plt.xlabel('Date')
plt.ylabel('Close Price (USD)')
plt.legend()
plt.grid()
plt.show()
