#lets make a ml app that can tell using a radar if a bomber or fighter is coming
#import our lib we need for this app
#scikit learn which is a ml lib used for classfication
from sklearn import tree
#make sure to important on another command line pip install scikit-learn
#make sure to put more info. let the user know whats going on.
#create training data!!!!!!!!!!!!!!!!!!!!!!!!!
#features
#using 2 features: wing span and fuselage lenght
features = [[42,60],[35,55],[29,35],[23,24],[26,28],[22,25]]
#label classify a bomber as 1 and a fighter as 0
labels = [1,1,1,0,0,0]

#training
#type of classifier and clf is varaible name
clf = tree.DecisionTreeClassifier()
#this is the training
clf = clf.fit(features,labels)

#the prediction
#let the user know whats going on and more is better
print("\n\n\n")
print("perdict a plane that has a wing span of 20 and length of fs of 25\n")
print(clf.predict([[20,25]]))
#should be fighter

print("\n")
print("perdict a plane that has a wing span of 38 and length of fs of 43\n")
print(clf.predict([[38,43]]))
#should be bomber

#none of this data we used was in our training set