import datetime as dt
import serial
import sys
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from fpdf import FPDF
pdf = FPDF('L','mm','A4')
pdf.add_page()

time1 = 20
date = dt.datetime.now()
name = input('enter your name')
age = input('enter your age')
gen = input('male or female')
ser=serial.Serial("COM4",9600)#left
f=open(name+'.csv',"w")
ff = open(name+'data'+'.csv','w')

ff.write('Features')
ff.write(',')
ff.write('values')
ff.write('\n')


f.write('Time')
f.write(',')
f.write('FSR1')
f.write(',')
f.write('FSR2')
f.write('\n')
read = ''

# time_s = time.time()

while True:
     try:
          read=ser.readline().decode("utf-8")     # left
     except UnicodeDecodeError:
          print('unicode error')
     else:
          x = read.strip('\n\r')
          y = x.split(',')
          t1 = float(y[0])
          break

input('press enter to start')
while True:
     try:
          read=ser.readline().decode("utf-8")     # left
     except UnicodeDecodeError:
          print('unicode error')
     else:
          x = read.strip('\n\r')
          y = x.split(',')
          t1 = float(y[0])
          break

# calculating the min and max of a single breadth (deep breath limits)


temp = []
belly_temp = []
while True:
     try:
          read=ser.readline().decode("utf-8")     # left
     except UnicodeDecodeError:
          print('unicode error')
     x = read.strip('\n\r')
     y = x.split(',')
     temp.append(int(y[1]))
     belly_temp.append(int(y[2]))
     diff = float(y[0]) - t1
     if diff > 10000:
          break
     # stop after some time
     # add code here

min_chest = min(temp)
max_chest = max(temp)
threshhold = (min_chest+max_chest)/2
belly_threshhold = (min(belly_temp)+max(belly_temp))/2
while True:
     try:
          read=ser.readline().decode("utf-8")     # left
     except UnicodeDecodeError:
          print('unicode error')
     else:
          x = read.strip('\n\r')
          y = x.split(',')
          t1 = float(y[0])
          break
# min_chest = 300
# max_chest = 200

deep_breadth = 0    # variable to count the deep breaths
flag = True
chest_flag = True
belly_flag= True
chest_breadth = 0
belly_breadth = 0
shallow_breadth = 0
rhythm_arr = []
# main code to reteive data


while True:
     try:
          read=ser.readline().decode("utf-8")     # left
     except UnicodeDecodeError:
          print('unicode error')
     x = read.strip('\n\r')
     y = x.split(',')
     diff = float(y[0]) - t1
     print(x)
# deep breathing count
     if int(y[1])>max_chest+10 and flag:
          deep_breadth = deep_breadth + 1
          flag = False
          print("------------------------------------------------>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> deep triggered")
     if int(y[1])<max_chest-10 and not(flag):
          flag = True
# breathing through chest count
     if int(y[1])>threshhold+10 and chest_flag:
          chest_breadth = chest_breadth + 1
          chest_flag = False
          print("-------------------------------------------> chest triggered")
          rhythm_arr.append(float(y[0]))
     if int(y[1])<threshhold-10 and not(chest_flag):
          chest_flag = True
# breathing through belly count
     if int(y[2])>belly_threshhold+15 and belly_flag:
          belly_breadth = belly_breadth + 1
          belly_flag = False
          print("------------------>belly triggered")
     if int(y[2])<belly_threshhold-15 and not(belly_flag):
          belly_flag = True
     f.write(str(diff))
     f.write(',')
     f.write(y[1])
     f.write(',')
     f.write(y[2])
     f.write('\n')
     if diff > (1000*time1):
          break
rhythm = []
for i in range(len(rhythm_arr)-1):
     rhythm.append(rhythm_arr[i+1]-rhythm_arr[i])


shallow_breadth = belly_breadth-chest_breadth
if shallow_breadth<0:
     shallow_breadth = 0
print('deep breaths =',deep_breadth)
print("breathing by chest =", chest_breadth)
print("breathing by belly =", belly_breadth)
print('shallow breathing = ', shallow_breadth)
print(max_chest, min_chest)
print( max(belly_temp),min(belly_temp))
ff.write("Deep breadths")
ff.write(',')
ff.write(str(deep_breadth))
ff.write('\n')
ff.write("Chest")
ff.write(',')
ff.write(str(chest_breadth))
ff.write('\n')
ff.write("Belly")
ff.write(',')
ff.write(str(belly_breadth))
ff.write('\n')
ff.write("Shallow")
ff.write(',')
ff.write(str(shallow_breadth))
ff.write('\n')
ff.write('Total Breadths')
ff.write(',')
if chest_breadth>belly_breadth:
     ff.write(str(chest_breadth))
     ff.write('\n')
     ff.write('Breathing rate')
     ff.write(',')
     ff.write(str(chest_breadth/(time1/60)))
else:
     ff.write(str(belly_breadth))
     ff.write('\n')
     ff.write('Breathing rate')
     ff.write(',')
     ff.write(str(belly_breadth/(time1/60)))
ff.write('\n')


# ff.write('consistency')
# ff.write(',')
# ff.write(str(min(rhythm)))
# ff.write(',')
# ff.write(str(max(rhythm)))
for i in rhythm:
     print(i)
     ff.write(str(i))
     ff.write('\n')
f.close()
ff.close()


dataset = pd.read_csv(name+'.csv')
reportset = pd.read_csv(name+'data'+'.csv')
time = dataset.iloc[:,0].values
chest_data = dataset.iloc[:,1].values
belly_data = dataset.iloc[:,2].values
c_data = np.array(chest_data,dtype='i')
b_data = np.array(belly_data,dtype='i')
time = np.array(time,dtype = 'f')
deep_breadth=  reportset.iloc[0:1,1].values
deep_breadth = deep_breadth[0]

chest_breadth= reportset.iloc[1:2,1].values
chest_breadth= chest_breadth[0]

belly_breadth= reportset.iloc[2:3,1].values
belly_breadth= belly_breadth[0]

shallow_breadth= reportset.iloc[3:4,1].values
shallow_breadth= shallow_breadth[0]

if chest_breadth>belly_breadth:
    total_breadth = chest_breadth
else:
    total_breadth = belly_breadth
consistency = reportset.iloc[6:,0].values
consistency = np.array(consistency,dtype = 'f')
plt.subplot(311)
plt.pie([deep_breadth,shallow_breadth,(chest_breadth-deep_breadth)], labels=['Deep breaths-'+str(deep_breadth),'Shallow breaths -'+str(shallow_breadth),' Normal-'+str(chest_breadth-deep_breadth)])
plt.subplot(312)
# plt.title(str(date.hour)+':'+str(date.minute)+','+str(date.day)+'/'+str(date.month)+'/'+str(date.year)+'   '+name+', Breathing rate='+str(total_breadth/2))
plt.plot(time,chest_data,'r-')
plt.plot(time,belly_data,'g-')
plt.subplot(313)
# plt.title('Deep breadths-'+str(deep_breadth)+', Shallow breadths -'+str(shallow_breadth)+', Total-'+str(total_breadth))
plt.bar(range(len(consistency)),consistency)

plt.savefig(name+'report.png')

pdf.set_font('Arial', '',16)
pdf.cell(120, 10, 'Name - '+str(name),0,0)
pdf.set_font('Arial', 'B', 25)
pdf.cell(120,10,'Breatheasy',0,0)
pdf.set_font('Arial', '',16)
pdf.cell(40,10,'Date- '+str(date.day)+'-'+str(date.month)+'-'+str(date.year),0,1)

pdf.set_font('Arial', '',16)
pdf.cell(100, 10, 'Age - '+str(age), ', Gender - '+str(gen),0,0)
pdf.set_font('Arial', 'B', 25)
pdf.cell(140,10,'Breathing Score - ',0,0)
pdf.set_font('Arial', '',16)
pdf.cell(40,10,'Time- '+str(date.hour)+':'+str(date.minute),0,1)

pdf.set_font('Arial', '',14)
pdf.cell(100, 8, 'Deep Breaths - '+str(deep_breadth),0,1)
pdf.cell(100, 8, 'Chest Breaths - '+str(chest_breadth),0,1)
pdf.cell(100, 8, 'Belly Breaths - '+str(belly_breadth),0,1)
pdf.cell(100, 8, 'Shallow Breaths - '+str(shallow_breadth),0,1)
pdf.cell(100, 8, 'Total Breaths - '+str(total_breadth),0,1)
pdf.cell(100, 8, 'Breathing Rate - '+str(total_breadth/2),0,1)
pdf.cell(100, 25, '',0,1)
pdf.image(name+'report.png',70,40)
pdf.set_font('Arial', 'B',14)
pdf.cell(100, 20, 'BELLY BREATHING PATTERN ',0,1)
pdf.cell(100, 25, 'CHEST BREATHING PATTERN ',0,1)
pdf.set_font('Arial', 'B',20)
pdf.cell(100, 20, '',0,1)
pdf.cell(100, 10, 'Consistency ',0,1)
pdf.set_font('Arial', '',14)
pdf.cell(100, 8, '(Average - 9)',0,1)



# pdf.cell(500,10,'Age - 25, Gender - Male')
# pdf.cell(500,30,'Age - 25, Gender - Male')
pdf.output(name+'report.pdf', 'F')

plt.show()



