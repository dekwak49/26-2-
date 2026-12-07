# -*- coding: utf-8 -*-
# 전산물리학 실습 코드 통합본 (원본 16개)
# 원본의 코드와 주석을 보존하였으며, 기존 오류는 수정하지 않았습니다.
# 실행: python combined_practice.py --list
# 개별 실행: python combined_practice.py --run 1006.py
# 일부 실습은 별도 데이터 또는 모듈이 필요합니다.

import argparse
from pathlib import Path

SOURCES = {}

# ======================================================================
# 원본 파일: tesy0915.py
# ======================================================================
SOURCES['tesy0915.py'] = r'''# subway = 10
# subway = 20
# subway = 30

# subway = [10, 20, 30]
# print (subway)
# subway = ["유재석", "조세호", "박명수"]
# print (subway)

# print(subway.index("조세호"))
# subway.append("하하")
# print(subway)

# subway.insert(1,"정형돈")
# print(subway)


# cabinet = {3:"유재석", 100:"김태호"}
# print(cabinet[3])
# print(cabinet[100])

# print(cabinet.get(3))

# #print(cabinet[5])

# print("hi")

# cabinet = {"A-3":"유재석", "B-100":"김태호"}
# print(cabinet["A-3"])
# print(cabinet["B-100"])

# print(cabinet)
# cabinet["A-3"] = "김종국"
# cabinet["C-20"] = "조세호"
# print(cabinet)

# my_set = {1,2,3,3,3}
# print(my_set)

# java = {"유재석", "김태호", "양세형"}
# python = set(["유재석", "박명수"])

# print (java & python)
# print (java.intersection(python))

# print (java | python)
# print(java.union(python))

# print(java - python)
# print(java.difference(python))

# python.add("김태호")
# print (python)

# java.remove("김태호")
# print (java)

# # menu = {"커피", "우유", "주스"}
# # print(menu, type(menu))

# # # menu = list(menu)
# # # print(menu, type(menu))

# # # menu = tuple(menu)
# # # print(menu, type(menu))

# # # menu = set(menu)
# # # print(menu, type(menu))

# # #weather = input("오늘 날씨는 어때요?")

# # print("대기번호 :1")
# # print("대기번호 :2")
# # print("대기번호 :3")
# # print("대기번호 :4")

# # for waiting_no in [1, 2, 3, 4]:
# #   print("대기번호 : {0}".format(waiting_no))

# # for waiting_no in range(1,6):
# #    print("대기번호 : {0}".format(waiting_no))
# # starbucks = ["아이언맨", "토르", "아이엠 그루트"]
# # for customer in starbucks: 
# #    print("{0}, 커피가 준비되었습니다.".format(customer))

# # #while 손님 5번 불러서 안오면 커피를 버린다
# # customer = "토르"
# # index = 5
# # # while index >= 1:
# # #     print("{0}, 커피가 준비되었습니다. {1} 번 남았어요.".format(customer, index))
# # #     index -= 1
# # #     if index == 0:
# # #         print("커피는 폐기처분 되었습니다")

# # # # customer = "아이어맨"
# # # index = 1
# # # while True:
# # #     print("{0}, 커피가 준비 되었습니다. 호출 {1} 회".format(customer, index))
# # #     index += 1

# # customer = "토르"
# # person = "unknown"

# # while person !=customer : 
# #     print("{0}, 커피가 준비되었습니다".format(customer))
# #     person = input("이름이 어떻게 되세요?")
# def open_account():
#     print("새로운 계좌가 생성되었습니다")

# def deposit(balance,money):
#     print("입금이 완료되었습니다. 잔액은 {0} 원입니다.".format(balance + money))
#     return balance + money

# def withdraw(balance,money):
#     if balance >= money:
#        print("출금이 완료되었습니다. 잔액은 {0} 원입니다.".format(balance - money))
#        return balance - money
#     else:
#         print("출금이 완료되지 않았습니다. 잔액은 {0} 원입니다".format(balance))
#         return balance

# def withdraw_night(balance, money):
#     commission = 100
#     if balance >= money + commission:
#         print("출금이 완료되었습니다. 수수료 {0}원이며, 잔액은 {1} 원입니다".format(commission, balance - money - commission))
#         return commission, balance - money - commission
#     else:
#         print("출금이 완료되지 않았습니다. 잔액은 {0} 원입니다".format(balance))
#         return balance

# balance = 0
# balance = deposit(balance, 1000)
# balance = withdraw(balance, 500)
# balance = withdraw_night(balance, 500)
def profile(name, age, *language):
    print("이름 : {0}\t나이 : {1}\t".format(name, age), end=" ")
    for lang in language:
        print(lang, end=" ")
    print()

profile("유재석", 20, "python", "Java", "C", "C++", "C#", "Javascript")
profile("김태호", 25, "kotlin", "swift")


gun = 10

def checkpoint(soldiers):
    global gun
    gun = gun -soldiers
    print("[함수 내] 남은 총 : {0}".format(gun))

def checkpoint_ret(gun, soldiers):
    gun = gun - soldiers
    print("[함수 내] 남은 총: {0}".format(gun))
    return gun

print("전체 총 : {0}".format(gun))
gun = checkpoint_ret (gun, 2)
print("남은 총: {0}".format(gun))'''

# ======================================================================
# 원본 파일: 0917전산물리.py
# ======================================================================
SOURCES['0917전산물리.py'] = r'''# score_file = open("score.txt","w" ,encoding="utf8")
# print("수학 : 0" , file=score_file)
# print("영어 : 50" , file=score_file)
# score_file.close()

# score_file = open("score.txt", "a",encoding="utf8")
# score_file.write("과학 : 80")
# score_file.write("\n코딩 : 100")
# score_file.close()

# score_file = open("score.txt", "r", encoding="utf8")
# print(score_file.read())
# score_file.close()

# score_file = open("score.txt", "r", encoding="utf8")
# print(score_file.readline(), end="")
# print(score_file.readline(), end="")
# print(score_file.readline())
# print(score_file.readline())
# score_file.close()

# score_file = open("score.txt","r", encoding="utf8")
# while True:
#     line = score_file.readline()    
#     if not line:
#         break
#     print(line, end="")
# score_file.close()

# score_file = open("score.txt", "r", encoding="utf8")
# lines = score_file.readline()
# for line in lines:
#     print(line)
# score_file.close()


class Student:
    def __init__(self, name, age, location):
       self.name = name
       self.age = age
       self.lacation = location

    def __str__(self):
       return "Name: {0}, Age: {1}, Location: {2}".format(self.name, self.age, self.location)

class Classroom: 
   def __init__(self, *students_info):
       self.students = []
       for info in students_info:
           self.add_student(*info)

   def add_student(self, name, age, location):
         student = Student(name, age, location)
         self.students.append(student)

   def list_students(self):
       for student in self.students:
           print(student)

classroom1 = Classroom(('이상욱', 47, '서울'), ('홍길동', 16, '부산'), ('김철수', 15, '대구'))
classroom1.list_students()

classroom2 = Classroom(('박영희', 17, '인천'), ('최민수', 16, '광주'), ('이민호', 18, '대전'))
classroom2.list_students()'''

# ======================================================================
# 원본 파일: test 9.22.py
# ======================================================================
SOURCES['test 9.22.py'] = r'''# class Animal:
#     def __init__(self, name, sound):
#         self.name = name
#         self.sound = sound

#     def make_sound(self):
#         print("{0} makes a {1} sound" .format(self.name, self.sound))

# class Dog(Animal):
#     def __init__(self, name, sound, breed):
#         Animal.__init__(self, name, sound)

#         self.sound = sound
#         self.breed = breed

#     def info(self):
#         print("{0} is a {1} and it barks.".format(self.name, self.breed))

# class Cat(Animal):
#     def __init__(self, name, sound, color):
#         Animal.__init__(self, name, sound)
#         self.sound = sound
#         self.color = color

#     def info(self):
#         print(f"{self.name} is a {self.color} cat and it meows. ")

# dog = Dog("Buddy", "bark", "Golden Retriever")
# cat = Cat("Whiskers", "meow", "black")

# dog.make_sound()
# dog.info()

# cat.make_sound()
# cat.info()

# try:
#     print("나누기 전용 계산기입니다.")
#     num1 = int(input("첫번쨰 숫자를 입력하세요 : "))
#     num2 = int(input("두번쨰 숫자를 입력하세요 : "))
#     print("{0} / {1} = {2}".format(num1, num2, int(num1/num1)))
# except ValueError:
#     print("에러! 잘못된 값을 입력하였습니다.")
# except ZeroDivisionError as err:
#     print(err)
# except Exception as err:
#     print("알 수 없는 에러가 발생하였습니다.")
#     print(err)

#import theate_module
# theater_module.price(3)
# theater_module.price_morning(4)
# theater_module.price_sodier(5)

# # def price(people):
#     print("{0}명 가격은 {1}원 입니다.".format(people, people *10000))

# def price_morning(people):
#     print("{0}명 조조 할인 가격은 {1}원 입니다.".format(people, people * 6000))

# def price_soldier(people):
#     print("{0}명 군인 할인 가격은 {1}원 입니다.".format(people, people * 4000))

# import glob
# print(glob.glob("*.py"))

# import os
# print(os.getcwd())

# folder = "sample_dir"

# if os.path.exists(folder):
#     print("이미 존재하는 폴더입니다.")
#     os.rmdir(folder)
#     print(folder, "폴더를 삭제하였습니다.")
# else:
#     os.makedirs(folder)
#     print(folder, "폴더를 생성하였습니다.")
# print(os.listdir())

# import time
# print(time.localtime())
# print(time.strftime("%Y-%m-%d %H:%M:%S"))

# import datetime
# print("오늘 날짜는 ", datetime.date.today())
# today = datetime.date.today()
# td = datetime.timedelta(days=100)
# print("우리가 만난지 100일은", today + td)




# import matplotlib.pyplot as plt
# x=[1, 2, 3]
# y=[3, 1, 4]
# z=[3, 2, 3]
# plt.plot(x,y)
# plt.show()

# import numpy as np
# import matplotlib.pyplot as plt

# def func(x):
#     return np.sin(x)

# if __name__  == "__main__":
#     x = np.linspace(0, np.pi * 3)
#     plt.plot(x, func(x))
#     plt.grid(True)
#     plt.show()

import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return x

if __name__== "__main__":
    x = np.linspace(0,10)
    y = 3 * x + 2
    plt.plot(x,y)
    plt.grid(True)
    plt.show()


import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return x
if __name__== "__main__":
    x = np.linspace(0, 10)
    y = 3 * x + 2
    plt.plot(x,y)
    plt.grid(True)
    plt.show()

    
'''

# ======================================================================
# 원본 파일: 0929.py
# ======================================================================
SOURCES['0929.py'] = r'''
#  New-Item input.csv -ItemType File

# import os

# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import matplotlib.pyplot as plt

# x = []
# y = []

# with open("input.csv", "r") as f:
#     for line in f.readlines():
#         items = line.split(" ")
#         x.append(float(items[0]))
#         y.append(float(items[1]))

# if __name__ == "__main__":
#     plt.scatter(x, y)
#     plt.xlim(0, 1)
#     plt.ylim(-1.5, 1.5)
#     plt.grid(True)
#     plt.show()

 

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 5)
f = lambda x: np.cos(x)*np.cosh(x)-1
plt.plot(x, f(x))
plt.show()

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 5)
f = lambda x: np.cos(x)*np.cosh(x)-1
plt.plot(x, f(x))

plt.grid()
plt.xlabel('x')
plt.ylabel('f(x)')

plt.grid()
plt.xlabel('x')
plt.ylabel(f(x))
plt.title('Plot of cos(x)*cosh(x) -1')
plt.show()'''

# ======================================================================
# 원본 파일: 1001.py
# ======================================================================
SOURCES['1001.py'] = r'''# import os
# os.chdir(os.path.abspath(os.path.dirname(__file__)))

# import numpy as np
# import matplotlib.pyplot as plt

# data = np.loadtxt("hist.csv")
# n, bins, p = plt.hist(data, bins=40, color="k")
# plt.xlim(0, 12)
# plt.title("Energy Spectrum")
# plt.xlabel("Energy(keV)")
# plt.ylabel("Intensity #")
# plt.grid()
# plt.show()

# import matplotlib.pyplot as plt

# country = ['China', 'USA', 'Germany', 'India', 'Spain',
#            'UK', 'France', 'Brazil', 'Canada', 'Italy']

# power = [221.0, 96.4, 59.3, 35.0, 23.0, 21.7, 15.3, 14.5, 12.8, 10.0]

# plt.barh(country, power)

# plt.xlabel('Wind Power Capacity (GW)')
# plt.title('Wind Power Capacity by Country (2021)')

# plt.gca().invert_yaxis()

# plt.show()

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

size = 100000
df = pd.DataFrame({
    'x':np.random.normal(size=size),
    'y':np.random.normal(size=size)
})
df.head()

x = df['x']
y = df['y']

plt.hist2d(x, y, bins=(100, 100), cmap=plt.cm.jet)
plt.title('2D Histogram')

plt.show()
'''

# ======================================================================
# 원본 파일: 1006.py
# ======================================================================
SOURCES['1006.py'] = r'''# import numpy as np
# import matplotlib.pyplot as plt

# theta = np.linspace(0., np.pi*1, 100)

# f = lambda th: np.sin(th)*np.cos(th)
# plt.polar(theta, f(theta), c='k')
# plt.title('polar plot of sin(x)*cos(x)')
# plt.show()

# coefficients = np.polyfit(x, y, 2)


# y_fit = poly_eq(x)

# plt.scatter(x, y, label='Original Data', color='blue')
# plt.plot(x, y_fit, label='Fitted polynomial', color='red')

# plt.xlabel('x')
# plt.ylabel('y')
# plt.legend()
# plt.title(f'polynomial Fit (Degree: 2)\nEquation: {coefficients[0]:.2f}x^2 + {coefficients[1]:.2f})x + {coefficients[2]:.2f}')
# plt.grid(True)

# plt.show()
# 
#.append(_y)



import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x = []
y = []

with open("input.csv", "r") as f:
    for line in f.readlines():
        _x, _y = [float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)

# degs = [1, 2, 3, 4, 5, 8, 14, 18]
# new_x = np.linspace(0, 1)
# plt.figure(figsize=(8, 10))
# for idx, deg in enumerate(degs):

#     coef = np.polyfit(x, y, deg)

#     fit = np.poly1d(coef)

#     sst = np.sum(np.power(y - np.average(y), 2))
#     ssr = np.sum(np.power(y - fit(x), 2))
#     sqr = 1 - (ssr / sst)
#     print(f"======= DEG: {deg}, R^2:{sqr:.3f} =======")
#     print(coef)

#     ax =plt.subplot(4, 2, idx + 1)
#     ax.set_xlim(0, 1)
#     ax.set_ylim(-1, 1)
#     ax.text(0.05, -0.9, f"DEG: {deg}, $R^2$:{sqr:.3f}", fontsize=10)
#     ax.plot(x, y, ".k")
#     ax.plot(new_x, fit(new_x),"--r", label="DEG: {}".format(deg))
# plt.savefig("01_data_fitting.png", bbox_inches="tight")
# plt.show()

# import matplotlib.pyplot as plt
# import numpy as np

# def f(x):
#     return np.sin(x)

# def g(func, x):
#     y = []
#     h = 0.01
#     for _x in x:
#         y.append((func(_x + h) - func(_x)) / h)
#     return np.array(y)

# if __name__ == "__main__":
#     x = np.linspace(0, 10)

#     ax1 = plt.subplot(2, 1, 1)
#     ax1.set_title("Original function")
#     ax1.set_xlim(0, 30)
#     ax1.set_ylim(-1, 1)
#     ax1.axes.xaxis.set_ticklabels([])
#     ax1.plot(x, f(x))
#     ax1.grid(True)
#     ax2 = plt.subplot(2, 1, 2)
#     ax2.set_title("Differential function")
#     ax2.set_xlim(0, 30)
#     ax2.set_ylim(-1, 1)
#     ax2.plot(x, g(f, x))
#     ax2.grid(True)

#     plt.show()



# import matplotlib.pyplot as plt
# import numpy as np

# def f(x):
#     return np.sin(x)

# def g(func, x):
#     y = []
#     h = 0.01
#     for _x in x:
#         y.append((func(_x + h) - func(_x)) / h)
#     return np.array(y)

# if __name__ == "__main__":
#     x = np.linspace(0, 10 * np.pi, 500)

#     plt.figure(figsize=(8, 6))

#     # sin(x)
#     plt.plot(x, f(x), "k--", label="sin(x)")

#     # derivative of sin(x)
#     plt.plot(x, g(f, x), "r-", label="Derivative of sin(x)")

#     plt.xlim(0, 10 * np.pi)
#     plt.ylim(-1.1, 1.1)

#     plt.grid(True)
#     plt.legend()

#     plt.show()




import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x = []
y = []

with open("input.csv", "r") as f:
    for line in f.readlines():
        _x, _y = [float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)

def g(x, y):
    new_x = []
    new_y = []
    for idx in range(len(x) - 1):
        new_x.append((x[idx] + x[idx + 1]) /2)
        new_y.append((y[idx + 1] - y[idx]) / (x[idx + 1] - x[idx]))
    return new_x, new_y


if __name__ == "__main__":
    fit = np.poly1d(np.polyfit(x, y, 2))
    fit_x = np.linspace(0, 1)
    fit_y = fit(fit_x)

    ax1 = plt.subplot(2, 1, 1)
    ax1.set_title("Original function")
    ax1.set_xlim(0, 1)
    ax1.set_ylim(-2, 2)
    ax1.axes.xaxis.set_ticklabels([])
    ax1.plot(fit_x, fit_y, "k--")
    ax1.scatter(x, y)
    ax1.grid(True)

    ax2 = plt.subplot(2, 1, 2)
    ax2.set_title("Differential function")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-20, 20)
    ax2.plot(fit_x[:-1], np.diff(fit_y) / (fit_x[1] - fit_x[0]), "k--")

    new_x, new_y = g(x, y)
    ax2.scatter(new_x, new_y)
    
    ax2.grid(True)
    
    plt.show()
'''

# ======================================================================
# 원본 파일: 10.08.py
# ======================================================================
SOURCES['10.08.py'] = r'''# import numpy as np
# import matplotlib.pyplot as plt
# # from scipy.integrate import trapezoid

# h = 0.01
# min_x = 1
# max_x = 5

# def f(x):
#     return 3 * x ** 2 + 2 * x + 6

# def int_f(func, x_min, x_max, h):
#     output = 0
#     x = np.arange(x_min, x_max, h)
#     for idx in range(len(x) - 1):
#         output += (func(x[idx]) + func(x[idx + 1])) * h / 2
#     return output

# if __name__ == "__main__":
#     x = np.linspace(0, 8)
#     x_inf = np.arange(min_x, max_x, h)
#     y_inf = f(x_inf)
#     x_inf = np.concatenate(([x_inf[0]], x_inf, [x_inf[-1]]))
#     y_inf = np.concatenate(([0], y_inf, [0]))

#     plt.plot(x, f(x))
#     plt.fill(x_inf, y_inf, "r", alpha=0.5)
#     plt.text(0.1, 55, f"TZ int: {int_f(f, min_x, max_x, h):.3f}")
#     plt.text(0.1, 65, f"SCIPY: {trapezoid(f(x_inf), x_inf, h):.3f}")
#     plt.grid(True)
#     plt.xlim(0, 8)
#     plt.ylim(0, 200)
#     plt.show()

import matplotlib.pyplot as plt
import numpy as np

from Trap1_function import trap1

def f(t):
    return t * np.cos(t)

t, y = trap1(f, 0., np.pi/2)

plt.plot(t, y, label='Integral of f(t)')
plt.plot(t, f(t), label='f(t)', linestyle='--')
plt.xlabel('t')
plt.ylabel('Value')
plt.title('Plot of f(t) and its integral over time')
plt.legend()
plt.grid()
plt.show()
'''

# ======================================================================
# 원본 파일: 1105.py
# ======================================================================
SOURCES['1105.py'] = r'''# import matplotlib.pyplot as plt
# from scipy import stats

# x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12,9, 6]
# y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

# slope, intercept, r, p, std_err = stats.linregress(x, y)

# def myfunc(x):
#     return slope * x + intercept

# mymodel = list(map(myfunc, x))

# plt.scatter(x, y, color="blue", label="Data Points")

# plt.plot(x, mymodel, color="red", label=f"Regression Line (r={r:.2f}, std_err={std_err:.2f})")


# plt.legend()

# plt.xlabel("x")
# plt.ylabel("y")
# plt.title("Linear Regression plot")
# plt.show()


# import matplotlib.pyplot as plt
# from scipy import stats

# x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12,9, 6]
# y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

# slope, intercept, r, p, std_err = stats.linregress(x, y)

# def myfunc(x):
#     return slope * x + intercept

# prediction = myfunc(10)

# print(prediction)

import numpy
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

x = [1, 2, 3, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 18, 19, 21, 22]
y - [100, 90, 80, 60, 60, 55, 60, 70, 70, 75, 76, 78, 79, 90, 99, 99, 100]

myline = numpy.linspace(1, 22, 100)
r2 = r2_score(y, mymodel(x))

plt.scatter(x, y, color="blue", label="Data Points")
plt.plot(myline, mymodel(myline), color="red", label=f"Regression Line (R^2 = {r2:.2f})")

plt.xlabel("x")
plt.ylabel("y")
plt.title("Polynomial Regression with R^2 Score")
plt.legend()
plt.show()'''

# ======================================================================
# 원본 파일: 11.10미리해두기.py
# ======================================================================
SOURCES['11.10미리해두기.py'] = r'''# import numpy as np
# from matplotlib import pyplot as plt

# print(np.pi)

# N = 100

# x = np.linspace(0, 2*np.pi, N).reshape(N, 1)
# print(x[:5])

# y = np.sin(x)
# plt.plot(x, y)
# plt.scatter(x, y)
# plt.show()

# np.random.seed(1)
# y += 0.3*np.random.rand(N, 1)

# plt.scatter(x, y)
# plt.title('sine wave noise data')
# plt.show()

# y = np.sin(x)
# plt.plot(x, y)

# np.random.seed(1)
# y += 0.3*np.random.rand(N, 1)

# plt.scatter(x, y)
# plt.title('sine wave data')
# plt.show()

# np.random.seed(10)

# idx = np.random.permutation(N)
# print(idx)


# shuffle_x = x[idx]
# shuffle_y = y[idx]

# print(shuffle_x[:3])
# print(shuffle_y[:3])

# n =int(N * (3/4))

# x_train = shuffle_x[:n]
# y_train = shuffle_y[:n]

# x_test = shuffle_x[n:]
# y_test = shuffle_y[n:]

# plt.scatter(x_train, y_train, label='train')
# plt.legend()
# plt.title('sine wave train data')
# plt.show()

# plt.scatter(x_test, y_test, label='test')
# plt.legend()
# plt.title('sine wave train data')
# plt.show()

# plt.scatter(x_test, y_test, label='test')
# plt.legend()
# plt.title('sine wave test data')
# plt.sh

# 

import numpy as np
from matplotlib import pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

N = 100

X = np.linspace(0, 2*np.pi, N).reshape(N, 1)

y = np.sin(X)
y += 0.3*np.random.rand(N, 1)

polynomial = PolynomialFeatures(degree = 3, include_bias = False)
sin_new_feature = polynomial.fit_transform(X)

print("기존의 x[0]:",X[1])
print("Feature가 추가된 x[0]:", sin_new_feature[1])

print(sin_new_feature)


idx = np.random.permutation(N)

shuffle_X = sin_new_feature[idx]
shuffle_y = y[idx]

print(shuffle_X[:3])
print(shuffle_y[:3])

n = int(N * (3/4))

X_train = shuffle_X[:n]
y_train = shuffle_y[:n]

X_test = shuffle_X[n:]
y_test = shuffle_y[n:]

reg = LinearRegression()
reg.fit(X_train, y_train)

print('w0: ', reg.intercept_)
print('w1: ', reg.coef_)

Pred = reg.predict(X_train)

plt.figure()
plt.scatter(X_train[:,0], Pred, label='pred')
plt.scatter(X_train[:,0], y_train, label='target')
plt.legend()
plt.title('train data')
plt.show()

test_Pred = reg.predict(X_test)

plt.figure()
plt.scatter(X_test[:,0], test_Pred, label='pred')
plt.scatter(X_test[:,0], y_test, label='target')
plt.legend()
plt.title('test data')
plt.show()

X_all = shuffle_X[:]
y_all = shuffle_y[:]

all_Pred = reg.predict(X_all)

plt.figure()
plt.scatter(X_test[:,0], test_Pred, label='Pred')
plt.scatter(X_test[:,0], y_test, label='target')
plt.legend()
plt.title('all data')
plt.show()
'''

# ======================================================================
# 원본 파일: 1112.py
# ======================================================================
SOURCES['1112.py'] = r'''from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

X = np.arange(1, 11).reshape(10, 1)
y = np.array([7,8, 7, 13, 16, 15, 19, 23, 18, 21]).reshape(10, 1)

plt.plot(X, y, 'ro')

axes = plt.gca()
axes.set_ylim([0, 30])

plt.show()

X_2 = np.c_[X, X**2]
X_2

reg = LinearRegression()
reg.fit(X_2, y)

w0 = reg.intercept_
w = reg.coef_

print('w0: ', w0)
print('w1: ', w[0][0])
print('w2: ', w[0][1])

print(reg.coef_)

y_pred_2 = reg.predict(X_2)

plt.plot(X, y, 'ro')
plt.plot(X_2[:,0], y_pred_2)

axes= plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()

X_3 = np.c_[X, X**2, X**3]
X_3
print('w0: ', w0)
from sklearn.preprocessing import PolynomialFeatures

Polynomial = PolynomialFeatures(degree = 3, include_bias = False)
X_3_poly = Polynomial.fit_transform(X)

reg = LinearRegression()
reg.fit(X_3_poly, y)

w0 = reg.intercept_
w = reg.coef_

print(w)
print('w0: ', w0)
print('w1: ', w[0][0])
print('w2: ', w[0][1])
print('w3: ', w[0][2])
x_2 = np.array([2,4,8])
x_2

y_2 = (np.array([2,4,8]) @ w.reshape(-1,1)) + w0
y_2

print(w[0][2] * 8 + w[0][1] * 4 + w[0][0] * 2 +7.2)

y_pred_3 = reg.predict(X_3_poly)

plt.plot(X, y, 'ro')
plt.plot(X, y_pred_3)

axes = plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()

X_new = np.arange(-5, 15, 0.01).reshape(-1,1)

from sklearn.preprocessing import PolynomialFeatures

polynomial = PolynomialFeatures(degree = 3, include_bias = False)
X_new_3 = Polynomial.fit_transform(X_new)

y_pred_3 = (X_new_3 @ w.reshape(-1,1)) + w0

plt.plot(X_new, y_pred_3)

plt.plot(X, y, 'ro')
plt.plot(X_new, y_pred_3)

axes = plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()
'''

# ======================================================================
# 원본 파일: 11.24.py
# ======================================================================
SOURCES['11.24.py'] = r'''from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

X = np.arange(1, 11).reshape(10, 1)
y = np.array([7,8, 7, 13, 16, 15, 19, 23, 18, 21]).reshape(10, 1)

plt.plot(X, y, 'ro')

axes = plt.gca()
axes.set_ylim([0, 30])

plt.show()

X_2 = np.c_[X, X**2]
X_2

reg = LinearRegression()
reg.fit(X_2, y)

w0 = reg.intercept_
w = reg.coef_

print('w0: ', w0)
print('w1: ', w[0][0])
print('w2: ', w[0][1])

print(reg.coef_)

y_pred_2 = reg.predict(X_2)

plt.plot(X, y, 'ro')
plt.plot(X_2[:,0], y_pred_2)

axes= plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()

X_3 = np.c_[X, X**2, X**3]
X_3
print('w0: ', w0)
from sklearn.preprocessing import PolynomialFeatures

Polynomial = PolynomialFeatures(degree = 3, include_bias = False)
X_3_poly = Polynomial.fit_transform(X)

reg = LinearRegression()
reg.fit(X_3_poly, y)

w0 = reg.intercept_
w = reg.coef_

print(w)
print('w0: ', w0)
print('w1: ', w[0][0])
print('w2: ', w[0][1])
print('w3: ', w[0][2])
x_2 = np.array([2,4,8])
x_2

y_2 = (np.array([2,4,8]) @ w.reshape(-1,1)) + w0
y_2

print(w[0][2] * 8 + w[0][1] * 4 + w[0][0] * 2 +7.2)

y_pred_3 = reg.predict(X_3_poly)

plt.plot(X, y, 'ro')
plt.plot(X, y_pred_3)

axes = plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()

X_new = np.arange(-5, 15, 0.01).reshape(-1,1)

from sklearn.preprocessing import PolynomialFeatures

polynomial = PolynomialFeatures(degree = 3, include_bias = False)
X_new_3 = Polynomial.fit_transform(X_new)

y_pred_3 = (X_new_3 @ w.reshape(-1,1)) + w0

plt.plot(X_new, y_pred_3)

plt.plot(X, y, 'ro')
plt.plot(X_new, y_pred_3)

axes = plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()


polynomial = PolynomialFeatures(degree = 7, include_bias = False)
X_7 = polynomial.fit_transform(X)
X_7

reg = LinearRegression(tol=1e-15)
reg.fit(X_7,y)

w0 = reg.intercept_
w = reg.coef_

print(w,"\n")

print('w0: ', w0 )
print('w1: ', w[0][0])
print('w2: ', w[0][1])
print('w3: ', w[0][2])
print('w4: ', w[0][3])
print('w5: ', w[0][4])
print('w6: ', w[0][5])
print('w7: ', w[0][6])

y_2 = (np.array([2,4,8,16,32,64,128]) @ w.reshape(-1,1)) + w0
y_2

print(w[0][6] * 128 + w[0][5] * 64 + w[0][4] * 32 + w[0][3] * 16 + w[0][2] * 8 + w[0][1] * 4 + w[0][0] * 2 +w0)

print([ "{:0.3f}".format(x) for x in reg.coef_.reshape(-1,)] )




y_7 = (X_7 @ w.reshape(-1,1)) + w0

plt.plot(X, y, 'ro')
plt.plot(X, y_7)

axes = plt.gca()
axes.set_ylim([0, 30])
plt.show()


X_new = np.arange(1, 10.5, 0.01).reshape(-1,1)

polynomial = PolynomialFeatures(degree = 7, include_bias = False)
X_new_7 = polynomial.fit_transform(X_new)

y_7_new = (X_new_7 @ reg.coef_.reshape(-1,1)) + reg.intercept_

plt.plot(X, y, 'ro')
plt.plot(X_new, y_7_new)

axes = plt.gca()
axes.set_ylim([0, 30])
plt.show()

from sklearn.linear_model import Ridge

ridge = Ridge(alpha=1.0)

ridge.fit(X_7, y)
y_pred_ridge = ridge.predict(X_7)

w0 = ridge.intercept_

w = ridge.coef_.reshape(1, -1)
print(w,"\n")


print('w0: ', w0 )
print('w1: ', w[0][0])
print('w2: ', w[0][1])
print('w3: ', w[0][2])
print('w4: ', w[0][3])
print('w5: ', w[0][4])
print('w6: ', w[0][5])
print('w7: ', w[0][6])

print([ "{:0.3f}".format(x) for x in w.reshape(-1,)])

y_pred_ridge = ridge.predict(X_new_7)

plt.plot(X, y, 'ro')
plt.plot(X_new, y_pred_ridge)

axes = plt.gca()
axes.set_xlim([0, 11])
axes.set_ylim([0, 30])
plt.show()

plt.figure(figsize=(13,7))

plt.plot(X, y, 'ro')
plt.plot(X_new, y_7_new)
plt.plot(X_new, y_pred_ridge)

plt.legend(['Original','Without Ridge','Ridge Regression'])

axes = plt.gca()
axes.set_ylim([0, 30])
plt.show()'''

# ======================================================================
# 원본 파일: 11.24.2nd .py
# ======================================================================
SOURCES['11.24.2nd .py'] = r'''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_openml
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge

boston = fetch_openml(name="boston", version=1, as_frame=True)
X_df = boston.data
y_data = boston.target.to_numpy(dtype=float)

print(X_df)
print("원 특성 수:", X_df.shape[1], "행:", X_df.shape[0])

poly = PolynomialFeatures(degree=2, include_bias=False)
X_data = poly.fit_transform(X_df.values)
feature_name = poly.get_feature_names_out(X_df.columns)

print("X data 의 shape:", X_data.shape)
print("y data 의 shape:", y_data.shape)
print(pd.DataFrame(X_data, columns=feature_name).head())

N = X_data.shape[0]
np.random.seed(3)
idx = np.random.permutation(N)
print("셔플 인덱스 길이:", len(idx))

shuffle_X = X_data[idx]
shuffle_y = y_data[idx]

n = int(N * 3/4)
X_train = shuffle_X[:n]
y_train = shuffle_y[:n]
X_test  = shuffle_X[n:]
y_test  = shuffle_y[n:]

print("X_train:", X_train.shape, "X_test:", X_test.shape, "합:",X_train.shape[0] + X_test.shape[0])

X_mean = X_train.mean(axis=0)
X_std  = X_train.std(axis=0)
X_std[X_std == 0] = 1.0

X_train_s = (X_train - X_mean) / X_std
X_test_s  = (X_test - X_mean) / X_std

reg = LinearRegression()
reg.fit(X_train, y_train)
y_pred = reg.predict(X_test)

def MSE(real, predict):
    return ((real - predict) ** 2).mean()

def get_top_bottom(data, count):
    idx_sorted = np.argsort(data)
    top_idx = idx_sorted[-count:]
    bottom_idx = idx_sorted[:count]
    top_vals = [data[i] for i in bottom_idx]
    return top_vals, bottom_vals

print("\n=== OLS (LinearRegression) ===")
print("Training R^2 score:{:0.2f}".format(reg.score(X_train, y_train)))
print("Test R^2 score:{:0.2f}".format(reg.score(X_test, y_test)))
print('Mean squared error:{:0.2f}'.format(MSE(y_test, y_pred)))

W = reg.coef_
top_3_idx = np.argsort(W)[-3:]
bottom_3_idx = np.argsort(W)[:3]
print("OLS 가장 높은 W 3개 =>", ["{:0.2f}".format(W[i]) for i in top_3_idx])
print("OLS 가장 낮은 W 3개 =>", ["{:0.2f}".format(W[i]) for i in bottom_3_idx])

ridge00 = Ridge(alpha=0.0).fit(X_train_s, y_train)
ridge005 = Ridge(alpha=0.05).fit(X_train_s, y_train)
ridge01 = Ridge(alpha=0.5).fit(X_train_s, y_train)
ridge10 = Ridge(alpha=10.0).fit(X_train_s, y_train)

def report_ridge(name, model):
    pred = model.predict(X_test_s)
    print(f"alpha={name}] Training R^2: {model.score(X_train_s,y_train):0.2f} | "
          f"Test R^2: {model.score(X_test_s,y_test):0.2f} | "
          f"MSE: {MSE(y_test, pred):0.2f}")

print("\n lamda 값에 대한 train-test R^2, MSE값")
report_ridge("0.0", ridge00)
report_ridge("0.05", ridge005)
report_ridge("0.1", ridge01)
report_ridge("0.5", ridge05)
report_ridge("1.0", ridge1)
report_ridge("10.0", ridge10)'''

# ======================================================================
# 원본 파일: 12.01.PY
# ======================================================================
SOURCES['12.01.PY'] = r'''import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X  = np.array([3.78, 2.44, 2.09, 0.14, 1.72, 1.65, 4.92, 4.37, 4.96, 4.52, 3.69, 5.88]).reshape(-1, 1)
y = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

logreg = LogisticRegression(solver= 'lbfgs', max_iter=1000, C=1000)
logreg.fit(X_scaled, y)

X_range = np.linspace(X_scaled.min(), X_scaled.max(), 100).reshape(-1, 1)
y_prob = logreg.predict_proba(X_range)[:, 1]

plt.scatter(X_scaled, y, label='Data points', alpha=0.7)
plt.plot(X_range, y_prob, color='red', label='Logistic Regression', linewidth=2)
plt.ylabel('Cancer (1) or Not (0)', fontsize=3)
plt.xlabel('Tumor Size (scaled)', fontsize=12)
plt.title('Logistic Regression Predictions', fontsize=14)
plt.legend()
plt.show()

size_to_predict = np.array([3.46]).reshape(-1, 1)
size_to_predict_scaled = scaler.transform(size_to_predict)
predicted = logreg.predict(size_to_predict_scaled)
print(f"Prediction for tumor size 3.46 cm: {predicted[0]} (0=Not Cancerous, 1=Cancerous)")

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

br_cancer = load_breast_cancer()

print(br_cancer['DESCR'])
print(br_cancer.feature_names)
print(br_cancer.target_names)

x = pd.DataFrame(
    br_cancer.data,
    columns=br_cancer.feature_names
)

y = pd.Series(1 - br_cancer.target)

print(x.head())

x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.3,
    random_state=1234,
    stratify=y
)

scaler = StandardScaler()

x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

plt.figure()
plt.scatter(x['worst concave points'], y, alpha=0.5, label='Data points')
plt.ylabel('malignant (1) or benign (0)', fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Breast Cancer Diagnosis vs. Worst Concave Points')

plt.yticks([0, 1])
plt.legend()
plt.grid(alpha=0.3)
plt.show()

def sigmoid(x):
    return 1 / (1 + np.exp(-x))
x_sigmoid = np.arange(-10, 10, 0.2)
sig = sigmoid(x_sigmoid)

plt.figure()
plt.plot(x_sigmoid, sig)

plt.title('Sigmoid Function')
plt.axhline(0.5, color='gray', linestyle='--')
plt.axhline(0, color='gray', linestyle='--')
plt.grid(alpha=0.3)
plt.show()

model = LogisticRegression(solver='lbfgs', max_iter=1000).fit(x_train_scaled, y_train)

X = x[['worst concave points']].values
y = y.values

X_scaled = scaler.fit_transform(X)

logreg = LogisticRegression(C=1000, max_iter=1000)
logreg.fit(X_scaled, y)

example_df = pd.DataFrame({
    'worst_concave_points': X.flatten(),
    'diagnosis': y
})

example_df['logistic_preds'] = logreg.predict_proba(X_scaled)[:, 1]
example_df = example_df.sort_values(by='worst_concave_points')

plt.scatter(example_df['worst_concave_points'], example_df['diagnosis'], label='Data points')
LogisticRegression(solver='lbfgs', max_iter=1000).fit(x_train_scaled, y_train)

X = x[['worst concave points']].values
y = y.values

X_scaled = scaler.fit_transform(X)

logreg = LogisticRegression(C=1000, max_iter=1000)
logreg.fit(X_scaled, y)

example_df = pd.DataFrame({
    'worst_concave_points': X.flatten(),
    'diagnosis': y
})

example_df['logistic_preds'] = logreg.predict_proba(X_scaled)[:, 1]
example_df = example_df.sort_values(by='worst_concave_points')

plt.scatter(example_df['worst_concave_points'], example_df['diagnosis'], label='Data points')
plt.plot(example_df['worst_concave_points'], example_df['logistic_preds'], color='red', label='Logistic Regression')
plt.ylabel('malignant (1) or benign (0)', fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Logistic Regression Predictions')
plt.legend()
plt.show()

y_pred = model.predict(x_test_scaled)

accuracy = model.score(x_test_scaled, y_test)
print(f"Model accuracy: {accuracy:.2f}")'''

# ======================================================================
# 원본 파일: Euler_function.py
# ======================================================================
SOURCES['Euler_function.py'] = r'''def euler (f, y0, t0, tf, h):
    t = []
    t.append(t0)
    y = []
    y.append(y0)
    i = 0
    while True:
        i = i +1
        t.append(t[i-1] + h)
        if t[i] > tf:
            t[i] = tf
            h = t[i] - t[i-1]
        y.append(y[i-1] + f(t[i-1], y[i-1])*h)
        if t[i] >= tf: break
    return t, y

'''

# ======================================================================
# 원본 파일: homework2.py
# ======================================================================
SOURCES['homework2.py'] = r'''# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.optimize import curve_fit
# from pathlib import Path
# def gaussian(x, height, mean, sigma):
#     return height * np.exp(-(x - mean)**2 / (2 * sigma**2))

# def double_gaussian(x, h1, mu1, s1, h2, mu2, s2):
#     return gaussian(x, h1, mu1, s1) + gaussian(x, h2, mu2, s2)

# from tkinter import Tk, filedialog

# root = Tk()
# root.withdraw()
# file_path = filedialog.askopenfilename(
#     title="hist2.csv 파일을 선택하세요",
#     filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
# )
# root.destroy()

# if not file_path:
#     raise SystemExit("파일 선택이 취소되었습니다.")

# file_path = Path(file_path)
# data = np.genfromtxt(file_path, delimiter=",", encoding="utf-8-sig")
# data = data[np.isfinite(data[:, :2]).all(axis=1)]

# energy = data[:, 0]
# count = data[:, 1]
# initial_guess = [1000, 1.0, 0.2, 550, 2.0, 0.6]
# lower_bounds = [0, energy.min(), 1e-6, 0, energy.min(), 1e-6]
# upper_bounds = [
#     np.inf, energy.max(), np.inf,
#     np.inf, energy.max(), np.inf
# ]
# popt, pcov = curve_fit(
#     double_gaussian,
#     energy,
#     count,
#     p0=initial_guess,
#     bounds=(lower_bounds, upper_bounds),
#     maxfev=20000
# )
# particle_A, particle_B = sorted(
#     [popt[:3], popt[3:]],
#     key=lambda p: p[1]
# )

# hA, muA, sigmaA = particle_A
# hB, muB, sigmaB = particle_B
# area_A = hA * sigmaA * np.sqrt(2 * np.pi)
# area_B = hB * sigmaB * np.sqrt(2 * np.pi)

# ratio = area_A / area_B
# fraction_A = area_A / (area_A + area_B)
# fraction_B = area_B / (area_A + area_B)
# print("===== Gaussian fitting results =====")
# print("A: lower-energy particle")
# print(f"Height = {hA:.4f}")
# print(f"Mean   = {muA:.4f}")
# print(f"Sigma  = {sigmaA:.4f}")

# print("\nB: higher-energy particle")
# print(f"Height = {hB:.4f}")
# print(f"Mean   = {muB:.4f}")
# print(f"Sigma  = {sigmaB:.4f}")

# print("\n===== Production ratio =====")
# print(f"A : B = {ratio:.4f} : 1")
# print(f"A fraction = {fraction_A:.2%}")
# print(f"B fraction = {fraction_B:.2%}")
# x_fit = np.linspace(energy.min(), energy.max(), 1000)

# y_A = gaussian(x_fit, hA, muA, sigmaA)
# y_B = gaussian(x_fit, hB, muB, sigmaB)
# y_total = y_A + y_B

# plt.figure(figsize=(10, 6))

# plt.scatter(
#     energy, count,
#     color="gray", s=18, label="Measured data"
# )

# plt.plot(
#     x_fit, y_total,
#     color="red", linewidth=2, label="Total Gaussian fit"
# )

# plt.plot(
#     x_fit, y_A,
#     "b--", linewidth=2, label="Particle A"
# )

# plt.plot(
#     x_fit, y_B,
#     "g--", linewidth=2, label="Particle B"
# )

# plt.xlabel("Energy")
# plt.ylabel("Count")
# plt.title(f"Energy spectrum fitting (A : B = {ratio:.3f} : 1)")
# plt.legend()
# plt.grid(alpha=0.3)
# plt.tight_layout()
# plt.savefig(
#     file_path.parent / "gaussian_fit.png",
#     dpi=300
# )

# plt.show()

import matplotlib.pyplot as plt
from scipy import stats

x = [5, 7, 8, 7, 2, 17, 2, 9, 4, 11, 12,9, 6]
y = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

s-'''

# ======================================================================
# 원본 파일: test.py
# ======================================================================
SOURCES['test.py'] = r'''


subway1 = 10
    subway2 = 20
    subway3 = 30

    subway = [10, 20, 30]
    print(subway)

    subway = ["유재석", "조세호", "박명수"]
    print (subway)

'''


def main():
    parser = argparse.ArgumentParser(description="전산물리학 실습 코드 통합본")
    parser.add_argument("--list", action="store_true", help="원본 파일 목록")
    parser.add_argument("--run", choices=list(SOURCES), help="선택한 원본 코드 실행")
    args = parser.parse_args()
    if args.run:
        name = args.run
        filename = str(Path(__file__).resolve().parent / name)
        namespace = {"__name__": "__main__", "__file__": filename}
        exec(compile(SOURCES[name], filename, "exec"), namespace)
    else:
        print("\n".join(SOURCES))


if __name__ == "__main__":
    main()
