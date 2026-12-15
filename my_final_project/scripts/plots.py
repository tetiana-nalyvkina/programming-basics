def histogram_of_selected_subject(): #visualisation of grades for selected subject
    import matplotlib.pyplot as plt
    from messeges import further_analysis_inv_input_messege, score_choice_messege 
    import pandas as pd
    from load_data import open_data
         
    df = open_data()
    score_columnns = [col for col in df.select_dtypes(include="number").columns if "score" in col]
         
    while True:
        selected_column = score_choice_messege()
        if selected_column in score_columnns:
            break
        else:
           further_analysis_inv_input_messege()
    
    fig, ax = plt.subplots()            
    ax.hist(df[selected_column])  
    ax.set_xlabel("Grade")   
    ax.set_ylabel("Number of students")
    ax.set_title(f"Student performance {selected_column}")
    fig.savefig(f"results/performance_{selected_column}",dpi=300)
    print("Check 'resuls' directory for the result")
