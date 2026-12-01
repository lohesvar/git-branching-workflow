
class UserProfile:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_profile(self):
        print("User Profile")
        print("------------")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


if __name__ == "__main__":
    user = UserProfile("Lohesvar Developer", "lohesvar@example.com")
    user.display_profile()
