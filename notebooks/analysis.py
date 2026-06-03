import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="Marketing Funnel Dashboard", layout="wide")

st.title("Marketing Funnel & Conversion Performance Analysis")
st.markdown("**Future Interns - Task 3 | Esona2005**")

# Card style
st.markdown("""
<style>
.glass {
    background: #EEF2F5;
    border-radius: 16px;
    padding: 20px 24px;
    margin-top: 12px;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
    border: 1px solid #dde3ea;
}
.glass p { margin: 7px 0; font-size: 14px; color: #3a3a3a; }
.glass ul { margin: 6px 0; padding-left: 20px; }
.glass li { margin: 6px 0; font-size: 14px; color: #3a3a3a; }
.glass-accent-ice { border-left: 5px solid #A8DADC; }
.glass-accent-blue { border-left: 5px solid #BFD7EA; }
.glass-accent-lavender { border-left: 5px solid #CDB4DB; }
.glass-accent-sage { border-left: 5px solid #CFE8D5; }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/bank-additional-full.csv', sep=';')
    df['converted'] = df['y'].map({'yes': 1, 'no': 0})
    return df

df = load_data()

def format_number(value):
    return f"{value:,.0f}".replace(",", " ")

# KPI Cards
total_contacts = len(df)
total_converted = df['converted'].sum()
conversion_rate = total_converted / total_contacts * 100
avg_calls = df['campaign'].mean()
avg_duration = df['duration'].mean() / 60

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Contacts", format_number(total_contacts))
col2.metric("Total Conversions", format_number(total_converted))
col3.metric("Overall Conversion Rate", f"{conversion_rate:.1f}%")
col4.metric("Avg Calls per Contact", f"{avg_calls:.1f}")
col5.metric("Avg Call Duration", f"{avg_duration:.1f} min")

st.divider()

# Funnel Chart
st.subheader("Marketing Funnel Overview")

contacted = total_contacts
interested = df[df['duration'] > 120].shape[0]
converted = total_converted

funnel_data = pd.DataFrame({
    'Stage': ['Contacted', 'Engaged (Call > 2 min)', 'Converted (Subscribed)'],
    'Count': [contacted, interested, converted]
})

fig1 = go.Figure(go.Funnel(
    y=funnel_data['Stage'],
    x=funnel_data['Count'],
    textinfo='value+percent initial',
    marker=dict(color=['#A8DADC', '#BFD7EA', '#CFE8D5'])
))
fig1.update_layout(title='Customer Conversion Funnel')
st.plotly_chart(fig1, width='stretch', key="fig1")

st.markdown("""
<div class="glass glass-accent-ice">
    <ul>
        <li>A significant drop-off occurs between initial contact and meaningful engagement, highlighting the importance of call quality and timing.</li>
        <li>Only a small fraction of contacted customers ultimately convert, which is typical for telemarketing campaigns but indicates room for targeting improvement.</li>
        <li>Improving the quality of leads before contact could significantly increase the engaged-to-converted ratio.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Conversion by Channel
st.subheader("Conversion by Contact Channel")
col1, col2 = st.columns(2)

with col1:
    contact_conv = df.groupby('contact')['converted'].mean().reset_index()
    contact_conv['Conversion Rate (%)'] = contact_conv['converted'] * 100
    fig2 = px.bar(contact_conv, x='contact', y='Conversion Rate (%)',
                  title='Conversion Rate by Contact Type',
                  color='contact',
                  color_discrete_map={'cellular': '#A8DADC', 'telephone': '#CDB4DB'})
    fig2.update_layout(xaxis_title="Contact Type", yaxis_title="Conversion Rate (%)",
                       yaxis_range=[0, 30], showlegend=False)
    fig2.update_traces(hovertemplate='Contact: %{x}<br>Conversion Rate: %{y:.1f}%<extra></extra>')
    st.plotly_chart(fig2, width='stretch', key="fig2")

with col2:
    contact_counts = df.groupby('contact')['converted'].agg(['sum', 'count']).reset_index()
    contact_counts.columns = ['Contact', 'Converted', 'Total']
    contact_counts['Not Converted'] = contact_counts['Total'] - contact_counts['Converted']
    fig3 = px.bar(contact_counts, x='Contact', y=['Converted', 'Not Converted'],
                  title='Conversions vs Non-Conversions by Contact Type',
                  barmode='stack',
                  color_discrete_map={'Converted': '#CFE8D5', 'Not Converted': '#D98C8C'})
    fig3.update_layout(xaxis_title="Contact Type", yaxis_title="Number of Contacts")
    st.plotly_chart(fig3, width='stretch', key="fig3")

st.markdown("""
<div class="glass glass-accent-blue">
    <ul>
        <li>Cellular contacts convert at a significantly higher rate than telephone contacts, suggesting mobile outreach is a more effective channel.</li>
        <li>Shifting campaign budget toward cellular outreach could improve overall conversion rates without increasing total contact volume.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Conversion by Month
st.subheader("Conversion Trends Over Time")
col1, col2 = st.columns(2)

with col1:
    month_order = ['jan', 'feb', 'mar', 'apr', 'may', 'jun',
                   'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
    month_conv = df.groupby('month')['converted'].mean().reset_index()
    month_conv['Conversion Rate (%)'] = month_conv['converted'] * 100
    month_conv['month'] = pd.Categorical(month_conv['month'], categories=month_order, ordered=True)
    month_conv = month_conv.sort_values('month')
    fig4 = px.line(month_conv, x='month', y='Conversion Rate (%)',
                   title='Conversion Rate by Month',
                   markers=True, color_discrete_sequence=['#A8DADC'])
    fig4.update_layout(xaxis_title="Month", yaxis_title="Conversion Rate (%)",
                       yaxis_range=[0, 60])
    st.plotly_chart(fig4, width='stretch', key="fig4")

with col2:
    day_order = ['mon', 'tue', 'wed', 'thu', 'fri']
    day_conv = df.groupby('day_of_week')['converted'].mean().reset_index()
    day_conv['Conversion Rate (%)'] = day_conv['converted'] * 100
    day_conv['day_of_week'] = pd.Categorical(day_conv['day_of_week'], categories=day_order, ordered=True)
    day_conv = day_conv.sort_values('day_of_week')
    fig5 = px.bar(day_conv, x='day_of_week', y='Conversion Rate (%)',
                  title='Conversion Rate by Day of Week',
                  color='Conversion Rate (%)',
                  color_continuous_scale=[[0, '#EEF2F5'], [1, '#6BAEB2']],
                  range_color=[0, 20])
    fig5.update_layout(xaxis_title="Day of Week", yaxis_title="Conversion Rate (%)",
                       yaxis_range=[0, 20])
    st.plotly_chart(fig5, width='stretch', key="fig5")

st.markdown("""
<div class="glass glass-accent-lavender">
    <ul>
        <li>Conversion rates peak in March, September, October and December, suggesting seasonal patterns in customer receptiveness.</li>
        <li>May has the highest contact volume but one of the lowest conversion rates, indicating inefficient resource allocation during that month.</li>
        <li>Thursday and Wednesday tend to yield slightly better conversion rates, suggesting mid-week is the optimal time to contact leads.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Conversion by Job & Education
st.subheader("Conversion by Customer Profile")
col1, col2 = st.columns(2)

with col1:
    job_conv = df.groupby('job')['converted'].mean().reset_index()
    job_conv['Conversion Rate (%)'] = job_conv['converted'] * 100
    job_conv = job_conv.sort_values('Conversion Rate (%)', ascending=True)
    fig6 = px.bar(job_conv, x='Conversion Rate (%)', y='job', orientation='h',
                  title='Conversion Rate by Job Type',
                  color='Conversion Rate (%)',
                  color_continuous_scale=[[0, '#EEF2F5'], [1, '#5A9EA3']],
                  range_color=[0, 40])
    fig6.update_layout(xaxis_title="Conversion Rate (%)", yaxis_title="Job Type",
                       xaxis_range=[0, 40])
    st.plotly_chart(fig6, width='stretch', key="fig6")

with col2:
    edu_conv = df.groupby('education')['converted'].mean().reset_index()
    edu_conv['Conversion Rate (%)'] = edu_conv['converted'] * 100
    edu_conv = edu_conv.sort_values('Conversion Rate (%)', ascending=True)
    fig7 = px.bar(edu_conv, x='Conversion Rate (%)', y='education', orientation='h',
                  title='Conversion Rate by Education Level',
                  color='Conversion Rate (%)',
                  color_continuous_scale=[[0, '#EEF2F5'], [1, '#9B6FAB']],
                  range_color=[0, 30])
    fig7.update_layout(xaxis_title="Conversion Rate (%)", yaxis_title="Education Level",
                       xaxis_range=[0, 30])
    st.plotly_chart(fig7, width='stretch', key="fig7")

st.markdown("""
<div class="glass glass-accent-sage">
    <ul>
        <li>Retired individuals and students convert at the highest rates, likely due to greater financial flexibility and interest in savings products.</li>
        <li>University-educated customers show stronger conversion rates, suggesting education level correlates with receptiveness to financial products.</li>
        <li>Blue-collar workers and service industry employees show lower conversion rates and may require different messaging or product positioning.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Previous Campaign Outcome
st.subheader("Impact of Previous Campaign Outcome")
col1, col2 = st.columns(2)

with col1:
    poutcome_conv = df.groupby('poutcome')['converted'].mean().reset_index()
    poutcome_conv['Conversion Rate (%)'] = poutcome_conv['converted'] * 100
    fig8 = px.bar(poutcome_conv, x='poutcome', y='Conversion Rate (%)',
                  title='Conversion Rate by Previous Campaign Outcome',
                  color='poutcome',
                  color_discrete_map={
                      'success': '#CFE8D5',
                      'failure': '#D98C8C',
                      'nonexistent': '#F3E9B5'
                  })
    fig8.update_layout(xaxis_title="Previous Outcome", yaxis_title="Conversion Rate (%)",
                       yaxis_range=[0, 70], showlegend=False)
    st.plotly_chart(fig8, width='stretch', key="fig8")

with col2:
    call_conv = df.groupby('campaign')['converted'].mean().reset_index()
    call_conv['Conversion Rate (%)'] = call_conv['converted'] * 100
    call_conv = call_conv[call_conv['campaign'] <= 10]
    fig9 = px.line(call_conv, x='campaign', y='Conversion Rate (%)',
                   title='Conversion Rate by Number of Calls Made',
                   markers=True, color_discrete_sequence=['#BFD7EA'])
    fig9.update_layout(xaxis_title="Number of Calls", yaxis_title="Conversion Rate (%)",
                       yaxis_range=[0, 30])
    st.plotly_chart(fig9, width='stretch', key="fig9")

st.markdown("""
<div class="glass glass-accent-ice">
    <ul>
        <li>Customers who succeeded in a previous campaign convert at dramatically higher rates, confirming that past behaviour is a strong predictor of future conversion.</li>
        <li>Conversion rates decline sharply after the first call, suggesting that repeated contact has diminishing returns and may even deter potential customers.</li>
        <li>Prioritising re-engagement of previously successful contacts is likely to be one of the highest-ROI strategies available.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Call Duration Analysis
st.subheader("Call Duration & Conversion")
col1, col2 = st.columns(2)

with col1:
    df['DurationGroup'] = pd.cut(df['duration'],
                                  bins=[0, 60, 120, 300, 600, 3000],
                                  labels=['< 1 min', '1-2 min', '2-5 min', '5-10 min', '10+ min'])
    dur_conv = df.groupby('DurationGroup', observed=True)['converted'].mean().reset_index()
    dur_conv['Conversion Rate (%)'] = dur_conv['converted'] * 100
    fig10 = px.bar(dur_conv, x='DurationGroup', y='Conversion Rate (%)',
                   title='Conversion Rate by Call Duration',
                   color='Conversion Rate (%)',
                   color_continuous_scale=[[0, '#EEF2F5'], [1, '#5A9EA3']],
                   range_color=[0, 80])
    fig10.update_layout(xaxis_title="Call Duration", yaxis_title="Conversion Rate (%)",
                        yaxis_range=[0, 80])
    st.plotly_chart(fig10, width='stretch', key="fig10")

with col2:
    fig11 = px.box(df, x=df['converted'].map({1: 'Converted', 0: 'Not Converted'}),
                   y='duration',
                   title='Call Duration Distribution by Conversion Status',
                   color=df['converted'].map({1: 'Converted', 0: 'Not Converted'}),
                   color_discrete_map={'Converted': '#CFE8D5', 'Not Converted': '#D98C8C'})
    fig11.update_layout(xaxis_title="Conversion Status", yaxis_title="Call Duration (seconds)")
    st.plotly_chart(fig11, width='stretch', key="fig11")

st.markdown("""
<div class="glass glass-accent-sage">
    <ul>
        <li>Longer call durations are strongly associated with higher conversion rates. This suggests that customer engagement during conversations is an important indicator of conversion likelihood, rather than call length being a direct cause of conversion.</li>
        <li>Very short calls (under 1 minute) almost never result in a conversion, suggesting these contacts are unlikely prospects.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.divider()

# Segment Explorer
st.subheader("Segment Explorer")

col1, col2, col3 = st.columns(3)
with col1:
    selected_contact = st.multiselect("Contact Type", df['contact'].unique(),
                                       default=list(df['contact'].unique()))
with col2:
    selected_month = st.multiselect("Month", month_order,
                                     default=month_order)
with col3:
    selected_job = st.multiselect("Job Type", df['job'].unique(),
                                   default=list(df['job'].unique()))

filtered = df[
    (df['contact'].isin(selected_contact)) &
    (df['month'].isin(selected_month)) &
    (df['job'].isin(selected_job))
]

seg_conversion = filtered['converted'].mean() * 100
seg_count = len(filtered)
seg_converted = filtered['converted'].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Segment Size", format_number(seg_count))
col2.metric("Segment Conversions", format_number(seg_converted))
col3.metric("Segment Conversion Rate", f"{seg_conversion:.1f}%",
            delta=f"{seg_conversion - conversion_rate:.1f}% vs overall")

st.divider()

# Recommendations
st.subheader("Key Recommendations")
st.markdown("""
<div class="glass glass-accent-ice">
    <p><strong>1. Prioritise Cellular Outreach</strong></p>
    <ul><li>Cellular contacts convert at significantly higher rates. Shift campaign resources away from telephone-based outreach toward mobile contact strategies.</li></ul>
    <p><strong>2. Focus on High-Converting Months</strong></p>
    <ul><li>March, September, October and December show the strongest conversion rates. Concentrate campaign activity during these periods for maximum ROI.</li></ul>
    <p><strong>3. Re-engage Previously Successful Contacts</strong></p>
    <ul><li>Customers who converted in previous campaigns are far more likely to convert again. Build a dedicated re-engagement pipeline for this segment.</li></ul>
    <p><strong>4. Limit Repeated Calls</strong></p>
    <ul><li>Conversion rates drop sharply after the first call. Set a maximum of 2-3 contact attempts per lead to avoid wasting resources and alienating prospects.</li></ul>
    <p><strong>5. Target High-Converting Profiles</strong></p>
    <ul><li>Retired individuals, students and university-educated customers convert at the highest rates. Tailor campaign targeting to prioritise these segments.</li></ul>
    <p><strong>6. Improve Call Quality</strong></p>
    <ul><li>Longer call durations are strongly associated with higher conversion rates. Invest in sales training to improve call engagement and extend productive conversation time.</li></ul>
</div>
""", unsafe_allow_html=True)

st.divider()
st.caption("Data Source: Bank Marketing Dataset (UCI Machine Learning Repository) | Future Interns Data Science & Analytics Internship")