import ollama

print("Welcome to Local LLM Playaround")

response = ollama.chat(
 model="llama3.2:latest",
 messages=[
     {
         "role": "user",
         "content": "Explain who invented computer and give history."

     }
 ]
)
print("\nAI Response")
print(response.message.content)