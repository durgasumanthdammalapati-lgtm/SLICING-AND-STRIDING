Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#SLICING

a["codegnan"]
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a["codegnan"]
NameError: name 'a' is not defined
a="codegnan"
a[0:3]
'cod'
a[0:4]
'code'
a[4;8]
SyntaxError: invalid syntax
a[4:8]
'gnan'
a[:4]
'code'
a[4:]
'gnan'
a="work until you succeed"
a=[5:9]
SyntaxError: invalid syntax
a[5:9]
'unti'
a[5:10]
'until'
a[11:14]
'you'
a[0:4]
'work'
a[15:22]
'succeed'

#NEGATIVE SLICING

a="karimnagar is a royal city"
a[-26:-16]
'karimnagar'
a[-10:-5]
'royal'
a[-4:0]
''
a[-4;-0]
SyntaxError: invalid syntax
a[-4:-0]
''
a[-4:]
'city'
a[-12:-11]
'a'
a[-15:-13]
'is'
a[-11:-10]
' '
a="vizag is a city of destiny"
a[-6:]
'estiny'
a[-7]
'd'
a[-7:]
'destiny'
a[-12:-16]
''
a[-15:-11]
'city'
a[-26:-21]
'vizag'
a[-20:-18]
'is'
a[-10:-8]
'of'
a-[-17:-16]
SyntaxError: invalid syntax
a[-17:-16]
'a'

#STRIDING

a="Data science"
c[::]
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    c[::]
NameError: name 'c' is not defined
a[::]
'Data science'
a[::5]
'Dsc'
a[5:11:1]
'scienc'
a[5:12;1]
SyntaxError: invalid syntax
a[5:12:1]
'science'
a[5:12:2]
'sine'
a[5:12:3]
'see'
a[5:12:4]
'sn'

b="cloud computing"
b[::5]
'c u'
a[::4]
'D e'
b[::4]
'cdmi'
b[::8]
'cm'
b[2:]
'oud computing'
b[:9]
'cloud com'
b[3:11]
'ud compu'
b[::2]
'codcmuig'
>>> a[::6]
'Dc'
>>> b[::6]
'cci'
>>> 
>>> #WITH POSITIONING
>>> 
>>> c="machine learning"
>>> c[1:9:3]
'ai '
>>> [1;9:2]
SyntaxError: invalid syntax
>>> [1:9:2]
SyntaxError: invalid syntax
>>> c[1:9:2]
'ahn '
>>> c[3:14:2]
'hn eri'
>>> c[5:15:4]
'nei'
>>> c[2:12:3]
'cnlr'
>>> c[0:10:1]
'machine le'
>>> c[4:16:4]
'iln'
>>> 
>>> 
>>> #NEGATIVE
>>> 
>>> d="python course"
>>> d[-1:-10:2]
''
>>> d[-1:-10:-2]
'ero o'
>>> d[-3:-13:-4]
'r t'
>>> d[-5:-11:-3]
'on'
>>> 
>>> #do's and dont's
>>> 
>>> #in striding
>>> 
>>> #HIGHEST TO LOWEST NUMBERING IN POSITIVE STRIDING IS NOT POSSIBLE
>>> #LOWEST TO HIGHEST NUMBERING ON NEGATIVE STRIDING IS NOT POSSIBLE
