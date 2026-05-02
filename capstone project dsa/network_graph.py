class Graph:
    def __init__(self):
        self.graph = {}

    def add_user(self, user_id):
        if user_id not in self.graph:
            self.graph[user_id] = []

    def add_friendship(self, u1, u2):
        if u1 not in self.graph or u2 not in self.graph:
            print("User not found")
            return

        self.graph[u1].append(u2)
        self.graph[u2].append(u1)
        print("Friendship added!")

    def remove_friendship(self, u1, u2):
        if u2 in self.graph[u1]:
            self.graph[u1].remove(u2)
        if u1 in self.graph[u2]:
            self.graph[u2].remove(u1)
        print("Friendship removed!")

    def show_friends(self, user):
        print("Friends of", user, ":", self.graph.get(user, []))
