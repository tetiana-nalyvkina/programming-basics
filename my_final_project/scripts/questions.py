def numeric_columns_list():
    import pandas as pd
    from load_data import open_data
    df = open_data()
    numeric_columns = df.select_dtypes(include="number").columns.to_list()
    return numeric_columns

def statistics():
    from messeges import further_analysis_choice_messege
    from messeges import further_analysis_inv_input_messege
    import pandas as pd
    from load_data import open_data

    df = open_data()
    numeric_columns = numeric_columns_list()

    while True:
        selected_column = further_analysis_choice_messege()

        if selected_column in numeric_columns or selected_column == "all":
            break
        else:
            further_analysis_inv_input_messege()
    if selected_column in numeric_columns:
        stats_selected = df[selected_column].describe().round(2)
        with open (f'results/Description_{selected_column}.txt', 'w') as out:
            out.write(f'Statistics for {selected_column}\n\n{stats_selected}')
            print("Please check the 'results' directory for the description (txt file)")
    elif selected_column == "all":
        stats_all = df.describe().round(2)
        with open (f'results/Full_description.txt', 'w') as out:
            out.write(f'Statistics for full numeric DataFrame\n\n{stats_all}')
            print("Please check the 'results' directory for the description (txt file)")

def sorting():
    from messeges import sorting_choice_messege
    from messeges import further_analysis_inv_input_messege
    import pandas as pd
    from load_data import open_data

    df = open_data()
    numeric_columns = numeric_columns_list()

    while True:
        selected_column = sorting_choice_messege()

        if selected_column in numeric_columns:
            break
        else:
            further_analysis_inv_input_messege()
    print ('Sort in ascending or descending order? (asc/desc)')
    while True:
        order = input().strip().lower()
        if order == "asc" or order == "a" or order == "desc" or order == "d":
            break
        else:
            further_analysis_inv_input_messege()
    if order == "asc" or order == "a":
        ted_df = df.sort_values(by=selected_column)
        with open (f'results/ascending_sorting_by_{selected_column}.txt', 'w') as out:
                    out.write(f"{ted_df}")
                    print("Please check the 'results' directory for the sorted data (txt file)")
    elif order == "desc" or order == "d":
            ted_desc = df.sort_values(by=selected_column,ascending=False)
            with open (f'results/descending_sorting_by_{selected_column}.txt', 'w') as out:
                        out.write(f"{ted_desc}")
                        print("Please check the 'results' directory for the sorted data (txt file)")

def top_3():
    from messeges import sorting_choice_messege, further_analysis_inv_input_messege
    import pandas as pd
    from load_data import open_data
     
    df = open_data()
    numeric_columns = numeric_columns_list()
     
    while True:
        selected_column = sorting_choice_messege()
     
        if selected_column in numeric_columns:
            break
        else:
            further_analysis_inv_input_messege()
    print ('3 largest or smallest values? (large/small)')
    while True:
        level = input().strip().lower()
        if level == "large" or level == "l" or level == "small" or level == "s":
            break
        else:
            further_analysis_inv_input_messege()
    if level == "large" or level == "l":
         largest = df.nlargest(3,selected_column)
         with open (f'results/data_for_3_largest_{selected_column}.txt', 'w') as out:
            out.write(f"Data for 3 largest values for {selected_column}\n{largest}")
            print("Please check the 'results' directory for the collected data (txt file)")
    elif level == "small" or level == 's':
         smallest = df.nsmallest(3,selected_column)
         with open (f'results/data_for_3_smallest_{selected_column}.txt', 'w') as out:
            out.write(f"Data for 3 smallest values for {selected_column}\n{smallest}")
            print("Please check the 'results' directory for the collected data (txt file)")
        



     
