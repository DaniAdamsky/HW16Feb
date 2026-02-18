votes = []
while True:
    VoterID: int = int(input("Enter Voter ID: "))
    if VoterID == -999:
        break
    votes.append(VoterID)

UniqueVoterID = set(votes)
invalid_voters = set()
for vote in votes:
    if votes.count(vote) > 1:
        invalid_voters.add(vote)
valid = UniqueVoterID - invalid_voters
print(valid)
print(invalid_voters)
print(len(votes))

