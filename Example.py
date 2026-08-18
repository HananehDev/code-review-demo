class UserManager:

    def get_user(self, user_id):
        user = self.find_user(user_id)

        if user:
            return user

        return None

    def find_user(self, user_id):
        users = self.load_users()

        for user in users:
            if user["id"] == user_id:
                return user

        return None

    def load_users(self):
        return [
            {"id": 1, "name": "Ali"},
            {"id": 2, "name": "Sara"},
            {"id": 3, "name": "Reza"}
        ]
