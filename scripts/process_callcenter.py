import pandas as pd
df=pd.read_csv("./data/Call-Center-Dataset.csv")

# 1. top 5 agent handled the most calls ?
top_agents = df['Agent'].value_counts().head(5)
print("Top 5 agents who handled the most calls:\n", top_agents)
top_agents_df = top_agents.reset_index()
top_agents_df.columns = ['Agent', 'Number of Calls']
top_agents_df.to_csv("./reports/exports/top_agents.csv", index=False)

# 2.top 5 topics with highest number of calls ?
top_topics = df['Topic'].value_counts().head(5)
print("Top 5 topics with highest number of calls:\n", top_topics)
top_topics_df = top_topics.reset_index()
top_topics_df.columns = ['Topic', 'Number of Calls']
top_topics_df.to_csv("./reports/exports/top_topics.csv", index=False)

# 3.top 5 agents with highest customer satisfaction rating ?
top_satisfaction_agents = df.groupby('Agent')['Satisfaction rating'].mean().sort_values(ascending=False).head(5)
print("Top 5 agents with highest customer satisfaction rating:\n", top_satisfaction_agents)
top_satisfaction_agents_df = top_satisfaction_agents.reset_index()
top_satisfaction_agents_df.columns = ['Agent', 'Average Satisfaction Rating']
top_satisfaction_agents_df.to_csv("./reports/exports/top_satisfaction_agents.csv", index=False)

# 4.who agents resolved the most calls ?
resolved_calls = df[df['Resolved'] == 'Y']
top_resolving_agents = resolved_calls['Agent'].value_counts().head(5)
print("Top 5 agents who resolved the most calls:\n", top_resolving_agents)
top_resolving_agents_df = top_resolving_agents.reset_index()
top_resolving_agents_df.columns = ['Agent', 'Number of Resolved Calls']
top_resolving_agents_df.to_csv("./reports/exports/top_resolving_agents.csv", index=False)

# 5.top 3 months with highest number of calls ?
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
top_months = df['Month'].value_counts().head(3)
print("Top 3 months with highest number of calls:\n", top_months)
top_months_df = top_months.reset_index()
top_months_df.columns = ['Month', 'Number of Calls']
top_months_df.to_csv("./reports/exports/top_months.csv", index=False)















