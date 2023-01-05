https://www.runoob.com/python3/python3-tutorial.html

https://kh-coding.blogspot.com/p/python-46.html?fbclid=IwAR1fGIL7Xvs4P8sINxyhm9aSjmW5EKUW415yJNiVPAfWWIdlCykCGd7IJew

寫到

[Python3 面向对象 | 菜鸟教程 (runoob.com)](https://www.runoob.com/python3/python3-class.html)

費式數列

```
# 兩個元素的總和確定了下一個數 
a, b = 0, 1
while b < 10:
    print(b)
    a, b = b, a+b
n=b
m=a+b
a=n
b=m
# output:
1
1
2
3
5
8

a, b = 0, 1
while b < 1000:
    print(b, end=',')
    a, b = b, a+b
#output:
1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,...
```

# 條件

### 1. if(else、elif)

```
var1 = 100
if var1:
    print ("1 - if 表達式條件為 true")
    print (var1)
 
var2 = 0
if var2:
    print ("2 - if 表達式條件為 true")
    print (var2)
print ("Good bye!")
#output:
1 - if 表達式條件為 true
100
Good bye!

age = int（input（“請輸入你家狗狗的年齡： ” ))  
print("")  
if   age <= 0： 
	print（“你是在逗我吧！ ")  
elif  age == 1: 
	print( 「相當於14歲的人。 ")  
elif  age == 2: 
	print( 相當於22歲的人。 ")  
elif  age > 2: 
	human = 22 + (age -2)*5  
	print （“對應人類年齡： ”， human） 
### 退出提示  
input（“點擊 enter 鍵退出")
#output:
請輸入你家狗狗的年齡: 1

相當於14歲的人。
點擊 enter 鍵退出
```

### 運算符

| 操作符 | 描述                     |
| ------ | ------------------------ |
| `<`    | 小於                     |
| `<=`   | 小於或等於               |
| `>`    | 大於                     |
| `>=`   | 大於或等於               |
| `==`   | 等於，比較兩個值是否相等 |
| `!=`   | 不等於                   |

### 2. match... case

```
mystatus=400
print(http_error(400))

def http_error(status):
match status:
case 400:
return "Bad request"
case 404:
return "Not found"
case 418:
return "I'm a teapot"
case _:
return "Something's wrong with the internet"
#output:
Bad request
#1個 case 也可以設置多個符合條件，條件使用 | 隔開
case 401|403|404:
       return "Not allowed"
```

# 迴圈

### 1. while

```
var = 1  
while  var == 1 : # 表示式永遠為 true 
	num = int（input（“輸入一個數字 ： “）） 
	print （”你輸入的數字是： “， num)  

print  ("Good bye!")
#output:
輸入一個數字  :5
你輸入的數字是:  5
輸入一個數字  :
#可以按ctrl+c中斷

# +else
count = 0
while count<  5：
	print （count， “ 小於 5”）  
	count  =  count + 1 
else：  
	print （count， “ 大於或等於 5")
#output:
0  小於 5
1  小於 5
2  小於 5
3  小於 5
4  小於 5
5  大於或等於 5
```

### 2. for

```
sites = ["Baidu", "Google","Runoob","Taobao"]
for site in sites:
    print(site)
#output:
Baidu
Google
Runoob
Taobao
#列印字串中的每個字元
word = 'runoob'
 
for letter in word:
    print(letter)
#output:
r
u
n
o
o
b

#  1 到 5 的所有數字：
for number in range(1, 6):
    print(number)
#output:
1
2
3
4
5

#+else
for x in range(6):
  print(x)
else:
  print("Finally finished!")
#output:
0
1
2
3
4
5
Finally finished!

sites = ["Baidu", "Google","Runoob","Taobao"]
for site in sites:
    if site == "Runoob":
        print("菜鳥教程!")
        break
    print("迴圈數據 " + site)
else:
    print("沒有迴圈數據！!")
print("完成迴圈!")
#output:
迴圈數據 Baidu
迴圈數據 Google
菜鳥教程!
完成迴圈!
# +range()
>>>for i in range(5):
...     print(i)
...
0
1
2
3
4

>>>for i in range(0, 10, 3) :
    print(i)
 
    
0
3
6
9

>>>for i in range(-10, -100, -30) :
    print(i)
 
    
-10
-40
-70
# +range & len()
>>>a = ['Google', 'Baidu', 'Runoob', 'Taobao', 'QQ']
>>> for i in range(len(a)):
...     print(i, a[i])
... 
0 Google
1 Baidu
2 Runoob
3 Taobao
4 QQ

#+range->list
>>>list(range(5))
[0, 1, 2, 3, 4]
```

### 3. break & continue

```
#+break
n = 5
while n > 0:
    n -= 1
    if n == 2:
        break
    print(n)
print('迴圈结束。')
#output:
4
3
迴圈结束。

for letter in 'Runoob':     # 第一個實例
   if letter == 'b':
      break
   print ('當前字母為:', letter)
  
var = 10                    # 第二個實例
while var > 0:              
   print ('當前變數值為 :', var)
   var = var -1
   if var == 5:
      break
 
print ("Good bye!")
#output:
當前字母為: R
當前字母為: u
當前字母為: n
當前字母為: o
當前字母為: o
當前變數值為 : 10
當前變數值為 : 9
當前變數值為 : 8
當前變數值為 : 7
當前變數值為 : 6
Good bye!

#+continue

n = 5
while n > 0:
    n -= 1
    if n == 2:
        continue
    print(n)
print('迴圈结束。')
#output:
4
3
1
0
迴圈结束。

for letter in 'Runoob':     # 第一個實例
   if letter == 'o':        # 字母為 o 時跳過輸出
      continue
   print ('當前字母:', letter)
 
var = 10                    # 第二個實例
while var > 0:              
   var = var -1
   if var == 5:             # 變數為 5 時跳過輸出
      continue
   print ('當前變數值 :', var)
print ("Good bye!")
#output:
當前字母: R
當前字母: u
當前字母: n
當前字母: b
當前變數值 : 9
當前變數值 : 8
當前變數值 : 7
當前變數值 : 6
當前變數值 : 4
當前變數值 : 3
當前變數值 : 2
當前變數值 : 1
當前變數值 : 0
Good bye!
```

### 4. pass

```
for letter in 'Runoob': 
   if letter == 'o':
      pass
      print ('執行 pass')
   print ('當前字母 :', letter)
 
print ("Good bye!")
#output:
當前字母 : R
當前字母 : u
當前字母 : n
執行 pass
當前字母 : o
執行 pass
當前字母 : o
當前字母 : b
Good bye!
```

# 反覆運算器與生成器

### 1. 反覆運算器

```
>>> list=[1,2,3,4]
>> > it = iter（list） # 建立反覆運算器物件
>>> print （next（it）） # 輸出反覆運算器的下一個元素
1
>>> print (next(it))
2

list=[1,2,3,4 ] 
it = iter（list） # 建立反覆運算器物件  
for  x  in  it: 
	print  ( x, end=" ")
#output:
1 2 3 4

import sys # 引入 sys 模組 
list=[ 1,2,3,4]  
it = iter （list） # 建立反覆運算器物件 
while True：  
	try: 
		print  (next(it))   
	except  StopIteration: 
		sys. exit()
#output:
1
2
3
4

class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self
 
  def __next__(self):
    x = self.a
    self.a += 1
    return x
 
myclass = MyNumbers()
myiter = iter(myclass)
 
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
#output:
1
2
3
4
5
........................................
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self
 
  def __next__(self):
    if self.a <= 20:
      x = self.a
      self.a += 1
      return x
    else:
      raise StopIteration
 
myclass = MyNumbers()
myiter = iter(myclass)
 
for x in myiter:
  print(x)
#output:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
```

### 2. 生成器

- 費式數列

```
import sys
 
def fibonacci(n): 
    a, b, counter = 0, 1, 0
    while True:
        if (counter > n): 
            return
        yield a
        a, b = b, a + b
        counter += 1
f = fibonacci(10) # f 是一個反覆運算器，由生成器返回生成
 
while True:
    try:
        print (next(f), end=" ")
    except StopIteration:
        sys.exit()
#output:
0 1 1 2 3 5 8 13 21 34 55
```



# 函數

```
def hello() :
    print("Hello World!")

hello()

def max(a, b):
    if a > b:
        return a
    else:
        return b
 
a = 4
b = 5
print(max(a, b))
#output:
5

def area(width, height):
    return width * height
 
def print_welcome(name):
    print("Welcome", name)
 
print_welcome("Runoob")
w = 4
h = 5
print("width =", w, " height =", h, " area =", area(w, h))
#output:
Welcome Runoob
width = 4  height = 5  area = 20

# 定義函數
def printme( str ):
   # 列印任何傳入的字串
   print (str)
   return
 
# 呼叫函數
printme("我要呼叫使用者自定義函數!")
printme("再次呼叫同一函數")
#output:
我要呼叫使用者自定義函數!
再次呼叫同一函數
```

### 可更改（mutable）與不可更改（immutable）物件

- 不可更改物件

```
def change(a):
    print(id(a))   # 指向的是同一個物件
    a=10
    print(id(a))   # 一個新物件
 
a=1
print(id(a))
change(a)
#output:
4379369136
4379369136
4379369424
```

- 可更改物件

```
# 可寫函數說明
def changeme( mylist ):
   "修改傳入的清單"
   mylist.append([1,2,3,4])
   print ("函數內取值： ", mylist)
   return
 
# 調用changeme函數
mylist = [10,20,30]
changeme( mylist )
print ("函數外取值： ", mylist)
#output:
函數内取值:  [10, 20, 30, [1, 2, 3, 4]]
函數外取值:  [10, 20, 30, [1, 2, 3, 4]]
```

### 參數

1. 必需參數
2. 關鍵字參數
3. 默認參數
4. 不定長參數

- 必需參數

```
#可寫函數說明
def printme( str ):
   "列印任何傳入的字串"
   print (str)
   return
 
# 調用 printme 函數，不加參數會報錯
printme()
#output:
Traceback (most recent call last):
  File "test.py", line 10, in <module>
    printme()
TypeError: printme() missing 1 required positional argument: 'str'
```

- 關鍵字參數

```
#可寫函數說明
def printme( str ):
   "列印任何傳入的字串"
   print (str)
   return
 
# 調用 printme 函數
printme( str = "菜鳥教程")
#output:
菜鳥教程
```

- 默認參數

```
#可寫函數說明
def printinfo( name, age = 35 ):
   "列印任何傳入的字串"
   print ("名字: ", name)
   print ("年齡: ", age)
   return
 
#調用printinfo函數
printinfo( age=50, name="runoob" )
print ("------------------------")
printinfo( name="runoob" )
#output:
名字: runoob
年齡: 50
------------------------
名字: runoob
年齡: 35
```

- 不定長參數

```
#可寫函數說明
def printinfo( arg1, *vartuple ):
   "列印任何傳入的字串"
   print ("輸出:")
   print (arg1)
   print (vartuple)
 
# 調用printinfo函數
printinfo( 70, 60, 50 )
#output:
輸出:
70
(60, 50)

#可寫函數說明
def printinfo( arg1, *vartuple ):
   "列印任何傳入的字串"
   print ("輸出:")
   print (arg1)
   for var in vartuple:
      print (var)
   return
 
# 調用printinfo函數
printinfo( 10 )
printinfo( 70, 60, 50 )
#output:
輸出:
10
輸出:
70
60
50

#可寫函數說明
def printinfo( arg1, **vardict ):
   "列印任何傳入的字串"
   print ("输出: ")
   print (arg1)
   print (vardict)
 
# 調用printinfo函數
printinfo(1, a=2,b=3)
#output:
輸出:
1
{'a': 2, 'b': 3}
# 聲明函數時，參數中星號 * 可以單獨出現
def f(a,b,*,c):
    return a+b+c
>>> def f(a,b,*,c):
...     return a+b+c
>>> f(1,2,c=3) # 如果單獨出現星號 *，則星號 * 後的參數必須用關鍵字傳入
6
```

### 匿名函數(lambda)

```
x = lambda a : a + 10
print(x(5))
#output:
15

# 可寫函數說明
sum = lambda arg1, arg2: arg1 + arg2
 
# 調用sum函數
print ("相加後的值為 : ", sum( 10, 20 ))
print ("相加後的值為 : ", sum( 20, 20 ))
#output:
相加後的值為 : 30
相加後的值為 : 40

def myfunc(n):
  return lambda a : a * n
 
mydoubler = myfunc(2)
mytripler = myfunc(3)
 
print(mydoubler(11))
print(mytripler(11))
#output:
22
33

# 可寫函數說明
def sum( arg1, arg2 ):
   # 返回2個參數的和.”
   total = arg1 + arg2
   print ("函數内 : ", total)
   return total
 
# 調用sum函數
total = sum( 10, 20 )
print ("函數外 : ", total)
#output:
函數内 : 30
函數外 : 40
```

### 強制位置參數

- 形式參數:是一個佔位元，它沒有數據，只能等到函數被調用時接收傳遞進來的數據，所以稱為形式參數，簡稱形參
- 實際參數:函數被調用時給出的參數包含了實實在在的數據，會被函數內部的代碼使用，所以稱為實際參數，簡稱實參

```
def f(a, b, /, c, d, *, e, f):
    print(a, b, c, d, e, f)
形參 a 和 b 必須使用指定位置參數(10,20)，c 或 d 可以是指定位置參數或關鍵字參數形式，而 e 和 f 要求為關鍵字參數形式(f=60)
f(10, 20, 30, d=40, e=50, f=60)
error ex:
f(10, b=20, c=30, d=40, e=50, f=60)   # b 不能使用關鍵字參數形式
f(10, 20, 30, 40, 50, f=60)           # e 必須使用關鍵字參數形式
```

### 數據結構

| 方法              | 描述                                                         |
| ----------------- | ------------------------------------------------------------ |
| list.append(x)    | 把一個元素添加到列表的結尾，相當於 a[len（a）：] = [x]。     |
| list.extend(L)    | 通過添加指定清單的所有元素來擴充清單，相當於 a[len（a）：] = L。 |
| list.insert(i, x) | 在指定位置插入一個元素。 第一個參數是準備插入到其前面的那個元素的索引，例如 a.insert（0， x） 會插入到整個清單之前，而 a.insert（len（a）， x） 相當於 a.append（x） 。 |
| list.remove(x)    | 刪除清單中值為 x 的第一個元素。 如果沒有這樣的元素，就會返回一個錯誤。 |
| list.pop([i])     | 從清單的指定位置移除元素，並將其返回。 如果沒有指定索引，a.pop（）返回最後一個元素。 元素隨即從清單中被移除。 （方法中 i 兩邊的方括弧表示這個參數是可選的，而不是要求你輸入一對方括弧，你會經常在 Python 庫參考手冊中遇到這樣的標記。 ） |
| list.clear()      | 移除清單中的所有項，等於del a[：]。                          |
| list.index(x)     | 返回清單中第一個值為 x 的元素的索引。 如果沒有匹配的元素就會返回一個錯誤。 |
| list.count(x)     | 返回 x 在清單中出現的次數。                                  |
| list.sort()       | 對清單中的元素進行排序。                                     |
| list.reverse()    | 倒排列表中的元素。                                           |
| list.copy()       | 返回清單的淺複製，等於a[：]。                                |

- ex:

```
>>> a = [66.25, 333, 333, 1, 1234.5]
>>> print（a.count（333）， a.count (66.25), a.count('x'))
2 1 0
>>> a.insert（2， -1）
>>> a.append（333）
>>> a
[ 66.25, 333, -1, 333, 1, 1234.5， 333]
>>> a.index（333）
1
>>> a.remove（333）
>>> a
[66.25, -1, 333, 1, 1234.5 ， 333]
>>> a.reverse（）
>> > a
[333, 1234.5, 1, 333 ， -1， 66.25]
>>> a.sort（ ）
>>> a
[-1， 1， 66.25, 333, 333, 1234.5]
```

- 將清單當做堆疊使用(pop（）)

```
>>> stack = [3， 4， 5]
>>> stack. append（6）
>>> stack. append（7）
>>> stack
[3， 4 ， 5， 6， 7]
>>> stack. pop（）
7
>>> stack
[3， 4， 5， 6]
>>> stack. pop（）
6
>>> stack. pop（）
5
>>> stack
[3，4]
```

- 將清單當作佇列使用

```
>>> from collections import deque
>>> queue = deque（[“Eric”， “John”， “Michael”]）
>>> queue. append（“Terry”） # Terry arrives
>>> queue. append（“Graham”） # Graham arrives
>>> queue. popleft（） # The first to arrive now leaves
'Eric'
>>> queue. popleft（） # The second to arrive now leaves
'John'
>>> queue # Remaining queue in order of arrival
deque(['Michael', 'Terry', ' Graham'])
```

- 清單推導式

```
>>> vec = [2， 4， 6]
>>> [3*x for x in vec]
[6, 12, 18]
>>> [[x, x**2] for x in vec]
[[2, 4] , [4, 16], [6, 36]]

>>> freshfruit = [' banana', ' loganberry ', 'passion fruit ']
>>> [weapon. strip() for weapon in freshfruit]
['banana', 'loganberry', 'passion fruit']

>>> [3*x for x in vec if x > 3]
[12, 18 ]
>>> [3*x for x in vec if x < 2]
[]

>>> vec1 = [2， 4， 6]
>>> vec2 = [ 4， 3， -9]
>>> [x*y for x in vec1 for y in vec2]
[8, 6, -18 , 16, 12, -36, 24, 18, -54 ]
>>> [x+y for x in vec1 for y in vec2]
[6, 5, -7, 8, 7, -5， 10， 9， -3]
>>> [vec1[i]*vec2[i] for i in range(len( vec1))]
[8, 12, -54]

>>> [str(round(355/113, i)) for i in range (1, 6)]
['3.1', '3.14' , '3.142', '3.1416', '3.14159']
```

- 嵌套清單解析

```
>>> matrix = [
...     [1, 2, 3, 4],
...     [5, 6, 7, 8],
...     [9, 10, 11, 12],
... ]
>>> [[row[i] for row in matrix] for i in range(4)]
[[1, 5, 9], [ 2, 6, 10], [3, 7, 11], [4, 8, 12]]

>>> transposed = []
>>> for i in range（4）：
... transposed. append([row[i] for row in matrix])
...
>>> transposed
[[1， 5， 9] , [2, 6, 10], [3 , 7, 11], [4, 8, 12 ]]
```

- del 語句

```
>>> a = [-1, 1, 66.25, 333, 333, 1234.5]
>>> del a[0]
>>> a
[1, 66.25, 333, 333, 1234.5 ]
>>> del a[2：4]
>>> a
[1， 66.25， 1234.5]
>>> del a[：]
>>> a
[]
# del 刪除實體變數
>>> del a
```

### 元組和序列

```
>>> t = 12345, 54321, 'hello!'
>>> t[0]
12345
>>> t
（ 12345, 54321, 'hello!' ）
>>> # Tuples may be nested：
... u = t, (1, 2, 3, 4, 5）
>>> u
（（12345， 54321 , 'hello!' ), (1, 2, 3, 4, 5 ))
```

### 集合

```
>>> basket = {'apple', 'orange', 'apple', 'pear', 'orange' ， 'banana'}
>>> print（basket） # 刪除重複的
{'orange', 'banana', 'pear', 'apple'}
>>> 'orange' in basket # 檢測成員
True
>>> 'crabgrass' in basket
False

>>> # 以下演示了兩個集合的操作
...
>>> a = set（'abracadabra'）
>>> b = set（'alacazam'）
>>> a # a 中唯一的字母
{ 'a', 'r', 'b', 'c', 'd'}
>>> a - b # 在 a 中的字母，但不在 b 中
{'r'， 'd'， 'b' }
>>> a | b # 在 a 或 b 中的字母
{'a'， 'c'， 'r'， 'd'， 'b', 'm', 'z', 'l'}
>>> a & b # 在 a 和 b 中都有的字母
{'a'， 'c'}
>>> a ^ b # 在 a 或 b 中的字母，但不同時在 a 和 b 中
{'r'， 'd'， 'b', 'm', 'z', 'l'}

>>> a = {x for x in 'abracadabra' if x not in 'abc'}
>>> a
{'r'， 'd'}
```

### 字典

```
>>> tel = {'jack'： 4098， 'sape'： 4139}
>>> tel[ 'guido'] = 4127
>>> tel
{'sape'： 4139， 'guido'： 4127， 'jack'： 4098}
>>> tel['jack']
4098
>>> del tel['sape' ]
>>> tel['irv'] = 4127
>> > tel
{'guido': 4127, 'irv': 4127, 'jack': 4098}
>>> list（tel.keys（））
['irv'， 'guido'， 'jack']
>>> sorted(tel.keys())
['guido', ' irv'， 'jack']
>>> 'guido' in tel
True
>>> 'jack' not in tel
False

>>> dict([('sape', 4139), ('guido', 4127), ('jack', 4098)])
{'sape': 4139, 'jack': 4098, 'guido': 4127}
```

### 技巧

```
>>> knights = {'gallahad': 'the pure', 'robin': 'the brave'}
>>> for k, v in knights. items():
... print(k, v)
...
gallahad the pure
robin the brave

>>> for i, v in enumerate(['tic', 'tac', 'toe'] ):
... print(i, v)
...
0 tic
1 tac
2 toe

#zip（）組合
>>> questions = ['name'， 'quest'， 'favorite color']
>>> answers = ['lancelot', 'the holy grail', 'blue']
>>> for q， a in zip（questions， answers）：
... print('What is your {0}? It is {1}.'. format(q, a))
...
What is your name? It is lancelot.
What is your quest? It is the holy grail.
What is your favorite color? It is blue.

# reversed（）
>>> for i in reversed(range(1, 10, 2) ):
... print(i)
...
9
7
5
3
1

# 使用 sorted（）
>>> basket = ['apple', 'orange', 'apple', 'pear', 'orange' ， 'banana']
>>> for f in sorted（ set(basket)):
... print(f)
...
apple
banana
orange
pear
```

# 模組

```
# Filename: support.py
 
def print_func( par ):
    print ("Hello : ", par)
    return

# Filename: test.py
# 匯入模組
import support
 
# 現在可以調用模組裡包含的函數了
support.print_func("Runoob")
$ python3 test.py 
#output:
Hello :  Runoob
```

費式數列

```
def fib(n):    
    a, b = 0, 1
    while b < n:
        print(b, end=' ')
        a, b = b, a+b
    print()
 
def fib2(n): 
    result = []
    a, b = 0, 1
    while b < n:
        result.append(b)
        a, b = b, a+b
    return result
>>> import fibo
>>>fibo.fib(1000)
1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987
>>> fibo.fib2(100)
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
>>> fibo.__name__
'fibo'
>>> fib = fibo.fib
>>> fib(500)
1 1 2 3 5 8 13 21 34 55 89 144 233 377
```

### from … import...

```
from modname import name1[, name2[, ... nameN]] # 指定模組的某個
from modname import * # 模組的所有
```

### __name__屬性

```
# Filename: using_name.py

if __name__ == '__main__':
   print('程式自身在運行')
else:
   print('我來自另一模組')
$ python using_name.py
#output:
程式自身在運行
$ python
>>> import using_name
我來自另一模組
>>>
```

### dir()函數

- 內置的函數 dir（） 可以找到模組內定義的所有名稱。 以一個字串清單的形式返回

```
>>> a = [1, 2, 3, 4, 5]
>>> import fibo
>>> fib = fibo.fib
>>> dir() # 得到一个当前模块中定义的属性列表
['__builtins__', '__name__', 'a', 'fib', 'fibo', 'sys']
>>> a = 5 # 建立一个新的变量 'a'
>>> dir()
['__builtins__', '__doc__', '__name__', 'a', 'sys']
>>>
>>> del a # 删除变量名a
>>>
>>> dir()
['__builtins__', '__doc__', '__name__', 'sys']
>>>
```

### 標準模組

- 變數 sys.ps1 和 sys.ps2 定義了主提示符和副提示符所對應的字串

```
>>> import sys
>>> sys.ps1
'>>> '
>>> sys.ps2
'... '
>>> sys.ps1 = 'C> '
C> print('Runoob!')
Runoob!
C> 
```

- package(... .py)

# 輸入和輸出

```
>>> s = 'Hello， Runoob'
>>> str（s）
'Hello， Runoob'
>>> repr（s）
“'Hello， Runoob'”
>>> str （1/7）
'0.14285714285714285'
>>> hello = 'hello， runoob\n'# repr（） 函數可以轉義字串中的特殊字元
>>> hellos = repr（hello ）
>>> print（hellos）
'hello， runoob\n'
```

- repr（） 的參數可以是 Python 的任何物件
- 輸出一個平方與立方的表

```
>>> for x in range(1, 11):
... print(repr(x). rjust(2), repr(x*x). rjust(3), end=' ')
... # 注意前一行 'end' 的使用
... print(repr(x*x*x). rjust(4))
...
1 1 1
2 4 8
3 9 27
4 16 64
5 25 125
6 36 216
7 49 343
8 64 512
9 81 729
10 100 1000

>>> for x in range(1, 11):
... print('{0:2d} {1:3d} {2:4d}'. format(x, x*x, x*x*x))
...
1 1 1
2 4 8
3 9 27
4 16 64
5 25 125
6 36 216
7 49 343
8 64 512
9 81 729
10 100 1000
```

- rjust（） ， 可以將字串靠右， 並在左邊填充空格
- 如 ljust（） 和 center（），並不會寫任何東西， 它們僅僅返回新的字串。
- zfill（）， 它會在數位的左邊填充 0

```
>>> '12'. zfill（5）
'00012'
>>> '-3.14'. zfill（7）
'-003.14'
>>> '3.14159265359'. zfill(5)
'3.14159265359'
```

- str.format（）

```
>>> print（'{}網址： “{}！”'. format（'菜鳥教程'， 'www.runoob.com'））
菜鳥教程網址： “www.runoob.com！”
```

- format（）

```
>>> print（'{0} 和 {1}'. format（'Google'， 'Runoob'））
Google 和 Runoob
>>> print（'{1} 和 {0}'. format（'Google'， 'Runoob'））
Runoob 和 Google
>>> print（'網站列表 {0}， {1}， 和 {other}。 '. format('Google', 'Runoob', other='Taobao'))
網站清單 Google， Runoob， 和 Taobao。
```

- **！a** （使用 **ascii（）**）， **！s** （使用 **str（）**） 和 **！r** （使用 **repr（）**） 可以用於在格式化某個值之前對其進行轉化

```
>>> import math
>>> print（'常量 PI 的值近似為： {}。 '. format(math. pi））
常量 PI 的值近似為： 3.141592653589793。
>>> print（『常量 PI 的值近似為： {！r}。 '. format(math. pi））
常量 PI 的值近似為： 3.141592653589793。
```

- 選項 **：** 和格式識別元可以跟著欄位名

```\
>>> table = {'Google': 1, 'Runoob': 2, 'Taobao': 3}
>>> for name， number in table. items():
... print('{0:10} ==> {1:10d}'. format(name, number))
...
Google ==> 1
Runoob ==> 2
Taobao ==> 3
```

- 傳入一個字典， 然後使用方括弧 **[]** 來存取key值

```
>>> table = {'Google': 1, 'Runoob': 2, 'Taobao': 3}
>>> print（'Runoob： {0[Runoob]:d}; Google: {0[Google]:d}; Taobao: {0[Taobao]:d}'. format(table))
Runoob: 2; Google: 1; Taobao: 3
```

- 通過在 table 變數前使用 ***\*** 來實現相同的功能

```
>>> table = {'Google': 1, 'Runoob': 2, 'Taobao': 3}
>>> print（'Runoob： {Runoob：d}; Google: {Google:d}; Taobao: {Taobao:d}'. format(**table))
Runoob: 2; Google: 1; Taobao: 3
```

### 舊式字串格式化

```
>>> import math
>>> print（『常量 PI 的值近似為：%5.3f。 ' % math. pi）
常量 PI 的值近似為：3.142。
```

- str.format（）

```
>>>"{} {}".format("hello", "world")    # 不設置指定位置， 按預設順序
'hello world'
 
>>> "{0} {1}".format("hello", "world")  # 設置指定位置
'hello world'
 
>>> "{1} {0} {1}".format("hello", "world")   # 設置指定位置
'world hello world'
>>> print("{:.2f}".format(3.1415926))
3.14
```

### 讀取鍵盤輸入

```
str = input（“請輸入：”）;
print （“你輸入的內容是： ”， str)
```

### 讀和寫檔

```
open(filename, mode)
```



| 模式 | 描述                                                         |
| ---- | ------------------------------------------------------------ |
| r    | 以唯讀方式打開檔。 檔的指標將會放在文件的開頭。 這是預設模式。 |
| rb   | 以二進位格式打開一個檔用於唯讀。 檔指標將會放在檔的開頭。    |
| r+   | 打開一個檔用於讀寫。 檔指標將會放在檔的開頭。                |
| rb+  | 以二進位格式打開一個檔用於讀寫。 檔指標將會放在檔的開頭。    |
| w    | 打開一個檔只用於寫入。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| wb   | 以二進位格式打開一個檔只用於寫入。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| w+   | 打開一個檔用於讀寫。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| wb+  | 以二進位格式打開一個檔用於讀寫。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| a    | 打開一個文件用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 也就是說，新的內容將會被寫入到已有內容之後。 如果該檔案不存在，創建新檔進行寫入。 |
| ab   | 以二進位格式打開一個檔用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 也就是說，新的內容將會被寫入到已有內容之後。 如果該檔案不存在，創建新檔進行寫入。 |
| a+   | 打開一個檔用於讀寫。 如果該檔已存在，檔指標將會放在文件的結尾。 檔打開時會是追加模式。 如果該檔不存在，創建新檔用於讀寫。 |
| ab+  | 以二進位格式打開一個檔用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 如果該檔不存在，創建新檔用於讀寫。 |



| 模式       | r    | r+   | w    | w+   | a    | a+   |
| ---------- | ---- | ---- | ---- | ---- | ---- | ---- |
| 讀         | +    | +    |      | +    |      | +    |
| 寫         |      | +    | +    | +    | +    | +    |
| 創建       |      |      | +    | +    | +    | +    |
| 覆蓋       |      |      | +    | +    |      |      |
| 指標在開始 | +    | +    | +    | +    |      |      |
| 指標在結尾 |      |      |      |      | +    | +    |

ex:

```
# 打開一個檔
f = open（“/tmp/foo.txt”， “w” ）

f.write（ “Python 是一個非常好的語言。 \n是的，的確非常好！！ \n“ ）

# 關閉打開的檔案
f.close()
$ cat /tmp/foo.txt
#output:
Python 是一个非常好的語言。
是的，的確非常好!!
```

- f.readline()

```
#！/usr/bin/python3

# 打開一個檔
f = open（“/tmp/foo.txt”， “r” )

str = f.readline()
print( str）

# 關閉打開的檔案
f.close()
#output:
Python 是一個非常好的語言。
```

- f.readlines()

```
# 打開一個檔
f = open（“/tmp/foo.txt”， “r” )

str = f.readlines()
print （str）

# 關閉打開的檔案
f.close()
#output:
['Python 是一个非常好的語言。\n','是的，的確非常好!!\n']
```

其他想法:

```
# 打開一個檔
f = open（“/tmp/foo.txt”， “r” )

for line in f:
print(line, end= ''）

# 關閉打開的檔案
f.close()
#output:
Python 是一个非常好的語言。
是的，的確非常好!!
```

- f.write()

```
#！/usr/bin/python3

# 打開一個檔
f = open（“/tmp/foo.txt”， “w” ）

num = f.write（ “Python 是一個非常好的語言。 \n是的，的確非常好！！ \n“ ）
print（num）
# 關閉打開的檔案
f.close()
#output:
29
```

- 不是字串(f.write())

```
# 打開一個檔
f = open（“/tmp/foo1.txt”， “w ")

value = ('www.runoob.com', 14)
s = str（value）
f.write（s）

# 關閉打開的檔
f.close()
# 打開 foo1.txt
$ cat /tmp/foo1.txt 
('www.runoob.com', 14)
```

### f.tell()

- 傳回檔案物件目前所處的位置， 它是從文件開頭開始算起的位元組數

### f.seek()

- 改變文件指標當前的位置， 可以使用 f.seek（offset， from_what） 函數

from_what 的值， 如果是 0 表示開頭， 如果是 1 表示目前位置， 2 表示文件的結尾，例如：

1. seek（x，0） ： 從起始位置即檔首行首字元開始移動 x 個字元
2. seek（x，1） ： 表示從當前位置往後移動x個字元
3. seek（-x，2）：表示從文件的結尾往前移動x個字元

- from_what 值為預設為0，即文件開頭。

```
>>> f = open（'/tmp/foo.txt'， 'rb+'）
>>> f.write（ b'0123456789abcdef'）
16
>>> f.seek（5 ） # 移至檔案的第六個字節
5
>>> f.read（1）
b'5'
>>> f.seek（-3， 2） # 移動到文件的倒數第三位元組
13
>>> f.read（1）
b 'd'
```

### f.close()

```
>>> f.close（）
>>> f.read（）
Traceback （most recent call last）：
File “<stdin>”， line 1， in ？
ValueError: I/O operation on closed file
#當你處理完一個檔后， 調用 f.close（） 來關閉檔並釋放系統的資源，如果嘗試再調用該檔，則會拋出異常。
```

- 當處理一個檔案物件時， 使用 with 關鍵字是非常好的方式。 在結束後， 它會幫你正確的關閉檔。

```
>>> with open('/tmp/foo.txt', 'r') as f:
... read_data = f.read（）
>>> f.closed
True
```

### pickle 模組



- **file：** 類文件物件，有read（）和readline（）介面。

```
pickle.dump(obj, file, [,protocol])
x = pickle.load(file)

import pickle

# 使用pickle模組將數據物件保存到檔
data1 = { 'a': [1, 2.0, 3, 4+6j],
'b': ('string', u'Unicode string'),
'c' : None}

selfref_list = [1, 2, 3]
selfref_list. append(selfref_list)

output = open('data.pkl', 'wb')

# Pickle dictionary using protocol 0.
pickle. dump(data1, output)

# Pickle the list using the highest protocol available.
pickle. dump(selfref_list, output, -1)

output. close()

import pprint， pickle

#使用pickle模块从文件中重构python对象
pkl_file = open('data.pkl', 'rb')

data1 = pickle. load(pkl_file)
pprint. pprint(data1)

data2 = pickle. load(pkl_file)
pprint. pprint(data2)

pkl_file. close()
```

# File（檔）

參數說明：

1. file： 必需，文件路徑（相對或者絕對路徑）。
2. mode： 可選，文件打開模式
3. buffering： 設置緩衝
4. encoding： 一般使用utf8
5. errors： 報錯級別
6. newline： 區分換行符
7. closefd： 傳入的file參數類型
8. opener： 設定自定義開啟器，開啟器的返回值必須是一個打開的檔描述符。

mode 參數

| 模式 | 描述                                                         |
| ---- | ------------------------------------------------------------ |
| t    | 文字模式 （預設）。                                          |
| x    | 寫模式，新建一個檔，如果該檔已存在則會報錯。                 |
| b    | 二進位模式。                                                 |
| +    | 打開一個檔進行更新（可讀可寫）。                             |
| U    | 通用換行模式（**Python 3 不支援**）。                        |
| r    | 以唯讀方式打開檔。 檔的指標將會放在文件的開頭。 這是預設模式。 |
| rb   | 以二進位格式打開一個檔用於唯讀。 檔指標將會放在檔的開頭。 這是預設模式。 一般用於非文本檔如圖片等。 |
| r+   | 打開一個檔用於讀寫。 檔指標將會放在檔的開頭。                |
| rb+  | 以二進位格式打開一個檔用於讀寫。 檔指標將會放在檔的開頭。 一般用於非文本檔如圖片等。 |
| w    | 打開一個檔只用於寫入。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| wb   | 以二進位格式打開一個檔只用於寫入。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 一般用於非文本檔如圖片等。 |
| w+   | 打開一個檔用於讀寫。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 |
| wb+  | 以二進位格式打開一個檔用於讀寫。 如果該檔已存在則打開檔，並從開頭開始編輯，即原有內容會被刪除。 如果該檔不存在，創建新檔。 一般用於非文本檔如圖片等。 |
| a    | 打開一個文件用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 也就是說，新的內容將會被寫入到已有內容之後。 如果該檔案不存在，創建新檔進行寫入。 |
| ab   | 以二進位格式打開一個檔用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 也就是說，新的內容將會被寫入到已有內容之後。 如果該檔案不存在，創建新檔進行寫入。 |
| a+   | 打開一個檔用於讀寫。 如果該檔已存在，檔指標將會放在文件的結尾。 檔打開時會是追加模式。 如果該檔不存在，創建新檔用於讀寫。 |
| ab+  | 以二進位格式打開一個檔用於追加。 如果該檔已存在，檔指標將會放在文件的結尾。 如果該檔不存在，創建新檔用於讀寫。 |

### file 物件

| 方法                         | 描述                                                         |
| ---------------------------- | ------------------------------------------------------------ |
| file.close()                 | 關閉檔案。 關閉後檔不能再進行讀寫操作。                      |
| file.flush()                 | 刷新文件內部緩衝，直接把內部緩衝區的數據立刻寫入檔， 而不是被動的等待輸出緩衝區寫入。 |
| file.fileno()                | 返回一個整型的檔描述符（file descriptor FD 整型）， 可以用在如os模組的read方法等一些底層操作上。 |
| file.isatty()                | 如果文件連接到一個終端設備返回 True，否則返回 False。        |
| file.next()                  | Python 3 中的 File 物件不支援 next（） 方法。返回檔下一行。  |
| file.read([size])            | 從文件讀取指定的位元組數，如果未給定或為負則讀取所有。       |
| file.readline([size])        | 讀取整行，包括 “\n” 字元。                                   |
| file.readlines([sizeint\])   | 讀取所有行並返回清單，若給定sizeint>0，返回總和大約為sizeint位元組的行， 實際讀取值可能比 sizeint 較大， 因為需要填充緩衝區。 |
| file.seek(offset[, whence\]) | 移動檔案讀取指標到指定位置                                   |
| file.tell()                  | 返回檔案當前位置。                                           |
| file.truncate([size\])       | 從檔的首行首字元開始截斷，截斷檔為size 個字元，無size表示從當前位置截斷; 截斷之後後面的所有字元被刪除，其中 windows 系統下的換行代表2個字元大小。 |
| file.write(str)              | 將字串寫入檔，返回的是寫入的字元長度。                       |
| file.writelines(sequence)    | 向檔寫入一個序列字串清單，如果需要換行則要自己加入每行的換行符。 |

# 錯誤和異常

### 語法錯誤

```
>>> while True print('Hello world')
  File "<stdin>", line 1, in ?
    while True print('Hello world')
                   ^
SyntaxError: invalid syntax
```

### 異常

```
>>> 10 * (1/0)             # 0 不能作為除數，觸發異常
Traceback (most recent call last):
  File "<stdin>", line 1, in ?
ZeroDivisionError: division by zero
>>> 4 + spam*3             # spam 未定義，觸發異常
Traceback (most recent call last):
  File "<stdin>", line 1, in ?
NameError: name 'spam' is not defined
>>> '2' + 2               # int 不能與 str 相加，觸發異常
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: can only concatenate str (not "int") to str
```

### 異常處理

- try/except

```

while True:
    try: # 執行代碼
        x = int(input(“請輸入一個數字： ”))
        break
    except ValueError: # 發生異常時執行的代碼
        print(“您輸入的不是數字，請再次嘗試輸入！”)
```

- 一个except子句可以同时处理多个异常

```
except (RuntimeError, TypeError, NameError):
    pass
```

- 你可以使用這種方法列印一個錯誤信息，然後再次把異常拋出

```
import sys

try:
    f = open('myfile.txt')
    s = f.readline()
    i = int(s.strip())
except OSError as err:
    print("OS error: {0}".format(err))
except ValueError:
    print("Could not convert data to an integer.")
except:
    print("Unexpected error:", sys.exc_info()[0])
    raise
```

### +else

- else 子句將在 try 子句沒有發生任何異常的時候執行

```
# try 語句中判斷檔是否可以打開
for arg in sys.argv[1:]:
    try:
        f = open(arg, 'r')
    except IOError:
        print('cannot open', arg)
    else:
        print(arg, 'has', len(f.readlines()), 'lines')
        f.close()
```

- 使用 else 子句比把所有的語句都放在 try 子句裡面要好，這樣可以避免一些意想不到，而 except 又無法捕獲的異常。

### try-finally(try+except+else+finally)

```
try: # 執行代碼
    runoob()
except AssertionError as error: # 發生異常時執行的代碼
    print(error)
else: # 沒有異常時執行的代碼
    try:
        with open('file.log') as file:
            read_data = file.read()
    except FileNotFoundError as fnf_error:
        print(fnf_error)
finally: # 不管有沒異常時執行的代碼
    print('這句話，無論異常是否發生都會執行。 ')
```

### 拋出異常

```
x = 10
if x > 5: # 如果 x 大於 5 就觸發異常
    raise Exception('x 不能大於 5。x 的值為: {}'.format(x))
#output:
Traceback (most recent call last):
  File "test.py", line 3, in <module>
    raise Exception('x 不能大於 5。x 的值為: {}'.format(x))
Exception: x 不能大於 5。x 的值為: 10
```

- raise 唯一的一個參數指定了要被拋出的異常。 
- 那麼一個簡單的 raise 語句就可以再次把它拋出

```
>>> try:
        raise NameError('HiThere')  # 模拟一个异常。
    except NameError:
        print('An exception flew by!')
        raise
   
An exception flew by!
Traceback (most recent call last):
  File "<stdin>", line 2, in ?
NameError: HiThere
```

### 使用者自定義異常

```
>>> class MyError(Exception):
        def __init__(self, value):
            self.value = value
        def __str__(self):
            return repr(self.value)
   
>>> try:
        raise MyError(2*2)
    except MyError as e:
        print('My exception occurred, value:', e.value)
   
My exception occurred, value: 4
>>> raise MyError('oops!')
Traceback (most recent call last):
  File "<stdin>", line 1, in ?
__main__.MyError: 'oops!'
```

### 定義清理行為

```
>>> try:
...     raise KeyboardInterrupt
... finally:
...     print('Goodbye, world!')
...
Goodbye, world!
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
KeyboardInterrupt
```

### 預定義的清理行為

```
#當執行完畢后，檔會保持打開狀態，並沒有被關閉
for line in open("myfile.txt"):
    print(line, end="")
#在處理過程中出問題了，檔 f 總是會關閉
with open("myfile.txt") as f:
    for line in f:
        print(line, end="")
```

# 物件導向

1. **類（Class）：** 用來描述具有相同的屬性和方法的物件的集合。 它定義了該集合中每個物件所共有的屬性和方法。 對像是類的實例。
2. **方法：**類中定義的函數。
3. **類變數：**類變數在整個實例化的物件中是公用的。 類變數定義在類中且在函數體之外。 類變數通常不作為實例變數使用。
4. **數據成員：**類變數或者實例變數用於處理類及其實例對象的相關的數據。
5. **方法重寫：**如果從父類繼承的方法不能滿足子類的需求，可以對其進行改寫，這個過程叫方法的覆蓋（override），也稱為方法的重寫。
6. **局部變數：**定義在方法中的變數，只作用於當前實例的類。
7. **實例變數：**在類的聲明中，屬性是用變數來表示的，這種變數就稱為實例變數，實例變數就是一個用 self 修飾的變數。
8. **繼承：**即一個派生類（derived class）繼承基類（base class）的字段和方法。 繼承也允許把一個派生類的對象作為一個基類物件對待。
9. **實例化：**創建一個類的實例，類的具體物件。
10. **對象：**通過類定義的數據結構實例。 物件包括兩個數據成員（類變數和實例變數）和方法。

```
#!/usr/bin/python3
 
class MyClass:
    """一個簡單的類實例"""
    i = 12345
    def f(self):
        return 'hello world'
 
# 實例化類
x = MyClass()
 
# 存取類別的屬性和方法
print("MyClass 類的屬性 i 為：", x.i)
print("MyClass 類的方法 f 輸出為：", x.f())
#output:
MyClass 類的屬性 i 為： 12345
MyClass 類的方法 f 輸出為：hello world
```

- __ init ___() (用x = MyClass()可以被調用)

```
class Complex:
    def __init__(self, realpart, imagpart):
        self.r = realpart
        self.i = imagpart
x = Complex(3.0, -4.5)
print(x.r, x.i)   # 输出结果：3.0 -4.5
```

- self:必須有一個額外的第一個參數名稱，叫self

```
...............................................
class Test:
    def prt(self):
        print(self)
        print(self.__class__)
 
t = Test()
t.prt()
#output:
<__main__.Test instance at 0x100771878>
__main__.Test

class Test:
    def prt(runoob):
        print(runoob)
        print(runoob.__class__)
 
t = Test()
t.prt()
#output:
<__main__.Test instance at 0x100771878>
__main__.Test
```

### 類的方法(def)

```
#類定義
class people:
    #定義基本屬性
    name = ''
    age = 0
    #定義私有屬性，私有屬性在類外部無法直接進行訪問
    __weight = 0
    #定義構造方法
    def __init__(self,n,a,w):
        self.name = n
        self.age = a
        self.__weight = w
    def speak(self):
        print("%s 說： 我 %d 歲。" %(self.name,self.age))
 
# 實例化類
p = people('runoob',10,30)
p.speak()
#output:
 runoob 說： 我 10 歲。
```

### 多重繼承

```
class people:
    
    name = ''
    age = 0
    #定義私有屬性，私有屬性在類外部無法直接進行訪問
    __weight = 0
    def __init__(self,n,a,w):
        self.name = n
        self.age = a
        self.__weight = w
    def speak(self):
        print("%s 說: 我 %d 歲。" %(self.name,self.age))
 
#單繼承範例
class student(people):
    grade = ''
    def __init__(self,n,a,w,g):
        #用父類構函
        people.__init__(self,n,a,w)
        self.grade = g
    #覆寫父類的方法
    def speak(self):
        print("%s 說: 我 %d 歲了，我在讀 %d 年級"%(self.name,self.age,self.grade))
 
#另一个類，多重繼承之前的準備
class speaker():
    topic = ''
    name = ''
    def __init__(self,n,t):
        self.name = n
        self.topic = t
    def speak(self):
        print("我叫 %s，我是一个演說家，我演講的主題是 %s"%(self.name,self.topic))
 
#多重繼承
class sample(speaker,student):
    a =''
    def __init__(self,n,a,w,g,t):
        student.__init__(self,n,a,w,g)
        speaker.__init__(self,n,t)
 
test = sample("Tim",25,80,4,"Python")
test.speak()   #方法相同，默認用的是在括號中参數位置排前父類的方法
#output:
我叫 Tim，我是一个演說家，我演講的主題是 python
```

### 方法覆寫(Override)

```
#!/usr/bin/python3
 
class Parent:        # 定義父類
   def myMethod(self):
      print ('調用父類方法')
 
class Child(Parent): # 定義子類
   def myMethod(self):
      print ('調用子類方法')
 
c = Child()          # 子類實例
c.myMethod()         # 子類調用覆寫方法
super(Child,c).myMethod() #用子類對象調用父類已被覆蓋的方法
#output:
調用子類方法
調用父類方法
```

### 類屬性與方法

- _private_attrs:該屬性為私有，不能在類的外部被使用或直接訪問。在類內部的方法中使用時 self. _private_attrs。

```
class JustCounter:
    __secretCount = 0  # 私有變量
    publicCount = 0    # 公開變量
 
    def count(self):
        self.__secretCount += 1
        self.publicCount += 1
        print (self.__secretCount)
 
counter = JustCounter()
counter.count()
counter.count()
print (counter.publicCount)
print (counter.__secretCount)  # 報錯，實例不能訪問私有變量
#output:
Traceback (most recent call last):
  File "test.py", line 16, in <module>
    print (counter.__secretCount)  # 报错，实例不能访问私有变量
AttributeError: 'JustCounter' object has no attribute '__secretCount'
```

類的專有方法：

```
__init__ : 構造函數，在生成對象時調用
__del__ : 析構函數，釋放對象時使用
__repr__ : 打印，轉換
__setitem__ : 按照索引賦值
__getitem__: 按照索引獲取值
__len__: 獲得長度
__cmp__: 比較運算
__call__: 函數調用
__add__: 加
__sub__: 減
__mul__: 乘
__truediv__: 除
__mod__: 求餘
__pow__: 次方
```

### 運算子多載

```
class Vector:
   def __init__(self, a, b):
      self.a = a
      self.b = b
 
   def __str__(self):
      return 'Vector (%d, %d)' % (self.a, self.b)
   
   def __add__(self,other):
      return Vector(self.a + other.a, self.b + other.b)
 
v1 = Vector(2,10)
v2 = Vector(5,-2)
print (v1 + v2)
#output:
Vector(7,8)
```

# 命名空間和作用域

```
# var1 是全局名稱
var1 = 5
def some_func():
 
    # var2 是局部名稱
    var2 = 6
    def some_inner_func():
 
        # var3 是內嵌的局部名稱
        var3 = 7
```

### 全局变量和局部变量

```
#!/usr/bin/python3
 
total = 0 # 這是一個全局變量
# 可寫函數說明
def sum( arg1, arg2 ):
    #返回2個參數的和."
    total = arg1 + arg2 # total在這裡是局部變量.
    print ("函數內是局部變量 : ", total)
    return total
 
#調用sum函數
sum( 10, 20 )
print ("函數外是全局變量 : ", total)
#output:
函數內是局部變量 :  30
函數外是全局變量 :  0
```

### global 和 nonlocal关键字

- global

```
num = 1
def fun1():
    global num  # 需要使用 global 關鍵字聲明
    print(num) 
    num = 123
    print(num)
fun1()
print(num)
#output:
1
123
123
```

- nonlocal

```
def outer():
    num = 10
    def inner():
        nonlocal num   # nonlocal關鍵字聲明
        num = 100
        print(num)
    inner()
    print(num)
outer()
#output:
100
100
```

- 因為 test 函數中的 a 使用的是局部，未定義，無法修改

```
a = 10
def test():
    a = a + 1
    print(a)
test()

way1:
a = 10
def test(a):
    a = a + 1
    print(a)
test(a)
way2:
a = 10
def test():
    global a
    a = a + 1
    print(a)
test()
```

# 標準函式庫(Standard Library)

```
>>> import os
>>> os.getcwd()      # 返回當前的工作目錄
'C:\\Python34'
>>> os.chdir('/server/accesslogs')   # 修改當前的工作目錄
>>> os.system('mkdir today')   # 執行系統命令 mkdir 
0
>>> dir(os)
<returns a list of all module functions>
>>> help(os)
<returns an extensive manual page created from the module's docstrings>
```

## 文件萬用字元

```
>>> import glob
>>> glob.glob('*.py')
['primes.py', 'random.py', 'quote.py']
```

### 命令行參數

```
>>> import sys
>>> print(sys.argv)
['demo.py', 'one', 'two', 'three']
```

### 錯誤輸出重導向和程序終止

```\
>>> sys.stderr.write('Warning, log file not found starting a new one\n')
Warning, log file not found starting a new one
```

### 字符串正則匹配

```
>>> import re
>>> re.findall(r'\bf[a-z]*', 'which foot or hand fell fastest')
['foot', 'fell', 'fastest']
>>> re.sub(r'(\b[a-z]+) \1', r'\1', 'cat in the the hat')
'cat in the hat'
```

### 數學

```
>>> import math
>>> math.cos(math.pi / 4)
0.70710678118654757
>>> math.log(1024, 2)
10.0
>>> import random
>>> random.choice(['apple', 'pear', 'banana'])
'apple'
>>> random.random()    # random float
0.17970987693706186
>>> random.randrange(6)    # random integer chosen from range(6)
4
>>> random.sample(range(100), 10)   # 1-100選10數字
[30, 83, 16, 4, 8, 81, 41, 50, 18, 33]
```

### 上網

```
>>> from urllib.request import urlopen
>>> for line in urlopen('http://tycho.usno.navy.mil/cgi-bin/timer.pl'):
...     line = line.decode('utf-8')  # Decoding the binary data to text.
...     if 'EST' in line or 'EDT' in line:  # look for Eastern Time
...         print(line)

<BR>Nov. 25, 09:43:32 PM EST

>>> import smtplib
>>> server = smtplib.SMTP('localhost')
>>> server.sendmail('soothsayer@example.org', 'jcaesar@example.org',
... """To: jcaesar@example.org
... From: soothsayer@example.org
...
... Beware the Ides of March.
... """)
>>> server.quit()
```

### 日期和時間

```
>>> # dates are easily constructed and formatted
>>> from datetime import date
>>> now = date.today()
>>> now
datetime.date(2003, 12, 2)
>>> now.strftime("%m-%d-%y. %d %b %Y is a %A on the %d day of %B.")
'12-02-03. 02 Dec 2003 is a Tuesday on the 02 day of December.'

>>> # dates support calendar arithmetic
>>> birthday = date(1964, 7, 31)
>>> age = now - birthday
>>> age.days
14368
```

### 資料壓縮

```
>>> import zlib
>>> s = b'witch which has which witches wrist watch'
>>> len(s)
41
>>> t = zlib.compress(s)
>>> len(t)
37
>>> zlib.decompress(t)
b'witch which has which witches wrist watch'
>>> zlib.crc32(s)
226805979
```

### 性能評估

```
>>> from timeit import Timer
>>> Timer('t=a; a=b; b=t', 'a=1; b=2').timeit()
0.57535828626024577
>>> Timer('a,b = b,a', 'a=1; b=2').timeit()
0.54962537085770791
```

### 測試模組

ex1:

```
def average(values):
    """Computes the arithmetic mean of a list of numbers.

    >>> print(average([20, 30, 70]))
    40.0
    """
    return sum(values) / len(values)

import doctest
doctest.testmod()   # 自動驗證嵌入測試
```

ex2:

```
import unittest

class TestStatisticalFunctions(unittest.TestCase):

    def test_average(self):
        self.assertEqual(average([20, 30, 70]), 40.0)
        self.assertEqual(round(average([1, 5, 7]), 1), 4.3)
        self.assertRaises(ZeroDivisionError, average, [])
        self.assertRaises(TypeError, average, 20, 30, 70)

unittest.main() # Calling from the command line invokes all tests
```

