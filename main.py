from nba_api.stats.static import teams
from nba_api.stats.endpoints import teaminfocommon
import random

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

if rank <= 3:
    messages = ["Already requesting time off work for the parade. I never doubted this team for a second.", "We are officially massive. Is Scottie Barnes the greatest to ever do it? Yes.", "Plan the route down University Ave. We’re winning it all and nobody can tell me otherwise."]
    cope = random.choice(messages)
elif rank <= 6:
    messages = ["We're 6th? Don't give me hope. I know exactly how this ends and I'm not ready for the heartbreak.", "It’s a trap. We’re one 3-game losing streak away from a 'fire the coach' Twitter space.", "Is this sustainable? Probably not. Am I going to get emotionally invested anyway? Of course."]
    cope = random.choice(messages)
elif rank <= 10:
    messages = ["Actually, the Play-In is a good experience for the young guys. It builds character.", "Stuck in the middle again. Not good enough to contend, not bad enough for a top pick. Help.", "I’m one more loss away from becoming a full-time 'Fire Everyone' poster."]
    cope = random.choice(messages)
else:
    messages = ["Checking the draft lottery odds every 5 minutes. Who's the projected #1 pick again?", "At least the tickets at Scotiabank Arena might get cheaper? Maybe?", "Is it October yet? This season is officially a developmental year. Pure vibes, no wins."]
    cope = random.choice(messages)

print(f'COPE Report: {cope}')