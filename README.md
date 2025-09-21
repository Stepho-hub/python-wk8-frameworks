# Frameworks_Assignment

This project explores a **sampled version of the CORD-19 metadata dataset** and builds a simple Streamlit application.

## 📂 Repo Structure
Frameworks_Assignment/
│── data/
│ └── metadata_sample.csv # extracted dataset (provided by you)

│── app/
│ └── streamlit_app.py # Streamlit app for interactive exploration
  └── metadata_sample.csv # extracted dataset
  └──launch_streamlit.bat 

│── figures/
│ └── publication by year.png
  └── top journals.png
  └──top sources of papers.png
  └──word cloud of titles.png

│── requirements.txt # Python dependencies
│── README.md # Project overview
│── cord19_analysis.py



## 🚀 How to Run
1. Open and run `/cord19_analysis.py`.  
   - It will analyze and visualize the dataset.  

2. Run the Streamlit app:
   ```bash
   streamlit run app/streamlit_app.py or
   by running launch_stremlit.bat file in folder app/launch_streamlit.bat.

🛠 Requirements
Install dependencies:
pip install -r requirements.txt

📊 Features
Data exploration (missing values, types, stats)
Clean & preprocess metadata
Visualizations: publications over time, top journals, sources, word cloud
Streamlit app with interactive filters

**** END ****. ---
