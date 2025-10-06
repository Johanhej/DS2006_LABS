class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.friends = []

    def greet(self):
        print("Hello, my name is " + self.name)

    def add_friend(self, friend_name):
        self.friends.append(friend_name)

# Example usage:
person1 = Person("Alice", 25)
person1.greet()
friend_name = input("Enter your friend's name please: ")
person1.add_friend(friend_name)
print("Friends list:", person1.friends)


    

