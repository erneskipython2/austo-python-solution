# Great Learning - Foundations of Data driven Decision Making
# Steps I followed to automate in MAC M1
**Student**: Erneski Coronado

## Install python in mac

    brew install python

## Get python home

    which python3

## Configure python path

    nano ~/.zprofile
    export PATH="/Library/Frameworks/Python.framework/Versions/3.11/bin/python3:$PATH"

## Init Env

    python -m venv venv
    source venv/bin/activate

## Install libs
    
    pip install pandas seaborn matplotlib

## Create automated script based on provided resources

   generate_report_assets.py
   python3 generate_report_assets.py
   python3 generate_profiles_chart.py

## Transition from Jupyter Notebook to Automated Python Script

Initially, the data analysis was performed interactively using a Jupyter notebook. This allowed for step-by-step exploration, visualization, and manual code execution, which is ideal for learning and experimentation.

After validating the analysis workflow in the notebook, the process was translated into the automated Python script `generate_report_assets.py`. This script consolidates all steps into a single, repeatable pipeline that:

- Loads the dataset
- Performs all analyses (overview, univariate, multivariate)
- Generates CSV summaries and visualizations
- Organizes outputs in a structured folder

### Why Automation is Better
- Saves time by eliminating manual steps
- Ensures consistency and reproducibility
- Makes it easy to regenerate assets for new data
- Reduces the risk of errors from manual execution
- Suitable for production and business reporting

This approach combines the flexibility of notebooks for prototyping with the efficiency of scripts for automation.



