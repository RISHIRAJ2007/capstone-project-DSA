class Profiles:
    def __init__(self):
        self.users = {}

    def add_user(self, user_id, name, age, interests):
        if user_id in self.users:
            print("User already exists!")
        else:
            self.users[user_id] = {
                "name": name,
                "age": age,
                "interests": interests
            }
            print("User added!")

    def get_user(self, user_id):
        if user_id in self.users:
            print(self.users[user_id])
            return self.users[user_id]
        else:
            print("User not found")
            return None

    def update_user(self, user_id, name=None, age=None, interests=None):
        if user_id not in self.users:
            print("User not found")
            return

        if name:
            self.users[user_id]["name"] = name
        if age:
            self.users[user_id]["age"] = age
        if interests:
            self.users[user_id]["interests"] = interests

        print("User updated!")
