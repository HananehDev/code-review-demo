class UserManager:

    def get_user(self, user_id):
        user = self.find_user(user_id)

        if user:
            return user

        return None

    def get_user(self, user_id):
    user = self.find_user(user_id)

    if user is not None:
        return user

    return None

    def load_users(self):
        return [
            {"id": 1, "name": "Ali"},
            {"id": 2, "name": "Sara"},
            {"id": 3, "name": "Reza"}
        ]
