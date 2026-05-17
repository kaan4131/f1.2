# F1 Strategy Simulator

This project is an F1 race strategy simulator that uses a Stacking Regressor architecture (Random Forest and Gradient Boosting) to predict race lap times and strategies. It includes a web dashboard built with Streamlit and automated generation of professional PowerPoint presentations.

## Features
- Lap time prediction using advanced machine learning models (Stacking Regressor)
- Interactive Streamlit dashboard for real-time visualization and parameter adjustment
- Automated generation of PowerPoint presentations with performance metrics and charts

## Setup

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the web dashboard:
   ```bash
   streamlit run app.py
   ```

3. Train the model manually (if needed):
   ```bash
   python train_model.py
   ```

4. Generate the presentation:
   ```bash
   python create_presentation.py
   ```
