x = 22

print(int(x))

# 这叫注释啊  使用type() 或者 int(x) str(x) float(x) 这是convert
print(type(str(x)))

name_ = "tingqq7z"
salary_ = 9500
result_ = "%s 余额只剩2000快" % name_

print(result_)

result_1 = "%s 月薪 %s 元" % (name_, salary_)
print(result_1)

result_2 = print(f"{name_} format格式化月薪 {salary_} 元")


resultString_ = ["1","2","3"]
for i in resultString_:
    print(i)