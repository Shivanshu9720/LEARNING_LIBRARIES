import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np



actor = pd.read_csv("/mnt/l/DATA-SET/bollywood.csv",index_col='movie').squeeze()
kohli = pd.read_csv("/mnt/l/DATA-SET/kohli_ipl.csv",index_col='match_no').squeeze()
# runs = {'0':1,'1':20,'3':30}
runs = [1,20,30,40]
run = pd.Series(runs, name='score')
# print(run)

""" NOTE--> series[new index] = value --> ye series me add ho jayega / assign new value to new index
            series[old index] = value --> change the original value / assing new value on old index
change is permanent:
 """
run[4] = 100 # assign new value to new index 
# print(run) 

## 📌💡SLICING:  # changing multiple value : 🚨 permanent change:
# series[start index : stop :step] = [equal number of values]
# if you pass single value it change all index with this single value :
#-----------------------------------------------------------------------

run[:3] = 0
# print(run)

run[:4] = [50,200,300,400] # change multiple values at a time
# print(run)

""" NOTE --> slicing can't assing multiple value it only can overwrite 
   you can add new value one by one usign old method o
"""
# ❌run[5:10] = 0  # adding 4 new row / item with same value :
# print(run)



## 📌💡FANCY INDEXING:
## changing or assigning multiple values on any index :
#---------------------------------------------------------

# run[[0,3,4]]= [0,0,1] # old index so change the multiple value at a time:
# print(run)
# print()

# print(kohli.head(6))
# kohli[[1,1,3,6]] = [120,100,50,130] # kohli do not have 0 index
# print(kohli.head(6)) # 🚨look --> changes are permanent :




## 💡USING LABELS:

# print(actor)
# print(actor['Awara Paagal Deewana']) # old value --> Akshay
# actor['Awara Paagal Deewana'] = 'shivanshu'

# print(actor) # new shivanshu
# print(actor['Awara Paagal Deewana']) # new

# actor['dil ka kya kre'] = 'divyanshu' ## 🚨adding new value on new index: permanent change : add at the end:
# print(actor['dil ka kya kre']) 
# print(actor)


#--------------------------------------------------------------------------------

##📌💡 USING ALL PYTHON FUNCTIONS ON SERIES:

## 💡PART 1: SUM/MIN/MAX/MEAN:

# print(len(run)) # 🚨return total no of row : value 
# print(type(run)) # 🚨 Return type of all series values

# print(sum(run))
# print(sum(kohli)) # 🚨 Return sumation of all values of series

# print(max(run))  # 🚨 Return max values of series
# print(min(run))
# ❌print(mean(run))  # 🚨 Return avg value  of value of series : python have not this function 

# print(dir(run))  # 🚨 Return all series methods 

# print(sorted(run))  # 🚨 Return a sorted values of list in inc order in a python list not in array


## 💡PART 2: TYPE CONVERSION:

# a1 = list(run) 
# print(a1)
# print(type(run))
# print(type(a1))
# print(run)

# a2  = dict(run)
# print(type(a2))

#--------------------------------------------------------------------------------------------------

##💡PART 3 : MEMBERSHIP OPERATER ( 'in' and 'not in')
# if not integer then put as string :
# NOTE --> BY DEFALUT IT SEARCH IN INDEX TO SEARCH IN VALUE YOU TELL SEPARETLY

# print('0' in score)❌

# print(0 in run) # 🚨 Return True/False: look in index

# # # if want true value use boolean indexing : ❌ can't do 
# # print(run[200 in run])
# # print()

# print(4 in run)

##🚨💡 MATH OPERATION :
# print(run + 5) # adding 5 with each value of run
# print(run %2)  # taking module of each value of run 
# print(run*6)

""" NOTE:
 you can add two series of their values 
actually same index ke values aapas me add ho jate h 

"""
# s1 = pd.Series([10,20],index=['a','b']) 
# s2 = pd.Series([5,30],index=['b','a'])
# print(s1+s2)

## 🚨 to seach in values of series:
#--------------------------------------

# print(run)
# print(400 not in run.values)
# print(400 in run.values)
# print(30 in run.values)


##💡 BOOLEAN INDEXING:
#-------------------------------------------------------------------

# print(run)
# print(run<200) # 🚨 Return a series of true/False:
# print()
# print(run[run<200]) #🚨 to grab all true values


# print((kohli<100).head(10)) # 🚨chack the all values of series and return a boolean series
# print(kohli[kohli<100].head(10)) # selecting only 10 values (●'◡'●)


## QUESTION ?? find actor done more than 20 movie
#------------

# # fist find how many movie each actor done 
# movie_count = actor.value_counts() # return how many row repeat with frequnce as a series :
# print(movie_count)
# # now select who are more than 20 
# print(movie_count[movie_count>20]) #🚨 now movie_count become our required series:



#----------------------------------------------------------------------------------------------------------#

""" NOTE : PLOTTING GRAPH USING PANDAS .plot()
 series_variable.plot(kind='bar' or 'pie' by default 2d line , color = 'blue' or black etc)
 by default index taken as x axis and coloum/value as y axis: """

# run.plot()
# plt.show()

# run.plot(kind='bar',color='black')
# plt.show()

# run.plot(kind='pie',color='black')
# plt.show()

# print()

# actor.value_counts().head(20).plot(kind='pie',color='black') # grab only 20 value and top 20 actor
# plt.show()


#---------------------------------------------------------------------------------------------------
 ## 📌 IMPORTANT SERIES METHODS:


 ##💡📌 PART 1: ASTYPE: 
 # when you want to change the data type of your series values:
 # not permanant change it pass a copy not view so :
 # for permant you can store whole data in new variable



print(run) # now the data type of values are int64
import sys
print(f'current size = {sys.getsizeof(run)}') # current size 

print()

reduce_size = run.astype('int32')
print(f'fist reduce size copy size = {sys.getsizeof(reduce_size)}')
print(reduce_size)

print()
run.astype('int16')
print(sys.getsizeof(run.astype('int16'))) # now change :

#------------------------------------------------------------
 ##💡📌 PART 2: BETWEEN: 
 ## tell you ek range me value h ki nhi , Return a boolean series

# print(run.between(0,400))
# print(run.between(0,500))
# print(run.between(0,300)) # 🚨 check each value in range :


#❓ to know how many runs in between a range of 0,50
# kohli.between(0,40) # return boolean series
# values = kohli[kohli.between(0,40)] # grab there value 
# print(values)
# print(values.size) # to know total no of rows who stisfing this condition

#------------------------------------------------------------
 ##💡📌 PART 3: CLIP: 
 ## GIVE range (min,max) me hi series ki sahi values ko la deta h ,jo min se kam hoti h sabko min kr deta h ,jo max se kam sabko max:

print(run)
print(run.clip(200,400))


#------------------------------------------------------------
 ##💡📌 PART 4: DROP DUPLICATES: 
 ## remove all repeated value values from series value :
 ## BY default it grab first occurance value and drop else but you can change and grab last occurence value using 'keep' parameter:

# temp = pd.Series([1,1,2,3,4,5,2,3,6,4,5])
# print(temp.drop_duplicates()) # 🚨return a series :
# print(temp.drop_duplicates(keep='last'))


#🚨Another function to check duplicates : Return a boolean seires : on duplicate it true on second time repeat:
#----------------------------------------
# print(temp.duplicated())
# print(temp[temp.duplicated()])  # 🚨grab False value and repeated value
# print(temp[~temp.duplicated()]) #🚨 grab true value and unique value 
# print()
# print(temp[temp.duplicated()].sum()) #🚨 to know total duplicate values :



#------------------------------------------------------------
 ##💡📌 PART 5: IS NULL: 
 ## check where is a missing value , Return a boolean series:

temp = pd.Series([1,2,np.nan,4,8,23,np.nan,53,121,np.nan,34,12,np.nan])
print(temp.isnull())
print(temp[~temp.isnull()]) #🚨 to grab non missing values 
print(temp.isnull().sum()) #🚨 to know total missing values

#------------------------------------------------------------
 ##💡📌 PART 6: DROP NA: 
 ## Return a new series without null values:

print(temp)
new_series = temp.dropna()
print(new_series)



#------------------------------------------------------------
 ##💡📌 PART 7: FILLING MISSING VALUES: 
 ## Return a new series with filled all missing value by any given value

print(temp)
print(temp.fillna(0))
print(temp.fillna(50)) #🚨all missing values replace by 50 



#------------------------------------------------------------
 ##💡📌 PART 8: ISIN : 
 ## return a boolean series : ek sath multiple conditon check kr sakte h series values per ;

# 💡FIRST WAY (normal way):

print((run==200) | (run==0))
# kya run kbhi 200 ya 0 tha !

# 💡SECOND WAY (using 'isin') :
print(run.isin([200,0]))
#------------------------------------------------------------------------------------------
 ##💡📌 PART 9: APPLY: 
 ## using apply method on series you can run you custom function on series values:


# # question 1 ??:
# # i want the captilize the actor name and grap thier first name only not last name :

# print(actor.apply(lambda x:x.split() )) # value ko list me bna kr seprate kr dega 
# print(actor.apply(lambda x : x.split()[0])) # x become series value :

# # question 2 ??:
# # i want if the runs ager greater then avg run then called it good runs else bad runs

# print(kohli.apply(lambda x : 'good run' if x> kohli.mean() else 'bad run'))


#---------------------------------------------------------------------------------------------------

 ##📌💡 COPY & VIEW :

# print(kohli)
# score = kohli.head(5) ## head(), .view() are save the view of kohli (original data) so if you make any change
## in socore it reflect on kohli original data set , so always use .copy()
# print(score) # 
# score[1] = 500
# print(score)
# print(kohli)


# score = kohli.head(5).copy()
# score[1] = 500
# print(score)
# print(kohli) # not change


