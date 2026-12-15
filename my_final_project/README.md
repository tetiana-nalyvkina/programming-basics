**Oral exam date:** 18 December

### DATA
Data in the repo: Dataset that stores information about the performance of senior students of a (very large) fictional high school at the end of their final semester.One row contains grades and personal details of each student.
Source: https://www.kaggle.com/datasets/mexwell/student-scores 
**NOTE: almost any numeric data in CSV can be used for analysis**

### FILES & FUNCTIONS

## Load_data
Opens your file if present
Otherwise writes you a friendly message

## Explore
# explore_data
Creates short summary in TXT file with shape, data types, first 10 rows of the dataframe, missing values and gives an example of categories for one random column

## Questions
Stores almost all functions used in the **Main**
# statistics
Creates a TXT file with short statistical summary for chosen column. Contains number of values, max,min, mean, standard deviation, 25% , 50% (median), 75%. Also works for entire file.

# sorting
Performs ascendent or descendent sorting of entire data by one selected numeric category. Returns result as TXT.
  
# top_3 
Returns all information about 3 smallest or largest values in the selected column. Returns result as TXT.

# numeric_columns_list
Makes a list of names of columns that contain only numeric values. Columns with str,bool etc are excluded. 

## Messeges
Contains functions for most of the messages returning in terminal during running

## Plots
Contains only **histogram_of_selected_subject** function. Works only when some columns contain 'score' in their name, otherwise stops the run. Makes a histogram of achivements for selected subject, returns result as PNG. Answers the question **How achievements in chosen subject are distributed through the students?**

### WHAT TO IMROVE
-- some fragments in different functions are repeated and can be replaced with another simple function
-- code is quite nested and can be simplified overall
-- a lot of functions for general and more specific analysis can be added

### HOW TO RUN

git clone https://github.com/tetiana-nalyvkina/programming-basics.git
cd programming-basics/my_final_project
cd scripts
python3 main.py

One script will tell you everything, file in **data/** can be changed