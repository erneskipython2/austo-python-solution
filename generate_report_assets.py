import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def generate_report_assets_complete(input_csv_path='austo_automobile.csv'):
    """
    Analyzes the Austo automobile dataset and generates a full, structured set of
    CSV files and graphics for a business report.
    """
    # --- 0. Load Data and Initial Setup ---
    print(f"Loading data from '{input_csv_path}'...")
    if not os.path.exists(input_csv_path):
        print(f"Error: Input file not found at '{input_csv_path}'. Please place it in the same directory.")
        return

    df = pd.read_csv(input_csv_path)
    sns.set_style("whitegrid")
    print("Data loaded successfully.")

    # --- 1. Generate Data Overview CSV ---
    print("Generating Data Overview...")
    report_dir = 'Austo_Report_Assets_Complete'
    os.makedirs(report_dir, exist_ok=True)
    overview_path = os.path.join(report_dir, '1_Data_Overview')
    os.makedirs(overview_path, exist_ok=True)
    
    # (No changes in this section)
    records, columns = df.shape
    missing_values = df.isnull().sum().sum() == 0
    stats_snapshot = {
        'Age': [df['Age'].min(), df['Age'].max(), df['Age'].mean(), df['Age'].median()],
        'Total_salary': [df['Total_salary'].min(), df['Total_salary'].max(), df['Total_salary'].mean(), df['Total_salary'].median()],
        'Price': [df['Price'].min(), df['Price'].max(), df['Price'].mean(), df['Price'].median()]
    }
    stats_df = pd.DataFrame.from_dict(stats_snapshot, orient='index', columns=['Min', 'Max', 'Average', 'Median'])
    overview_data = {
        'Metric': ['Dimensions (Records)', 'Dimensions (Columns)', 'No Missing Values'],
        'Value': [records, columns, str(missing_values)]
    }
    overview_df = pd.DataFrame(overview_data)
    overview_df.to_csv(os.path.join(overview_path, 'data_overview_summary.csv'), index=False)
    stats_df.to_csv(os.path.join(overview_path, 'statistical_snapshot.csv'), index=True)
    print("-> Data Overview files created.")

    # --- 2. Univariate Analysis (UPDATED SECTION) ---
    print("Generating Univariate Analysis assets...")
    uni_dir = os.path.join(report_dir, '2_Univariate_Analysis')
    os.makedirs(uni_dir, exist_ok=True)
    
    # a) Car Types
    car_types_dir = os.path.join(uni_dir, 'a_distribution_of_car_types'); os.makedirs(car_types_dir, exist_ok=True)
    df['Make'].value_counts().reset_index().to_csv(os.path.join(car_types_dir, 'car_type_counts.csv'), index=False)
    plt.figure(); sns.countplot(data=df, x='Make', palette='viridis', order=df['Make'].value_counts().index).set_title('Distribution of Car Types'); plt.savefig(os.path.join(car_types_dir, 'car_type_distribution.png')); plt.close()
    
    # b) Age
    age_dir = os.path.join(uni_dir, 'b_distribution_of_age'); os.makedirs(age_dir, exist_ok=True)
    df[['Age']].to_csv(os.path.join(age_dir, 'age_data.csv'), index=False)
    plt.figure(); sns.histplot(df['Age'], kde=True, bins=20).set_title('Distribution of Customer Age'); plt.savefig(os.path.join(age_dir, 'age_distribution.png')); plt.close()
    
    # c) Profession
    profession_dir = os.path.join(uni_dir, 'c_distribution_of_profession'); os.makedirs(profession_dir, exist_ok=True)
    df['Profession'].value_counts().reset_index().to_csv(os.path.join(profession_dir, 'profession_counts.csv'), index=False)
    plt.figure(); sns.countplot(data=df, x='Profession', palette='plasma', order=df['Profession'].value_counts().index).set_title('Distribution of Profession'); plt.savefig(os.path.join(profession_dir, 'profession_distribution.png')); plt.close()
    
    # **NEW**: d) Distribution of Personal Loan
    personal_loan_dir = os.path.join(uni_dir, 'd_distribution_of_personal_loan')
    os.makedirs(personal_loan_dir, exist_ok=True)
    df['Personal_loan'].value_counts().reset_index().to_csv(os.path.join(personal_loan_dir, 'personal_loan_counts.csv'), index=False)
    plt.figure()
    sns.countplot(data=df, x='Personal_loan', palette='coolwarm', order=['No', 'Yes'])
    plt.title('Distribution of Personal Loan Status')
    plt.savefig(os.path.join(personal_loan_dir, 'personal_loan_distribution.png'))
    plt.close()

    # **NEW**: e) Distribution of House Loan
    house_loan_dir = os.path.join(uni_dir, 'e_distribution_of_house_loan')
    os.makedirs(house_loan_dir, exist_ok=True)
    df['House_loan'].value_counts().reset_index().to_csv(os.path.join(house_loan_dir, 'house_loan_counts.csv'), index=False)
    plt.figure()
    sns.countplot(data=df, x='House_loan', palette='coolwarm_r', order=['No', 'Yes'])
    plt.title('Distribution of House Loan Status')
    plt.savefig(os.path.join(house_loan_dir, 'house_loan_distribution.png'))
    plt.close()
    
    print("-> Univariate Analysis files created (including loans).")

    # --- 3. Multivariate Analysis ---
    print("Generating Multivariate Analysis assets (with Loans)...")
    multi_dir = os.path.join(report_dir, '3_Multivariate_Analysis')
    os.makedirs(multi_dir, exist_ok=True)
    
    # a) Correlation Matrix (including loans)
    corr_dir = os.path.join(multi_dir, 'a_correlation_matrix')
    os.makedirs(corr_dir, exist_ok=True)
    df_corr = df.copy()
    df_corr['Personal_loan'] = df_corr['Personal_loan'].replace({'Yes': 1, 'No': 0})
    df_corr['House_loan'] = df_corr['House_loan'].replace({'Yes': 1, 'No': 0})
    correlation_columns = ['Age', 'No_of_Dependents', 'Salary', 'Partner_salary', 'Total_salary', 'Price', 'Personal_loan', 'House_loan']
    corr_matrix = df_corr[correlation_columns].corr()
    corr_matrix.to_csv(os.path.join(corr_dir, 'correlation_matrix.csv'))
    plt.figure(figsize=(14, 10)); sns.heatmap(corr_matrix, annot=True, vmin=-1, vmax=1, fmt=".2f", cmap="Spectral"); plt.title('Correlation Matrix of Numerical and Loan Variables'); plt.savefig(os.path.join(corr_dir, 'correlation_heatmap_with_loans.png')); plt.close()

    # b) and c) Other multivariate plots
    price_dist_dir = os.path.join(multi_dir, 'b_price_distribution_by_make'); os.makedirs(price_dist_dir, exist_ok=True)
    df[['Make', 'Price']].to_csv(os.path.join(price_dist_dir, 'price_by_make_data.csv'), index=False)
    plt.figure(); sns.boxplot(data=df, x='Make', y='Price', palette='viridis').set_title('Car Price Distribution by Make'); plt.savefig(os.path.join(price_dist_dir, 'price_distribution_by_make.png')); plt.close()
    age_dist_dir = os.path.join(multi_dir, 'c_age_distribution_by_make'); os.makedirs(age_dist_dir, exist_ok=True)
    df[['Make', 'Age']].to_csv(os.path.join(age_dist_dir, 'age_by_make_data.csv'), index=False)
    plt.figure(); sns.boxplot(data=df, x='Make', y='Age', palette='viridis').set_title('Customer Age Distribution by Make'); plt.savefig(os.path.join(age_dist_dir, 'age_distribution_by_make.png')); plt.close()
    print("-> Multivariate Analysis files created.")

    # --- 4. Car Profile Data Subset ---
    print("Generating Car Profile data subset...")
    profile_dir = os.path.join(report_dir, '4_Car_Profiles_Data')
    os.makedirs(profile_dir, exist_ok=True)
    profile_cols = ['Make', 'Age', 'Profession', 'No_of_Dependents', 'Total_salary', 'Price']
    df[profile_cols].to_csv(os.path.join(profile_dir, 'car_profiles_subset.csv'), index=False)
    print("-> Car Profile data file created.")
    
    print("\nScript finished successfully!")
    print(f"All assets have been generated in the '{report_dir}' folder.")


if __name__ == '__main__':
    generate_report_assets_complete()

