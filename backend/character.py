class Character:

    def __init__(self, name, symbol, color, favourite_thing):
        self.name = name
        self.symbol = symbol
        self.color = color
        self.favourite_thing = favourite_thing

    def get_name(self):
        return f'That\'s {self.name}'

    def move(self, direction):
        pass

    def __str__(self):
        return f'{self.name} who likes {self.favourite_thing}'