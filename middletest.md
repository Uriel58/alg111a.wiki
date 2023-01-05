https://www.runoob.com/python3/python3-tutorial.html

https://kh-coding.blogspot.com/p/python-46.html?fbclid=IwAR1fGIL7Xvs4P8sINxyhm9aSjmW5EKUW415yJNiVPAfWWIdlCykCGd7IJew

寫到函數或陣列

使用python3

python(python2有些問題所以不用)

輸出hello world

```
#!/usr/bin/python3
 
print("Hello, World!")
```

輸出你好，世界(並有中文支援)

```
#!/usr/bin/python
# -*- coding: UTF-8 -*-

print ("你好，世界")
```



```
$ python               # 啟動互動式編程
$ python test.py       # 執行test.py
$ chmod +x test.py     # 腳本文件添加可執行權限
$ ./test.py
```

# 語法

可以同一行顯示多條語句，用;分開

```
print ( 'hello' ); print ( 'runoob' ); 
```

output:

hello
runoob 

```
語句中包含[], {} 或() 括號就不需要使用多行連接符
ex:days = [ 'Monday' , 'Tuesday' , 'Wednesday' , 'Thursday' , 'Friday' ]
單行註釋採用#開頭
'''
這是多行註釋，使用單引號。
這是多行註釋，使用單引號。
這是多行註釋，使用單引號。
'''

"""
這是多行註釋，使用雙引號。
這是多行註釋，使用雙引號。
這是多行註釋，使用雙引號。
"""
```

Python 保留字符

| and      | exec    | not    |
| -------- | ------- | ------ |
| assert   | finally | or     |
| break    | for     | pass   |
| class    | from    | print  |
| continue | global  | raise  |
| def      | if      | return |
| del      | import  | try    |
| elif     | in      | while  |
| else     | is      | with   |
| except   | lambda  | yield  |

test.py(if else):

1. if
2. elif
3. else

```
if True :
    print ( "Answer" )
if False :
    print ( "True" )
else :
    print ( "Answer" )
    # 沒有嚴格縮進，在執行時會報錯
  print ( "False" )
```

上面代表格是很重要，print ( "False" )需對齊(tab)



```
import sys ; x = 'runoob' ; sys . stdout . write ( x + '\n' ) 
#output:
runoob
```



```
\n實現換行
#!/usr/bin/python
# -*- coding: UTF-8 -*-

x = "a"
y = "b"
# 換行輸出
print x
print y

print '---------'
# 不換行輸出
print x ,
print y ,

# 不換行輸出
print x , y

input ( "按下enter 鍵退出，其他任意鍵顯示...\n" )
#可以輸入
```



# 變量

設定變量

```
counter = 100 # 赋值整型变量
miles = 1000.0 # 浮点型
name = "John" # 字符串

print (counter)
print (miles)
print (name)
a = b = c = 1
a , b , c = 1 , 2 , “約翰” 
```

1. Numbers（數字）
   * 不可變數據
2. String（字符串）
   * 不可變數據
3. List（列表）
   * 不可變數據
4. Tuple（元組）
   * 可變數據
5. Set（集合）
   * 可變數據
6. Dictionary（字典）
   * 可變數據

### Number

1. int
2. float
3. bool
4. complex

```
#type()用來查詢變數所指的物件類型
>>> a, b, c, d = 20, 5.5, True, 4+3j
>>> print(type(a), type(b), type(c), type(d))
<class 'int'> <class 'float'> <class 'bool'> <class 'complex'>

>>> issubclass(bool, int) 
True
>>> True==1
True
>>> False==0
True
>>> True+1
2
>>> False+1
1
>>> 1 is True
False
>>> 0 is False
False
var1 = 1
# 刪除
del var1[,var2[,var3[....,varN]]]
del var_a, var_b
>>> 5 + 4 # 加法
9
>>> 4.3 - 2 # 減法
2.3
>>> 3 * 7 # 乘法
21
>>> 2 / 4 # 除法，得到一個浮點數
0.5
>>> 2 / 4 # 除法，得到一個整數
0
>>> 17 % 3 # 取餘
2
>>> 2 ** 5 # 次方
32
```



| 函數                  | 描述                                                         |
| --------------------- | ------------------------------------------------------------ |
| int(x [,base])        | 將x轉換為一個整數                                            |
| float(x)              | 將x轉換到一個浮點數                                          |
| complex(real [,imag]) | 創建一個複數 ，real -- int, long, float或字符串； imag -- int, long, float； |
| str(x)                | 將物件 x 轉換為字串                                          |
| repr(x)               | 將物件 x 轉換為表示式字串                                    |
| eval(str)             | 用來計算在字串中的有效Python表達式，並返回一個物件           |
| tuple(s)              | 將序列 s 轉換為一個元組                                      |
| list(s)               | 將序列 s 轉換為一個清單                                      |
| set(s)                | 轉換為可變集合                                               |
| dict(d)               | 創建一個字典。 d 必須是一個 （key， value）元組序列。        |
| frozenset(s)          | 轉換為不可變集合                                             |
| chr(x)                | 將一個整數轉換為一個字元                                     |
| ord(x)                | 將一個字元轉換為它的整數值                                   |
| hex(x)                | 將一個整數轉換為一個十六進位字串                             |
| oct(x)                | 將一個整數轉換為一個八進位字串                               |



### String

[0]代表第一個字元

```
str = 'Runoob'

print (str ） # 輸出字串
print （str[0：-1]） # 輸出第一個到倒數第二個的所有字元
print （str[0]） # 輸出字串第一個字元
print （str[2：5]） # 輸出從第三個開始到第五個的字元
print （str[2：]） # 輸出從第三個開始的后的所有字元
print （str * 2） # 輸出字串兩次，也可以寫成 print （2 * str）
print （ str + “TEST”） # 連接字串

# \ 轉義特殊字元，可以在字串前面添加一個 r，表示原始字串串
>>> print（'Ru\noob'）
Ru
oob
>>> print（r 'Ru\noob')
Ru\noob

var1 = 'Hello World! ' 
print （“已更新字串 ： ”， var1[： 6] + 'Runoob!')
#output
Hello Runoob!
```

- 轉義字元(用反斜杠 \轉義字元)

| 轉義字元      | 描述                                                         | 實例                                                         |
| ------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| \（在行尾時） | 續行符                                                       | >>> print("line1 \ <br /> ... line2 \ <br /> ... line3") <br />line1 line2 line3 |
| \\            | 反斜杠符號                                                   | >>> print("\\")<br /> \                                      |
| \'            | 單引號                                                       | `>>> print('\'') <br />'`                                    |
| \"            | 雙引號                                                       | `>>> print("\"") <br />"                                     |
| \a            | 響鈴                                                         | >>> print("\a")<br />執行後電腦有響聲。                      |
| \b            | 退格（Backspace）                                            | >>> print("Hello \b World!") <br />Hello World!              |
| \000          | 空                                                           | >>> print("\000")<br /><br /> >>>                            |
| \n            | 換行                                                         | >>> print("\n") <br /><br /><br /> >>>                       |
| \v            | 縱向製表符                                                   | >>> print("Hello \v World!") <br />Hello        <br />               World! <br />>>> |
| \t            | 橫向製表符                                                   | >>> print("Hello \t World!") <br />Hello                World! <br />>>> |
| \r            | 回車，將 **\r** 後面的內容移到字串開頭，並逐一替換開頭部分的字元，直至將 **\r** 後面的內容完全替換完成。 | >>> print("Hello\rWorld!") <br />World! <br />>>> print('google runoob taobao\r123456') <br />123456 runoob taobao |
| \f            | 換頁                                                         | >>> print("Hello \f World!") <br />Hello       <br />              World!<br /> >>> |
| \yyy          | 八進位數，y 代表 0~7 的字元，例如：\012 代表換行。           | >>>print("\110\145\154\154\157\40\127\157\162\154\144\41") <br />Hello World! |
| \xyy          | 十六進位數，以 \x 開頭，y 代表的字元，例如：\x0a 代表換行    | >>> print("\x48\x65\x6c\x6c\x6f\x20\x57\x6f\x72\x6c\x64\x21")<br /> Hello World! |
| \other        | 其它的字元以普通格式輸出                                     |                                                              |

- 字串運算符( a 值為字串 「Hello」，b 變數值為 「Python」)

| 操作符 | 描述                                                         | 實例                            |
| ------ | ------------------------------------------------------------ | ------------------------------- |
| +      | 字串連接                                                     | a + b 輸出結果： HelloPython    |
| *      | 重複輸出字串                                                 | a*2 輸出結果：HelloHello        |
| []     | 通過索引獲取字串中字元                                       | a[1] 輸出結果 **e**             |
| [ : ]  | 截取字串中的一部分，遵循左閉右開原則，str[0：2] 是不包含第 3 個字符的。 | a[1：4] 輸出結果 **ell**        |
| in     | 成員運算子 - 如果字串中包含給定的字元返回 True               | **'H' in a** 輸出結果 True      |
| not in | 成員運算子 - 如果字串中不包含給定的字元返回 True             | **'M' not in a** 輸出結果 True  |
| r/R    | 原始字串 - 原始字串：所有的字串都是直接按照字面的意思來使用，沒有轉義特殊或不能列印的字元。 原始字串除在字串的第一個引號前加上字母 **r**（可以大小寫）以外，與普通字串有著幾乎完全相同的語法。 | `print( r'\n' ) print( R'\n' )` |
| %      | 格式字串                                                     | 請看下一節內容。                |



```
print （“我叫 %s 今年 %d 歲！ % （'小明'， 10))
output:
我叫 小明 今年 10 歲!
```



- 字串格式化符號

| 符號 | 描述                                 |
| ---- | ------------------------------------ |
| %c   | 格式化字元及其ASCII碼                |
| %s   | 格式化字串                           |
| %d   | 格式化整數                           |
| %u   | 格式化無符號整型                     |
| %o   | 格式化無符號八進位數                 |
| %x   | 格式化無符號十六進位數               |
| %X   | 格式化無符號十六進位數（大寫）       |
| %f   | 格式化浮點數位，可指定小數點后的精度 |
| %e   | 用科學計數法格式化浮點數             |
| %E   | 作用同%e，用科學計數法格式化浮點數   |
| %g   | %f和%e的簡寫                         |
| %G   | %f 和 %E 的簡寫                      |
| %p   | 用十六進位數格式化變數的位址         |

- 格式化符號輔助指令

| 符號  | 功能                                                         |
| ----- | ------------------------------------------------------------ |
| *     | 定義寬度或者小數點精度                                       |
| -     | 用做左對齊                                                   |
| +     | 在正數前面顯示加號（ + ）                                    |
| <sp>  | 在正數前面顯示空格                                           |
| #     | 在八進位數前面顯示零（'0'），在十六進位前面顯示'0x'或者'0X'（取決於用的是'x'還是'X'） |
| 0     | 顯示的數位前面填充『0』而不是預設的空格                      |
| %     | '%%'輸出一個單一的'%'                                        |
| (var) | 映射變數（字典參數）                                         |
| m.n.  | m 是顯示的最小總寬度，n 是小數點后的位數（如果可用的話）     |

str.format()..............................................

- f-string

```
>>> name = 'Runoob'
>>> 'Hello %s' % name
'Hello Runoob'

>>> name = 'Runoob'
>>> f'Hello {name}' # 替換變數
'Hello Runoob'
> >> f'{1+2}' # 使用表達式
'3'

>>> w = { 'name'： 'Runoob'， 'url'： 'www.runoob.com'}
>>> f'{w[ "name"]}: {w["url"]}'
'Runoob: www.runoob.com'

>>> x = 1
>>> print（f'{x+1}'） # Python 3.6
2

>>> x = 1
>>> print（f'{x+1=}' ) # Python 3.8
x+1=2
```

- **在Python3中，所有的字串都是Unicode字串。**

##### 字串內建函數

| 序號 | 方法                                            | 描述                                                         |
| ---- | ----------------------------------------------- | ------------------------------------------------------------ |
| 1    | capitalize（)                                   | 將字串的第一個字元轉換為大寫                                 |
| 2    | center(width, fillchar)                         | 返回一個指定的寬度 width 居中的字串，fillchar 為填充的字元，預設為空格。 |
| 3    | count(str, beg= 0,end=len(string))              | 返回 str 在 string 裡面出現的次數，如果 beg 或者 end 指定則返回指定範圍內 str 出現的次數 |
| 4    | bytes.decode(encoding="utf-8", errors="strict") | Python3 中沒有 decode 方法，但我們可以使用 bytes 物件的 decode（） 方法來解碼給定的 bytes 對象，這個 bytes 物件可以由 str.encode（） 來編碼返回。 |
| 5    | encode(encoding='UTF-8',errors='strict')        | 以 encoding 指定的編碼格式編碼字串，如果出錯預設報一個ValueError 的異常，除非 errors 指定的是'ignore'或者'replace' |
| 6    | endswith（suffix， beg=0， end=len（string））  | 檢查字串是否以 suffix 結束，如果 beg 或者 end 指定則檢查指定的範圍內是否以 suffix 結束，如果是，返回 True，否則返回 False。 |
| 7    | expandtabs(tabsize=8)                           | 把字串 string 中的 tab 符號轉為空白，tab 符號預設的空白數是 8 。 |
| 8    | find(str, beg=0, end=len(string))               | 檢測 str 是否包含在字串中，如果指定範圍 beg 和 end ，則檢查是否包含在指定範圍內，如果包含返回開始的索引值，否則返回-1 |
| 9    | index(str, beg=0, end=len(string))              | 跟find（）方法一樣，只不過如果str不在字串中會報一個異常。    |
| 10   | isalnum()                                       | 如果字串至少有一個字元並且所有字元都是字母或數位則返 回 True，否則返回 False |
| 11   | isalpha()                                       | 如果字串至少有一個字元並且所有字元都是字母或中文字則返回 True， 否則返回 False |
| 12   | isdigit()                                       | 如果字串只包含數位則返回 True 否則返回 False..               |
| 13   | islower()                                       | 如果字串中包含至少一個區分大小寫的字元，並且所有這些（區分大小寫的）字元都是小寫，則返回 True，否則返回 False |
| 14   | isnumeric()                                     | 如果字串中只包含數位字元，則返回 True，否則返回 False        |
| 15   | isspace()                                       | 如果字串中只包含空白，則返回 True，否則返回 False.           |
| 16   | istitle()                                       | 如果字串是標題化的（見 title（））則返回 True，否則返回 False |
| 17   | isupper()                                       | 如果字串中包含至少一個區分大小寫的字元，並且所有這些（區分大小寫的）字元都是大寫，則返回 True，否則返回 False |
| 18   | join(seq)                                       | 以指定字串作為分隔符，將 seq 中所有的元素（的字串表示）合併為一個新的字串 |
| 19   | len(string)                                     | 返回字串長度                                                 |
| 20   | ljust(width[, fillchar\])                       | 返回一個原字串左對齊，並使用 fillchar 填充至長度 width 的新字串，fillchar 預設為空格。 |
| 21   | lower()                                         | 轉換字串中所有大寫字元為小寫.                                |
| 22   | lstrip()                                        | 截掉字串左邊的空格或指定字元。                               |
| 23   | maketrans()                                     | 創建字元映射的轉換表，對於接受兩個參數的最簡單的調用方式，第一個參數是字串，表示需要轉換的字元，第二個參數也是字串表示轉換的目標。 |
| 24   | max(str)                                        | 返回字串 str 中最大的字母。                                  |
| 25   | min(str)                                        | 返回字串 str 中最小的字母。                                  |
| 26   | replace(old, new [, max])                       | 把 將字串中的 old 替換成 new，如果 max 指定，則替換不超過 max 次。 |
| 27   | rfind(str, beg=0,end=len(string))               | 類似於 find（）函數，不過是從右邊開始查找.                   |
| 28   | rindex( str, beg=0, end=len(string))            | 類似於 index（），不過是從右邊開始.                          |
| 29   | rjust(width,[, fillchar\])                      | 返回一個原字串右對齊，並使用fillchar（預設空格）填充至長度 width 的新字串 |
| 30   | rstrip()                                        | 刪除字串末尾的空格或指定字元。                               |
| 31   | split(str="", num=string.count(str))            | 以 str 為分隔符截取字串，如果 num 有指定值，則僅截取 num+1 個子字串 |
| 32   | splitlines([keepends\])                         | 按照行（'\r'， '\r\n'， \n'）分隔，返回一個包含各行作為元素的清單，如果參數 keepends 為 False，不包含換行符，如果為 True，則保留換行符。 |
| 33   | startswith(substr, beg=0,end=len(string))       | 檢查字串是否是以指定子字串 substr 開頭，是則返回 True，否則返回 False。 如果beg和 end 指定值，則在指定範圍內檢查。 |
| 34   | strip([chars\])                                 | 在字串上執行 lstrip（）和 rstrip（）                         |
| 35   | swapcase()                                      | 將字串中大寫轉換為小寫，小寫轉換為大寫                       |
| 36   | title()                                         | 返回「標題化」的字串，就是說所有單詞都是以大寫開始，其餘字母均為小寫（見 istitle（）） |
| 37   | translate(table, deletechars="")                | 根據 table 給出的表（包含 256 個字元）轉換 string 的字元， 要過濾掉的字元放到 deletechars 參數中 |
| 38   | upper()                                         | 轉換字串中的小寫字母為大寫                                   |
| 39   | zfill (width)                                   | 返回長度為 width 的字串，原字串右對齊，前面填充0             |
| 40   | isdecimal()                                     | 檢查字串是否只包含十進位字元，如果是返回 true，否則返回 false。 |



### List

- 索引值以 **0** 為開始值，**-1** 為從末尾的開始位置。

```
# 加號 + 是清單連接運算子，星號 * 是重複操作
list = [ 'abcd', 786 , 2.23 , 'runoob', 70.2 ]
tinylist = [123, ' runoob']

print （list） # 輸出完整列表
print （list[0]） # 輸出清單第一個元素
print （ list[1：3]） # 從第二個開始輸出到第三個元素
print （ list[2：]） # 輸出從第三個元素開始的所有元素
print （tinylist * 2 ） # 輸出兩次清單
print （list + tinylist） # 連接清單

>>> a = [1, 2, 3, 4, 5, 6 ]
>>> a[0] = 9 #a[0]是矩陣的第一個值
>>> a [2:5] = [13, 14, 15]
>>> a
[9， 2， 13， 14 ， 15， 6]
>>> a[2：5 ] = [] # 將對應的元素值設置為 []
>>> a
[9， 2, 6]

>>> tup = (1, 2, 3, 4, 5, 6 ）
>>> print（tup[0]）
1
```

ex:

```
del list[2] # 刪除list第三的值
#更新
list = ['Google', 'Runoob ', 1997, 2000] 

print  (" 第三個元素為 ： “， list[2]） 
list[ 2] = 2001 
print （“更新後的第三個元素為 ： ” , list[2]) 

list1 = [' Google', 'Runoob', 'Taobao' ]  
list1. append('Baidu') 
print  (" 更新後的清單 ： “， list1)
#output:
第三個元素為 :  1997
更新後的第三個元素為 :  2001
更新後的列表 :  ['Google', 'Runoob', 'Taobao', 'Baidu']
```

##### 清單截取與拼接

L=['Google', 'Runoob', ' Taobao']

| Python 表達式 | 結果                 | 描述                                                |
| ------------- | -------------------- | --------------------------------------------------- |
| L[2]          | 'Taobao'             | 讀取第三個元素                                      |
| L[-2]         | 'Runoob'             | 從右側開始讀取倒數第二個元素： count from the right |
| L[1:]         | ['Runoob', 'Taobao'] | 輸出從第二個元素開始后的所有元素                    |



```
>>>squares = [1, 4, 9, 16, 25]  
>>> squares += [36， 49， 64， 81， 100] 
>>> squares 
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
```

- 比較(需要引入operator模組的 eq)

````
import operator

a = [1， 2]
b = [2, 3]
c = [2 , 3]
print("operator.eq(a,b): ", operator. eq(a,b))
print("operator.eq(c,b): ", operator. eq(c,b))
#output
operator.eq(a,b):  False
operator.eq(c,b):  True
````

- 其函數

| 函數        | 說明               |
| ----------- | ------------------ |
| len（list） | 列表元素個數       |
| max（list） | 返回清單元素最大值 |
| min（list） | 返回清單元素最小值 |
| list（seq） | 將元組轉換為清單   |

- 其方法

| 函數                                   | 方法                                                         |
| -------------------------------------- | ------------------------------------------------------------ |
| list.append（obj）                     | 在清單末尾添加新的物件                                       |
| list.count（obj）                      | 統計某個元素在清單中出現的次數                               |
| list.extend（seq）                     | 在清單末尾一次性追加另一個序列中的多個值（用新清單擴展原來的清單） |
| list.index（obj）                      | 從清單中找出某個值第一個匹配項的索引位置                     |
| list.insert（index， obj）             | 將物件插入清單                                               |
| list.pop（[index=-1\]）                | 移除清單中的一個元素（默認最後一個元素），並且返回該元素的值 |
| list.remove（obj）                     | 移除清單中某個值的第一個匹配項                               |
| list.reverse（）                       | 反向清單中元素                                               |
| list.sort（ key=None， reverse=False） | 對原清單進行排序                                             |
| list.clear（）                         | 清空清單                                                     |
| list.copy（）                          | 複製清單                                                     |

- 清單腳本操作符

| Python 表達式                         | 結果                         | 描述                 |
| ------------------------------------- | ---------------------------- | -------------------- |
| len([1, 2, 3])                        | 3                            | 長度                 |
| [1, 2, 3] + [4, 5, 6]                 | [1, 2, 3, 4, 5, 6]           | 組合                 |
| ['Hi!'] * 4                           | ['Hi!', 'Hi!', 'Hi!', 'Hi!'] | 重複                 |
| 3 in [1, 2, 3]                        | True                         | 元素是否存在於清單中 |
| for x in [1, 2, 3]: print(x, end=" ") | 1 2 3                        | 反覆運算             |



### tuple(元組)

```
>>> tup1 = ('Google', 'Runoob', 1997, 2000)
>>> tup2 = (1, 2, 3, 4, 5 )
>>> tup3 = "a", "b", "c", "d"   #  不需要括号也可以
>>> type(tup3)
<class 'tuple'>
# 創新元組
tup1 = ()
#比較
>>> tup1 = (50)
>>> type(tup1)     # 不加逗号，类型为整型
<class 'int'>

>>> tup1 = (50,)
>>> type(tup1)     # 加上逗号，类型为元组
<class 'tuple'>

#和list的使用差不多
tup1 = ('Google', 'Runoob', 1997, 2000)
tup2 = (1, 2, 3, 4, 5, 6, 7 )
 
print ("tup1[0]: ", tup1[0])
print ("tup2[1:5]: ", tup2[1:5])
#output:
tup1[0]:  Google
tup2[1:5]:  (2, 3, 4, 5)

#錯誤示範ex:tup1[0] = 100

tup1 = (12, 34.56)
tup2 = ('abc', 'xyz')
tup3 = tup1 + tup2
print (tup3)
#output:
(12, 34.56, 'abc', 'xyz')
#刪除元組(只能刪除整個元組)
tup = ('Google', 'Runoob', 1997, 2000)
 
print (tup)
del tup
print ("刪除後的元组 tup : ")
print (tup)
#output(輸出會異常):
刪除後的元组 tup : 
Traceback (most recent call last):
  File "test.py", line 8, in <module>
    print (tup)
NameError: name 'tup' is not defined
```




| 函數              | 描述                         |
| ----------------- | ---------------------------- |
| len（tuple）      | 計算元組元素個數。           |
| max（tuple）      | 返回元組中元素最大值。       |
| min（tuple）      | 返回元組中元素最小值。       |
| tuple（iterable） | 將可反覆運算系列轉換為元組。 |

- 元組是不可變的

```
>>> tup = ('r', 'u', 'n', 'o', 'o', 'b'）
>>> tup[0] = 'g' # 不支援修改元素
Traceback （most recent call last）：
File “<stdin>”， line 1， in <module>
TypeError： 'tuple' object does not support item assignment
>>> id（tup） # 查看記憶體位址
4440687904
> >> tup = （1，2，3）
>>> id（tup）
4441088800 # 記憶體位址不一樣了
```



### Dictionary(字典)

```
# 使用大括號 {} 來創建空字典
dict = {}

# 列印字典
print（ emptyDict）

# 查看字典的數量
print（“Length：”， len （emptyDict））

# 查看類型
print（type (emptyDict))
#output
{}
Length: 0
<class 'dict'>
..........................................................
dict['one'] = “1 - 菜鳥教程”
dict[2] = “2 - 菜鳥工具”

tinydict = {'name': 'runoob','code':1, 'site' : 'www.runoob.com'}

print (dict['one' ]） # 輸出鍵為 'one' 的值
print （dict[2] ） # 輸出鍵為 2 的值
print （tinydict） # 輸出完整的字典
print （ tinydict. keys（）） # 輸出所有key
print （tinydict. values（）） # 輸出所有值
output:
1 - 菜鳥教程
2 - 菜鳥工具
#只輸出print （tinydict）print （ tinydict. keys（））print （tinydict. values（）） 
#print (dict['one' ]）print （dict[2] ）沒有搜索到
{'name': 'runoob', 'code': 1, 'site': 'www.runoob.com'}
dict_keys(['name', 'code', 'site'])
dict_values(['runoob', 1, 'www.runoob.com'])

tinydict = {'Name': 'Runoob' , 'Age': 7, 'Class':  'First'} 
print  ("tinydict['Name']: ", tinydict['Name'])  
print  ( "tinydict['Age']: ", tinydict['Age'])
#output
tinydict['Name']:  Runoob
tinydict['Age']:  7
#字典裡沒有的鍵存取資料，會輸出錯誤如下
tinydict = {'Name': 'Runoob' , 'Age': 7, 'Class':  'First'} 
print  ("tinydict['Alice']: ", tinydict['Alice'])
#output
Traceback (most recent call last):
  File "test.py", line 5, in <module>
    print ("tinydict['Alice']: ", tinydict['Alice'])
KeyError: 'Alice'

tinydict = {'Name': 'Runoob' , 'Age': 7, 'Class':  'First'} 
tinydict['Age'] =  8 # 更新 
Age tinydict['School'] = “菜鳥教程” # 添加資訊 
print （“ tinydict['Age']: ", tinydict['Age'])  
print  ("tinydict['School']: ", tinydict[ 'School'])
#output:
tinydict['Age']:  8
tinydict['School']:  菜鳥教程

# 刪除字典元素(和tuple狀況)
tinydict = {'Name': 'Runoob' , 'Age': 7, 'Class':  'First'} 
del  tinydict['Name' ] # 刪除鍵 
'Name' tinydict. clear（） # 清空字典
del tinydict # 刪除字典
print  ("tinydict['Age']: ", tinydict[ 'Age'])  
print  ("tinydict[ 'School']: ", tinydict['School'])
#output:
Traceback (most recent call last):
  File "/runoob-test/test.py", line 9, in <module>
    print ("tinydict['Age']: ", tinydict['Age'])
NameError: name 'tinydict' is not defined
```



| 函數             | 描述                                               |
| ---------------- | -------------------------------------------------- |
| len（dict）      | 計算字典元素個數，即鍵的總數。                     |
| str（dict）      | 輸出字典，可以列印的字串表示。                     |
| type（variable） | 返回輸入的變數類型，如果變數是字典就返回字典類型。 |



| 序號                                  | 函數及描述                                                   |
| ------------------------------------- | ------------------------------------------------------------ |
| dict.clear（）                        | 刪除字典內所有元素                                           |
| dict.copy（）                         | 返回一個字典的淺複製                                         |
| dict.fromkeys（）                     | 創建一個新字典，以序列seq中元素做字典的鍵，val為字典所有鍵對應的初始值 |
| dict.get（key， default=None）        | 返回指定鍵的值，如果鍵不在字典中返回 default 設置的預設值    |
| key in dict                           | 如果鍵在字典dict里返回true，否則返回false                    |
| dict.items（）                        | 以清單返回一個視圖物件                                       |
| dict.keys（）                         | 返回一個視圖物件                                             |
| dict.setdefault（key， default=None） | 和get（）類似， 但如果鍵不存在於字典中，將會添加鍵並將值設為default |
| dict.update（dict2）                  | 把字典dict2的鍵/值對更新到dict里                             |
| dict.values（）                       | 返回一個視圖物件                                             |
| pop（key[，default\]）                | 刪除字典 key（鍵）所對應的值，返回被刪除的值。               |
| popitem（）                           | 返回並刪除字典中的最後一對鍵和值。                           |

### 



# 數據類型轉換

- 隱式類型轉換 - 自動完成
- 顯式類型轉換 - 需要使用類型函數來轉換

1. 隱式

```
num_int = 123
num_flo = 1.23

num_new = num_int + num_flo

print("datatype of num_int:",type(num_int))
print ("datatype of num_flo:",type(num_flo))

print("Value of num_new:",num_new)
print("datatype of num_new:" ,type(num_new))
#output:
num_int 數據類型為: <class 'int'>
num_flo 數據類型為: <class 'float'>
num_new: 值為: 124.23
num_new 數據類型為: <class 'float'>
```

- str不能直接+int，要進行轉換

2. 顯式

```
#int()
x = int（1） # x 輸出結果為 1
y = int（2.8） # y 輸出結果為 2
z = int（“3”） # z 輸出結果為 3
#float()
x = float（1） # x 輸出結果為 1.0
y = float（2.8） # y 輸出結果為 2.8
z = float（“3”） # z 輸出結果為 3.0
w = float（“4.2”） # w 輸出結果為 4.2
#str()
x = str（“s1”） # x 輸出結果為 's1'
y = str（2） # y 輸出結果為 '2'
z = str（3.0） # z 輸出結果為 '3.0'
```



| 函數                  | 描述                                                         |
| --------------------- | ------------------------------------------------------------ |
| int(x [,base])        | 將x轉換為一個整數                                            |
| float(x)              | 將x轉換到一個浮點數                                          |
| complex(real [,imag]) | 創建一個複數， real -- int, long, float或字符串； imag -- int, long, float； |
| str(x)                | 將物件 x 轉換為字串                                          |
| repr(x)               | 將物件 x 轉換為表示式字串                                    |
| eval(str)             | 用來計算在字串中的有效Python表達式，並返回一個物件           |
| tuple(s)              | 將序列 s 轉換為一個元組                                      |
| list(s)               | 將序列 s 轉換為一個清單                                      |
| set(s)                | 轉換為可變集合                                               |
| dict(d)               | 創建一個字典。 d 必須是一個 （key， value）元組序列。        |
| frozenset(s)          | 轉換為不可變集合                                             |
| chr(x)                | 將一個整數轉換為一個字元                                     |
| ord(x)                | 將一個字元轉換為它的整數值                                   |
| hex(x)                | 將一個整數轉換為一個十六進位字串                             |
| oct(x)                | 將一個整數轉換為一個八進位字串                               |

### Set（集合）

1. 添加元素

```
s.add( x )
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> thisset. add（“Facebook”）
>>> print（thisset）
{'Taobao', 'Facebook', 'Google', 'Runoob'}
```

2. 添加元素(且參數可以是清單，元組，字典等)

```
s.update( x ) #x 可以有多個，用逗號分開
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> thisset. update（{1，3}）
>>> print (thisset)
{1, 3, 'Google', 'Taobao'， 'Runoob'}
>>> thisset. update([1,4],[5,6 ]）
>>> print（thisset）
{1 , 3, 4, 5, 6, 'Google', 'Taobao', 'Runoob'}
>>>
```

3. 移除元素(如果元素不存在，則會發生錯誤)

```
s.remove( x )
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> thisset. remove（“Taobao”）
>>> print（thisset）
{'Google'， 'Runoob'}
>>> thisset. remove（“Facebook”） # 不存在會發生錯誤
Traceback （most recent call last）：
File “<stdin>”， line 1， in <module>
KeyError: 'Facebook'
>>>
```

4. 移除元素(如果元素不存在，不會發生錯誤)

```
s.discard( x )
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> thisset. discard（“Facebook”） # 不存在不會發生錯誤
>>> print（ thisset)
{'Taobao', 'Google', 'Runoob'}
```

5. 設置隨機刪除集合中的一個元素

```
s.pop()
thisset = set(("Google", "Runoob", "Taobao", "Facebook" ))
x = thisset. pop()
print(x)
```

6. 計算集合元素個數

```
len(s)
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> len（thisset）
3
```

7. 清空集合

```
s.clear()
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> thisset. clear（）
>>> print（thisset）
set()
```

8. 判斷元素是否在集合中存在

```
x in s
>>> thisset = set(("Google", "Runoob", "Taobao"))
>>> “Runoob” in thisset
True
>>> “Facebook” in thisset
False
```

ex:

```
sites = {'Google', 'Taobao', 'Runoob' , 'Facebook', 'Zhihu', 'Baidu'}

print （sites） # 輸出集合，重複的元素被自動去掉

# 成員測試
if 'Runoob' in sites ：
print（'Runoob 在集合中'）
else ：
print（ 'Runoob 不在集合中'）


# set可以進行集合運算
a = set（ 'abracadabra')
b = set('alacazam')

print（a）

print（a - b） # a 和 b 的差集

print（a | b） # a 和 b 的並集

print（a & b） # a 和 b 的交集

print（a ^ b） # a 和 b 中不同時存在的元素

```

##### 集合內置方法

| 方法                          | 描述                                                         |
| ----------------------------- | ------------------------------------------------------------ |
| add()                         | 為集合添加元素                                               |
| clear()                       | 拿掉集合中的所有元素                                         |
| copy()                        | 拷貝一個集合                                                 |
| difference()                  | 返回多個集合的差集                                           |
| difference_update()           | 拿掉集合中的元素，該元素在指定的集合也存在。                 |
| discard()                     | 刪除集合中指定的元素                                         |
| intersection()                | 返回集合的交集                                               |
| intersection_update()         | 返回集合的交集。                                             |
| isdisjoint()                  | 判斷兩個集合是否包含相同的元素，如果沒有返回 True，否則返回 False。 |
| issubset()                    | 判斷指定集合是否為該方法參數集合的子集。                     |
| issuperset()                  | 判斷該方法的參數集合是否為指定集合的子集                     |
| pop()                         | 隨機移除元素                                                 |
| remove()                      | 拿掉指定元素                                                 |
| symmetric_difference()        | 返回兩個集合中不重複的元素集合。                             |
| symmetric_difference_update() | 拿掉目前集合中在另外一個指定集合相同的元素，並將另外一個指定集合中不同的元素插入到當前集合中。 |
| union()                       | 返回兩個集合的並集                                           |
| update()                      | 給集合添加元素                                               |



# 推導式

- 從一個數據序列構建另一個新的數據序列的結構體

1. 清單（list）推導式
2. 字典（dict）推導式
3. 集合（set）推導式
4. 元組（tuple）推導式

### 清單([])

```
#過濾掉長度小於或等於3的字串清單，並將剩下的轉換成大寫字母

>>> names = ['Bob','Tom','alice','Jerry','Wendy' ，'Smith']
>>> new_names = [name. upper()for name in names if len(name)> 3]
>>> print（new_names）
['ALICE' , 'JERRY', 'WENDY', 'SMITH']

#計算 30 以內可以被 3 整除的整數
>>> multiples = [i for i in range(30) if i % 3 == 0 ]
>>> print（multiples）
[0， 3, 6, 9, 12, 15, 18 , 21, 24, 27]
```

### 字典

```
listdemo = ['Google'，'Runoob'， 'Taobao']
# 將列表中各字串值為鍵，各字符串的長度為值， 組成鍵值對
>>> newdict = {key：len（key） for key in listdemo}
>>> newdict
{'Google'： 6， 'Runoob' : 6, 'Taobao': 6}

#提供三個數位，以三個數位為鍵，三個數位的平方為值來創建字典
...............................................................
>>> dic = {x: x**2 for x in (2, 4, 6) }
>>> dic
{2： 4， 4： 16， 6： 36}
>>> type（dic）
< class 'dict'>
```

### 元件推導式（產生器運算式）(())

```
>>> a = (x for x in range(1,10))
>>> a
<generator object <genexpr> at 0x7faf6ee20a50> # 傳回的是生成器物件

>>> tuple（a） # 使用 tuple（） 函數，可以直接將生成器物件轉換成元組
(1, 2, 3, 4, 5, 6, 7, 8, 9)
```



# 運算符

- 算術運算子 
- 比較（關係）
- 運算符 
- 賦值運算子 
- 邏輯運算子 
- 位運算元 
- 成員運算子 
- 身份運算子 
- 運算元優先順序

1. 算術運算子

| 運算子 | 描述                                          |
| ------ | --------------------------------------------- |
| +      | 加 - 兩個物件相加                             |
| -      | 減 - 得到負數或是一個數減去另一個數           |
| *      | 乘 - 兩個數相乘或是返回一個被重複若干次的字串 |
| /      | x 除以 y                                      |
| %      | 除法的餘數                                    |
| **     | x的y次方                                      |
| //     | 取整除 - 向下取接近商的整數                   |

2. 比較運算符

| 運算子 | 描述                                                         |
| ------ | ------------------------------------------------------------ |
| ==     | 等於 - 比較物件是否相等                                      |
| !=     | 不等於 - 比較兩個物件是否不相等                              |
| >      | 大於 - 返回x是否大於y                                        |
| <      | 小於 - 返回x是否小於y。 所有比較運算符返回1表示真，返回0表示假。 這分別與特殊的變數True和False等價。 注意，這些變數名的大寫。 |
| >=     | 大於等於 - 返回x是否大於等於y。                              |
| <=     | 小於等於 - 返回x是否小於等於y。                              |

3. 賦值運算符

| 運算子 | 描述                                                         | 實例                                                         |
| ------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| =      | 簡單的賦值運算子                                             | c = a + b 將 a + b 的運算結果賦值為 c                        |
| +=     | 加法賦值運算子                                               | c += a 等效於 c = c + a                                      |
| -=     | 減法賦值運算子                                               | c -= a 等效於 c = c - a                                      |
| *=     | 乘法賦值運算子                                               | c *= a 等效於 c = c * a                                      |
| /=     | 除法賦值運算子                                               | c /= a 等效於 c = c / a                                      |
| %=     | 取模賦值運算子                                               | c %= a 等效於 c = c % a                                      |
| **=    | 冪賦值運算子                                                 | c ** = a 等效於 c = c ** a                                   |
| //=    | 取整除賦值運算子                                             | c -= a 等效於 c = c = a                                      |
| :=     | 海象運算符，可在表達式內部為變數賦值。 **Python3.8 版本新增運算符**。 | ex:<br />if (n := len(a)) > 10: <br />    print(f"List is too long ({n} elements, expected <= 10)") |

4. 位運算符

| 運算子 | 描述                                                         | 實例                                                         |
| ------ | ------------------------------------------------------------ | ------------------------------------------------------------ |
| &      | 按位與運算符：參與運算的兩個值，如果兩個相應位都為1，則該位的結果為1，否則為0 | （a & b） 輸出結果 12 ，二進位解釋： 0000 1100               |
| \|     | 按位或運算符：只要對應的二個二進位有一個為1時，結果位就為1。 | （a \| b） 輸出結果 61 ，二進位解釋： 0011 1101              |
| ^      | 按位異或運算符：當兩對應的二進位相異時，結果為1              | （a ^ b） 輸出結果 49 ，二進位解釋： 0011 0001               |
| ~      | 按位取反運算符：對數據的每個二進位位取反，即把1變為0，把0變為1。 **~x** 類似於 **-x-1** | （~a ） 輸出結果 -61 ，二進位解釋： 1100 0011， 在一個有符號二進位數的補碼形式。 |
| <<     | 左移動運算符：運算數的各二進位全部左移若干位，由“<<”右邊的數指定移動的位數，高位丟棄，低位補0。 | a << 2 輸出結果 240 ，二進位解釋： 1111 0000                 |
| >>     | 右移動運算子：把“>>”左邊的運算數的各二進位全部右移若干位，“>>”右邊的數指定移動的位數 | a >> 2 輸出結果 15 ，二進位解釋： 0000 1111                  |

5. 邏輯運算符

| 運算子 | 邏輯表達式 | 描述                                                         |
| ------ | ---------- | ------------------------------------------------------------ |
| and    | x and y    | “與” - 如果 x 為 False，x and y 傳回 x 的值，否則返回 y 的計算值。 |
| or     | x or y     | “或” - 如果 x 是 True，它返回 x 的值，否則它返回 y 的計算值。 |
| not    | not x      | “非” - 如果 x 為 True，返回 False 。 如果 x 為 False，它返回 True。 |

6. 成員運算符

| 運算子 | 描述                                                    | 實例                                             |
| ------ | ------------------------------------------------------- | ------------------------------------------------ |
| in     | 如果在指定的序列中找到值返回 True，否則返回 False。     | x 在 y 序列中 ， 如果 x 在 y 序列中傳回 True。   |
| not in | 如果在指定的序列中沒有找到值返回 True，否則返回 False。 | x 不在 y 序列中 ， 如果 x 不在 y 序列中傳回 True |

7. 身份運算符

| 運算子 | 描述                                        | 實例                                                         |
| ------ | ------------------------------------------- | ------------------------------------------------------------ |
| is     | is 是判斷兩個標識元是不是引用自一個物件     | **x is y**， 類似 **id（x） == id（y）** ， 如果引用的是同一個物件則返回 True，否則返回 False |
| is not | is not 是判斷兩個標識碼是不是引用自不同物件 | **x is not y** ， 類似 **id（x） ！= id（y）**。 如果引用的不是同一個物件則返回結果 True，否則返回 False。 |

8. 運算符優先順序

| 運算子                                                       | 描述                               |
| ------------------------------------------------------------ | ---------------------------------- |
| `(expressions...)`,`[expressions...]`, , `{key: value...}``{expressions...}` | 圓括弧的表達式                     |
| `x[index]`, , , `x[index:index]``x(arguments...)``x.attribute` | 讀取，切片，調用，屬性引用         |
| await x                                                      | await 表達式                       |
| `**`                                                         | 乘方（指數）                       |
| `+x`, , `-x``~x`                                             | 正，負，按位非 NOT                 |
| `*`, , , , `@``/``//``%`                                     | 乘，矩陣乘，除，整除，取餘         |
| `+`, `-`                                                     | 加和減                             |
| `<<`, `>>`                                                   | 移位                               |
| `&`                                                          | 按位與 AND                         |
| `^`                                                          | 按位異或 XOR                       |
| `|`                                                          | 按位或 OR                          |
| `in,not in, is,is not, <, <=, >, >=, !=, ==`                 | 比較運算，包括成員檢測和標識號檢測 |
| `not x`                                                      | 邏輯非 NOT                         |
| `and`                                                        | 邏輯與 AND                         |
| `or`                                                         | 邏輯或 OR                          |
| `if -- else`                                                 | 條件表達式                         |
| `lambda`                                                     | lambda 表達式                      |
| `:=`                                                         | 賦值表達式                         |

如果你一定要使用<>這種比較運算符，可以使用以下的方式

```
>>> from __future__ import barry_as_FLUFL
>>> 1 <> 2
True
```

### 數學函數

| 函數            | 傳回值 （ 描述 ）                                            |
| --------------- | ------------------------------------------------------------ |
| abs(x)          | 返回數字的絕對值，如abs（-10） 返回 10                       |
| ceil(x)         | 返回數位的上入整數，如math.ceil（4.1） 返回 5                |
| cmp(x, y)       | 如果 x < y 傳回 -1， 如果 x == y 傳回 0， 如果 x > y 傳回 1。 **Python 3 已廢棄，使用 （x>y）-（x<y） 替換**。 |
| exp(x)          | 返回e的x次冪（ex），如math.exp（1） 返回2.718281828459045    |
| fabs(x)         | 返回數字的絕對值，如math.fabs（-10） 返回10.0                |
| floor(x)        | 返回數位的下舍整數，如math.floor（4.9）返回 4                |
| log(x)          | 如math.log（math.e）返回1.0，math.log（100，10）返回2.0      |
| log10(x)        | 返回以10為基數的x的對數，如math.log10（100）返回 2.0         |
| max(x1, x2,...) | 返回給定參數的最大值，參數可以為序列。                       |
| min(x1, x2,...) | 返回給定參數的最小值，參數可以為序列。                       |
| modf(x)         | 返回x的整數部分與小數部分，兩部分的數值符號與x相同，整數部分以浮點型表示。 |
| pow(x, y)       | x**y 運算后的值。                                            |
| round(x [,n])   | 返回浮點數 x 的四捨五入值，如給出 n 值，則代表捨入到小數點后的位數。**其實準確的說是保留值將保留到離上一位更近的一端。** |

### 隨機數函數

| 函數                               | 描述                                                         |
| ---------------------------------- | ------------------------------------------------------------ |
| choice(seq)                        | 從序列的元素中隨機挑選一個元素，比如random.choice（range（10）），從0到9中隨機挑選一個整數。 |
| randrange ([start,\] stop [,step]) | 從指定範圍內，按指定基數遞增的集合中獲取一個隨機數，基數預設值為 1 |
| random()                           | 隨機生成下一個實數，它在[0，1）範圍內。                      |
| seed([x\])                         | 改變隨機數生成器的種子seed。 如果你不瞭解其原理，你不必特別去設定seed，Python會幫你選擇seed。 |
| shuffle(lst)                       | 將序列的所有元素隨機排序                                     |
| uniform(x, y)                      | 隨機生成下一個實數，它在[x，y]範圍內。                       |

### 三角函數

| 函數                                                         | 描述                                                 |
| ------------------------------------------------------------ | ---------------------------------------------------- |
| acos(x)                                                      | 返回x的反餘弦弧度值。                                |
| asin(x)                                                      | 返回x的反正弦弧度值。                                |
| atan(x)                                                      | 返回x的反正切弧度值。                                |
| atan2(y, x)                                                  | 返回給定的 X 及 Y 座標值的反正切值。                 |
| cos(x)                                                       | 返回x的弧度的餘弦值。                                |
| [hypot(x, y)                                                 | 返回歐幾里德範數 sqrt（x*x + y*y）。                 |
| [sin(x)](https://www.runoob.com/python3/python3-func-number-sin.html) | 返回的x弧度的正弦值。                                |
| [tan(x)](https://www.runoob.com/python3/python3-func-number-tan.html) | 返回x弧度的正切值。                                  |
| [degrees(x)](https://www.runoob.com/python3/python3-func-number-degrees.html) | 將弧度轉換為角度，如degrees（math.pi/2） ， 返回90.0 |
| [radians(x)](https://www.runoob.com/python3/python3-func-number-radians.html) | 將角度轉換為弧度                                     |

### 數學常量

| 常量 | 描述                                 |
| ---- | ------------------------------------ |
| pi   | 數學常量 pi（圓周率，一般以π來表示） |
| e    | 數學常量 e，e即自然常數（自然常數）  |



