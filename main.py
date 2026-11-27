import re
text="笔11.45元,本子7.99元,橡皮3.25元"
pattern=re.compile(r"\d+\.\d+")
price_str_list=pattern.findall(text)
prices=[float(s)for s in price_str_list]
total=sum(prices)
print("提取到的价格:",prices)
print(f"价格总和:{total:.2f}")