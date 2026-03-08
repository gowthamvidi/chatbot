
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

chatbot = ChatBot(
"QABot",
storage_adapter="chatterbot.storage.SQLStorageAdapter",
database_uri="sqlite:///db.sqlite3"
)

trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train("chatterbot.corpus.english")

def get_bot_response(message):
return str(chatbot.get_response(message))
