# Kenyan Supermarket Sales Dashboard

A Streamlit + Plotly dashboard for the OUK Module 6 mini-project.

## Files
- `app.py` — dashboard application
- `supermarket_sales.csv` — simulated Kenyan supermarket transactions
- `requirements.txt` — Python dependencies

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

## Deploy using Streamlit Community Cloud
1. Create a GitHub repository and upload all three files.
2. Sign in to Streamlit Community Cloud using your GitHub account.
3. Select **Create app**, choose the repository, branch, and `app.py`.
4. Deploy and wait for the public app URL.
5. Open the URL in a private/incognito browser window to confirm it is accessible.
6. Submit that public URL in the OUK SOMAS assignment.

## Dataset
The included data is simulated for learning and demonstration. It contains transaction dates, Kenyan branches, product categories, products, quantities, prices, discounts, sales in KES, and payment methods. The dashboard also accepts a CSV upload with the same required columns.
