# Car Price Predictor

A Streamlit app that estimates used car prices from vehicle details entered
by the user. I worked through this project as part of my ITOL AI Engineering
course, using the course starter code and supplied trained model.

## Skills used

- Built an interactive interface and handled user input in Streamlit.
- Used pandas to inspect and clean the training data in a Jupyter notebook.
- Worked with a scikit-learn prediction pipeline and loaded a saved model
  with joblib.
- Diagnosed compatibility issues and pinned the package versions needed
  to run the app.

## Run locally

Use Python 3.12. Open a terminal in the repository folder and run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run starter.py
```

Open the local URL printed in the terminal, enter the vehicle details
and run a prediction.

## Data source

[MarketCheck automotive data on Kaggle](https://www.kaggle.com/datasets/rupeshraundal/marketcheck-automotive-data-us-canada?select=ca-dealers-used.csv)

## Live app

Streamlit Community Cloud deployment pending.
