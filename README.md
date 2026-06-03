# Marketing Funnel & Conversion Performance Analysis
**Future Interns Data Science & Analytics Internship — Task 3**

## Overview
This project analyses a bank telemarketing campaign dataset to identify conversion drop-offs, channel performance, and opportunities to improve lead-to-customer conversion. The findings are presented through an interactive dashboard built with Streamlit and Plotly.

## Dataset
- **Source:** Bank Marketing Dataset (UCI Machine Learning Repository)
- **Records:** 41,188 contacts
- **Features:** Demographics, contact type, campaign details, call duration, previous campaign outcome, and subscription status

## Funnel Adaptation
Because the dataset does not contain website visitor data, the marketing funnel was adapted to reflect the telemarketing campaign structure:
- **Contacted** → **Engaged** (call duration > 2 minutes) → **Converted** (subscribed to term deposit)

## Dashboard Features
- Total Contacts, Conversions, Conversion Rate, Avg Calls and Avg Call Duration KPIs
- Marketing Funnel Overview
- Conversion by Contact Channel
- Conversion Trends by Month and Day of Week
- Conversion by Job Type and Education Level
- Impact of Previous Campaign Outcome
- Call Duration & Conversion Analysis
- Segment Explorer
- Key Recommendations

## Tools Used
- Python
- Pandas
- Plotly
- Streamlit

## How to Run
1. Clone the repository
2. Install dependencies: pip install pandas plotly streamlit
3. Run the dashboard: streamlit run notebooks/analysis.py

## Author
Esona2005
