# 🤖 Sanan's Mini Chatbot

A simple rule-based chatbot I built while learning Python OOP.
No AI/ML here — just basic logic. If you type something the bot recognizes, it replies. That's it.

---

## 💡 Why I built this

I finished a student marks card system project and wanted to try something different — a chatbot felt like a fun way to practice classes, dictionaries, and loops together.

---

## ✨ What it can do

- 💬 Chat with you right in the terminal
- 👋 Understands a bunch of greetings and simple questions
- 🔠 Doesn't care if you type in CAPS or lowercase
- 🔍 Picks up keywords even if you don't type the exact phrase (e.g. "tell me about python" works, not just "python")
- 🧠 Remembers the whole conversation and shows it once you say bye
- 🔁 Keeps chatting until you type "bye"

---

## ⚙️ How it works

Everything's inside one `Chatbots` class:

| Part | Job |
|------|-----|
| `self.Responses` | Dictionary storing keyword → response pairs |
| `get_response()` | Checks your message and figures out the right reply |
| `self.history` | List that saves every message, yours and the bot's |
| `while` loop | Sits outside the class, keeps the conversation going |

---

## ▶️ Try it

```bash
python main.py
```

Type something like `hai` or `python`, and see what happens.
Type `bye` when you're done — it'll show you the whole conversation before it closes.

**Example:**
```
you: hai
Hello, how can I help you
you: what is python
Python is a high-level programming language, used for many activities
you: bye
bye, have a good day
['hai', 'Hello, how can I help you', 'what is python', 'Python is a high-level...']
```

---

## 🚧 Things I'd still like to add

- [ ] Better matching (right now it's pretty basic keyword search)
- [ ] Save the conversation to a file instead of just printing it
- [ ] More responses, obviously

---

## 🛠️ Built with

Just Python. No libraries, no frameworks. Just me figuring things out.
