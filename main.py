from nba_api.stats.static import teams
from nba_api.stats.endpoints import teaminfocommon

teams = teams.get_teams()
team_names = [team['full_name'] for team in teams]

for team in teams:
    if team['full_name'] == 'Toronto Raptors':
        # print(team['id'])
        raptors_id = team['id']

team_info = teaminfocommon.TeamInfoCommon(raptors_id)
df = team_info.get_data_frames()[0]

wins = df.at[0,'W']
losses = df.at[0,'L']
rank = df.at[0,'CONF_RANK']
print(f'Wins: {wins}, Losses: {losses}, Rank: {rank}')