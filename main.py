class Chatbots:
    def __init__(self):
        self.Responses = {

            "hai": "Hello , how can i help you",
            "what is python":"Python is a high-level programming language,used to many activities",
            "how are you doing?":"I'm doing great",
            "can you tell me your name":"nice,i didnt have name, but you can call be as a sanan",
            "who made you": "A Python programmer.",
            "good morning": "Good morning!",
            "Hello":"hai",
            "good night": "Good night!",
            "thanks": "You're welcome!",
            "help": "Ask me a simple question.",
            "bye": "Goodbye!",
            "ok": "Okay!"
}
        self.history =[]
    def get_response(self,user_input):
        user_input = user_input.lower()


        if user_input == "bye":
            response = "bye, have a good day"

        else:
            for keyword in self.Responses:
                if user_input in keyword:
                    response =self.Responses[keyword]
                    break
            else:
                response = "sorry, i didnt understand"
        self.history.append(user_input)
        self.history.append(response)

        return response


object_1= Chatbots()
while True:
    user_input = input("you: ")
    reply =object_1.get_response(user_input)
    print(reply)
    if user_input == "bye":
        break
print(object_1.history)















