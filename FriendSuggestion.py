class friendsuggestion:
    def __init__(self):
        self.friends = {}
    def create_friend(self, friend):
        self.friends[friend] = set()
        return self.friends
    def create_friends(self, friend1, friend2):
        if friend1 not in self.friends:
            self.friends[friend1]=set()
        if friend2 not in self.friends:
            self.friends[friend2] =set()
        self.friends[friend1].add(friend2)
        self.friends[friend2].add(friend1)
        return self.friends
    def friend_suggestion(self, friend):
        if friend not in self.friends:
            return []
        suggestion_friend = self.friends[friend]
        for i in suggestion_friend:
            if i != friend:
                print(self.friends[i])


obj = friendsuggestion()
obj.create_friend('A')
obj.create_friend('B')
obj.create_friend('C')

obj.create_friends('A', 'B')
obj.create_friends('B', 'C')

obj.friend_suggestion('A')
