def further_analysis_intro_messege():
    import sys
    while True:
        print("Do you want to perform further analysis on the DataFrame? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            return
        elif response == "no" or response == "n":
            sys.exit("Got ya! Come later with other data anyway")
        else:
            print("Please enter 'yes' or 'no'")

def further_analysis_choice_messege():
    from questions import numeric_columns_list
    numeric_columns = numeric_columns_list()
    print('Select column for analysis (for full analysis enter "all"):')
    for column in numeric_columns:
        print(column)
    selected_column = input().strip().lower()
    return selected_column

def sorting_choice_messege():
    from questions import numeric_columns_list
    numeric_columns = numeric_columns_list()
    print('Select column for analysis sorting by:')
    for column in numeric_columns:
        print(column)
    selected_column = input().strip().lower()
    return selected_column

def score_intro_messege():
    import sys
    while True:
        print("Do you want to perform further analysis on the DataFrame(building plots)? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            return
        elif response == "no" or response == "n":
            sys.exit("Come later for more detailed analysis!")
        else:
            print("Please enter 'yes' or 'no'")

def score_choice_messege():
    from load_data import open_data
    import sys
    df = open_data()
    score_columns = [col for col in df.select_dtypes(include="number").columns if "score" in col]
    if len(score_columns) == 0:
        sys.exit("No columns containing 'score' in the name, check the CSV file and rename columns if needed")
    else:
        print('Choose the subject:')
        for column in score_columns:
         print(column)
    selected_column = input().strip().lower()
    return selected_column

def sorting_intro_messege():
    from questions import sorting
    while True:
        print("Do you want to perform sorting on the DataFrame? (yes/no)")
        response = input().strip().lower()
        if response =="yes" or response == "y":
            sorting()
        elif response == "no" or response == "n":
            return
        else:
            print("Please enter 'yes' or 'no'")

def further_analysis_inv_input_messege():
    print('Invalid input. Please try again.')

def statistics_again_messege():
    from questions import statistics
    while True:
        print("Do you want to perform analysis on the other columns? (yes/no)")
        response = input().strip().lower()
        if response =="no" or response == "n":
            return
        elif response == "yes" or response == "y":
            statistics()
        else:
            print("Please enter 'yes' or 'no'")

def top_3_messege():
    from questions import top_3
    while True:
        print("Show data for top 3 values? (yes/no)")
        response = input().strip().lower()
        if response == 'yes' or response =='y':
            top_3()
        elif response == "no" or response == 'n':
            return
        else:
            print("Please enter 'yes' or 'no'")
    