import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def generate_profile_visualizations(input_csv_path='car_profiles_subset.csv', output_dir='Austo_Report_Assets_Final'):
    """
    Generates a comprehensive dashboard visualization for car profiles.

    Args:
        input_csv_path (str): Path to the car profiles subset CSV.
        output_dir (str): The main directory to save the output.
    """
    print(f"Loading profile data from '{input_csv_path}'...")
    if not os.path.exists(input_csv_path):
        print(f"Error: Input file not found at '{input_csv_path}'.")
        return

    df = pd.read_csv(input_csv_path)
    sns.set_style("whitegrid")
    print("Data loaded. Generating profile dashboard...")

    # --- Create a 2x2 grid for our plots ---
    fig, axes = plt.subplots(2, 2, figsize=(20, 16))
    fig.suptitle('Comprehensive Car Buyer Profiles Dashboard', fontsize=24, y=1.02)

    # --- Plot 1: Price Distribution by Make ---
    sns.boxplot(ax=axes[0, 0], data=df, x='Make', y='Price', palette='viridis')
    axes[0, 0].set_title('Profile 1: Price by Car Type', fontsize=16)
    axes[0, 0].set_xlabel('Car Make', fontsize=12)
    axes[0, 0].set_ylabel('Price ($)', fontsize=12)
    axes[0, 0].tick_params(axis='x', labelsize=12)

    # --- Plot 2: Age Distribution by Make ---
    sns.boxplot(ax=axes[0, 1], data=df, x='Make', y='Age', palette='viridis')
    axes[0, 1].set_title('Profile 2: Age by Car Type', fontsize=16)
    axes[0, 1].set_xlabel('Car Make', fontsize=12)
    axes[0, 1].set_ylabel('Customer Age', fontsize=12)
    axes[0, 1].tick_params(axis='x', labelsize=12)

    # --- Plot 3: Total Salary Distribution by Make ---
    sns.boxplot(ax=axes[1, 0], data=df, x='Make', y='Total_salary', palette='viridis')
    axes[1, 0].set_title('Profile 3: Total Household Income by Car Type', fontsize=16)
    axes[1, 0].set_xlabel('Car Make', fontsize=12)
    axes[1, 0].set_ylabel('Total Salary ($)', fontsize=12)
    axes[1, 0].tick_params(axis='x', labelsize=12)

    # --- Plot 4: Profession Distribution by Make ---
    sns.countplot(ax=axes[1, 1], data=df, x='Make', hue='Profession', palette='plasma')
    axes[1, 1].set_title('Profile 4: Profession by Car Type', fontsize=16)
    axes[1, 1].set_xlabel('Car Make', fontsize=12)
    axes[1, 1].set_ylabel('Number of Customers', fontsize=12)
    axes[1, 1].tick_params(axis='x', labelsize=12)
    axes[1, 1].legend(title='Profession', fontsize=12)

    # --- Final Touches and Saving ---
    plt.tight_layout(rect=[0, 0.03, 1, 0.98]) # Adjust layout to make room for suptitle

    # Define the output path and save the figure
    output_path = os.path.join(output_dir, '5_Car_Profiles_Dashboard')
    os.makedirs(output_path, exist_ok=True)
    final_image_path = os.path.join(output_path, 'car_profiles_dashboard.png')
    
    plt.savefig(final_image_path)
    plt.close()

    print(f"\nDashboard visualization successfully saved to:\n{final_image_path}")


if __name__ == '__main__':
    # Assuming the script is run from the same directory where Austo_Report_Assets_Final is located
    # and the car_profiles_subset.csv is inside the '4_Car_Profiles_Data' subdirectory.
    profiles_csv = os.path.join('Austo_Report_Assets_Final', '4_Car_Profiles_Data', 'car_profiles_subset.csv')
    generate_profile_visualizations(input_csv_path=profiles_csv, output_dir='Austo_Report_Assets_Final')

