Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=["apple","banana","grapes")
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
>>> a=["apple","banana","grapes"]
>>> a.index("grapes")
2
>>> a.copy()
['apple', 'banana', 'grapes']
>>> b=a.copy()
>>> b
['apple', 'banana', 'grapes']
>>> a.count("apple")
1
>>> len(a)
3
>>> d="apple"
>>> len(d)
5
>>> e=["apple"]
>>> len(e)
1
