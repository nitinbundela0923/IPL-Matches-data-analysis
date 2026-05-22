import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ipl = pd.read_csv("https://github.com/nitinbundela0923/IPL-Matches-data-analysis/blob/main/matches.csv")
ipl

"""Cleaning the data**"""

ipl.fillna({"umpire3":ipl["umpire3"].mode()[0],
            "umpire2":ipl["umpire2"].mode()[0],
            "umpire1":ipl["umpire1"].mode()[0]},inplace=True)

ipl.fillna({"city":"Indore","winner":"normal"},inplace = True)
ipl.fillna({"player_of_match":ipl["player_of_match"].mode()[0]},inplace = True)

"""Visualizations
IPL Match Per Season
"""

j = list(ipl['season'].value_counts().sort_index())
l = list(ipl['season'].value_counts().sort_index().keys())
fig, ax = plt.subplots(1, 2, figsize=(13,6))

ax[0].bar(l, j, edgecolor='black', color='royalblue')
ax[0].set_title("IPL Matches Per Season - Bar Chart",fontsize=16, fontweight='bold')
ax[0].set_xlabel("Season", fontsize=12)
ax[0].set_ylabel("Number of Matches", fontsize=12)
ax[0].grid(axis='y', linestyle='--', alpha=0.5)
ax[0].tick_params(axis='x', rotation=45)


ax[1].plot(l, j, color='crimson',marker='o',linewidth=3)
ax[1].set_title("IPL Matches Per Season - Line Chart",fontsize=16, fontweight='bold')
ax[1].set_xlabel("Season", fontsize=12)
ax[1].set_ylabel("Number of Matches", fontsize=12)
ax[1].grid(axis='y', linestyle='--', alpha=0.5)
ax[1].tick_params(axis='x', rotation=45)


plt.tight_layout()
plt.show()

"""Top 10 IPL Teams by Wins"""

top_teams = ipl['winner'].value_counts().head(10)
fig, ax = plt.subplots(1, 2, figsize=(16,6))
fig.suptitle("Top 10 Most Successful IPL Teams by Total Match Wins",fontsize=20,fontweight='bold')

colors = plt.cm.Set3.colors
ax[0].barh(top_teams.index,top_teams.values,color=colors,edgecolor='black')
ax[0].set_xlabel("Number of Wins", fontsize=12)
ax[0].set_ylabel("Teams", fontsize=12)
ax[0].grid(axis='x', linestyle='--', alpha=0.5)
ax[0].invert_yaxis()

colors = plt.cm.Set3.colors
ax[1].pie(top_teams.values,labels=top_teams.index,autopct='%1.1f%%',colors=colors,wedgeprops={'edgecolor': 'black'})

plt.tight_layout()
plt.show()

"""Toss Winner and Decision Analysis"""

toss_analysis = pd.crosstab(ipl['toss_winner'],ipl['toss_decision'])
toss_analysis

toss_analysis = pd.crosstab(ipl['toss_winner'],ipl['toss_decision'])
toss_analysis.plot(kind='bar',stacked=True,figsize=(14,7),color=['royalblue', 'darkorange'],edgecolor='black')
plt.title("Toss Winner and Decision Analysis",fontsize=20,fontweight='bold')
plt.xlabel("Teams", fontsize=14)
plt.ylabel("Count", fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.legend(title="Toss Decision")
plt.tight_layout()
plt.show()

"""Top Performers by Player of the match Awards"""

top_players = ipl['player_of_match'].value_counts().head(10)
plt.figure(figsize=(12,6))
bars = plt.barh(top_players.index,top_players.values,color='teal',edgecolor='black')
plt.title("Top Performers by Player of the Match Awards",fontsize=18,fontweight='bold')
plt.xlabel("Awards")
plt.ylabel("Players")
plt.grid(axis='x', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()

"""Top 5 Stadiums and Cities Hosting Most IPL Matches"""

top_stadiums = ipl['venue'].value_counts().head(5)
top_cities = ipl['city'].value_counts().head(5)
fig, ax = plt.subplots(1, 2, figsize=(18,10))

ax[0].bar(top_stadiums.index,top_stadiums.values,color='royalblue',edgecolor='black')
ax[0].set_title("Top 5 Stadiums Hosting Most IPL Matches",fontsize=16,fontweight='bold')
ax[0].set_xlabel("Stadiums", fontsize=12)
ax[0].set_ylabel("Matches", fontsize=12)
ax[0].tick_params(axis='x', rotation=45)
ax[0].grid(axis='y', linestyle='--', alpha=0.4)


ax[1].bar(top_cities.index,top_cities.values,color='darkorange',edgecolor='black')
ax[1].set_title("Top 5 Cities Hosting Most IPL Matches",fontsize=16,fontweight='bold')
ax[1].set_xlabel("Cities", fontsize=12)
ax[1].set_ylabel("Matches", fontsize=12)
ax[1].tick_params(axis='x', rotation=45)
ax[1].grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.show()

"""Win by Runs vs Win by Wickets"""

win_types = {'Win by Runs': (ipl['win_by_runs'] > 0).sum(),'Win by Wickets': (ipl['win_by_wickets'] > 0).sum()}
plt.figure(figsize=(8,8))
colors = ['crimson', 'gold']
plt.pie(win_types.values(),labels=win_types.keys(),colors=colors,autopct='%1.1f%%',startangle=90,wedgeprops={'edgecolor':'black'})
plt.title("Win by Runs vs Win by Wickets",fontsize=20,fontweight='bold')
plt.tight_layout()
plt.legend()
plt.show()

"""Home Ground Advantages Analysis"""

home_wins = ipl['winner'].value_counts().head(10)
plt.figure(figsize=(12,6))
plt.plot(home_wins.index,home_wins.values,marker='o',linewidth=3,color='teal')
for x, y in zip(home_wins.index, home_wins.values):
    plt.text(x,y + 1,str(y),ha='center',fontsize=10,fontweight='bold')
plt.title("Home Ground Advantage Analysis",fontsize=20,fontweight='bold')
plt.xlabel("Teams", fontsize=14)
plt.ylabel("Home Wins", fontsize=14)
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()

"""Toss Winner and Match Decision"""

toss_analysis = pd.crosstab(ipl['toss_winner'],ipl['toss_decision'])
plt.figure(figsize=(8,6))
box = plt.boxplot(toss_analysis.values,patch_artist=True)
box['boxes'][0].set_facecolor('mediumslateblue')
box['boxes'][1].set_facecolor('springgreen')
plt.xticks([1, 2], ['Bat First', 'Field First'])
plt.title("Toss Winner and Match Decision",fontsize=18,fontweight='bold')
plt.ylabel("Count", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()

"""Match Outcome Distribution"""

match_result = ipl['result'].value_counts()
plt.figure(figsize=(8,6))
bars = plt.barh(match_result.index,match_result.values,color=['mediumslateblue', 'springgreen', 'crimson'],edgecolor='black')
plt.title("Match Outcome Distribution",fontsize=18,fontweight='bold')
plt.xlabel("Match Result", fontsize=12)
plt.ylabel("Count", fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.4)
plt.tight_layout()
plt.show()
