import pandas as pd
import numpy as np
players=pd.read_csv("ipl_players.csv")
scores=pd.read_csv("ipl_innings.csv")
prior=[]

for _, player in players.iterrows():
    runs=int(scores.loc[scores['player_id']== player['player_id'],'runs'].sum())
    prior.append((player['team'],player['player_id'],player['player_name'],runs))

#print(prior)
req=pd.DataFrame(prior,columns=['team','player_id','player_name','runs'])
res=(req.groupby(['team'])).max()

print(res)
