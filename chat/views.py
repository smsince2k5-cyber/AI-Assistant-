from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
import ollama
import datetime

CHAT_FILE = "chat_history.txt"

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]


def home(request):
    return render(request, "chat.html")


def save_chat(role, content):
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(CHAT_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{time}] {role}: {content}\n")


@api_view(['POST'])
def chat(request):

    try:
        user_message = request.data.get("message")

        if not user_message:
            return Response({"reply": "No message received"})

        print("User:", user_message)

        messages.append({
            "role": "user",
            "content": user_message
        })

        save_chat("User", user_message)

        # OLLAMA RESPONSE
        response = ollama.chat(
            model="llama3",
            messages=messages
        )

        bot_reply = response["message"]["content"]

        print("Bot:", bot_reply)

        messages.append({
            "role": "assistant",
            "content": bot_reply
        })

        save_chat("Bot", bot_reply)

        return Response({
            "reply": bot_reply
        })

    except Exception as e:

        print("ERROR:", str(e))

        return Response({
            "reply": "Ollama connection error. Make sure Ollama is running."
        })
