from profiles import Profiles
from network_graph import Graph
from algorithms import bfs, dfs
from sorting import insertion_sort


def common_interests(list1, list2):
    count = 0
    for i in list1:
        if i in list2:
            count += 1
    return count


def suggest_friends(profiles, graph, user):
    suggestions = []

    user_data = profiles.users[user]
    user_interests = user_data["interests"]

    for other in profiles.users:
        if other != user and other not in graph.graph[user]:
            score = common_interests(user_interests, profiles.users[other]["interests"])
            suggestions.append((other, score))

    suggestions = insertion_sort(suggestions)
    return suggestions[:5]


def demo():
    p = Profiles()
    g = Graph()

    # Add users
    p.add_user("u1", "Ravi", 20, ["sports", "music"])
    p.add_user("u2", "Aman", 21, ["tech", "music"])
    p.add_user("u3", "Neha", 19, ["sports", "art"])
    p.add_user("u4", "Simran", 22, ["tech", "art"])
    p.add_user("u5", "Karan", 23, ["sports", "tech"])
    p.add_user("u6", "Pooja", 20, ["music", "art"])

    # Add to graph
    for u in p.users:
        g.add_user(u)

    # Add friendships
    g.add_friendship("u1", "u2")
    g.add_friendship("u1", "u3")
    g.add_friendship("u2", "u4")
    g.add_friendship("u3", "u5")
    g.add_friendship("u4", "u6")
    g.add_friendship("u5", "u6")
    g.add_friendship("u2", "u5")
    g.add_friendship("u3", "u4")

    # BFS
    print("\nShortest Path (u1 to u6):", bfs(g.graph, "u1", "u6"))
    print("Shortest Path (u2 to u3):", bfs(g.graph, "u2", "u3"))

    # DFS
    print("\nDFS Depth 2 from u1:")
    dfs(g.graph, "u1", 2, [])
    print()

    # Suggestions
    print("\nFriend Suggestions for u1:")
    print(suggest_friends(p, g, "u1"))


if __name__ == "__main__":
    demo()
