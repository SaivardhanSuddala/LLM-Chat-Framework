class chatHistory:

    def __init__(self):
        self.history = []

    def update(self, response):
        self.history.append(response)

    def gethistory(self):
        return self.history

    def clearhist(self):
        self.history = []