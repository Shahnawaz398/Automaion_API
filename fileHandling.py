import csv
import json

file = open("C:/Users/Shahnawaz/PycharmProjects/API_Automation/testData/data2File.json", 'r+')
file.write(" Habeeba is a good baby ")
json_format = file.read()

print(json_format)
# file.seek(6)
file.write(" 1st baby ")
json_format = file.read()

print(json_format)
