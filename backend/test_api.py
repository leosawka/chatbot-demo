import requests

API_URL = "http://127.0.0.1:8000/ask"

def test_question(question_text):
    print(f"\nPregunta: {question_text}\n")
    response = requests.post(API_URL, json={"question": question_text})

    if response.status_code == 200:
        print("Respuesta del chatbot:\n")
        print(response.json()["answer"])
    else:
        print(f"Error {response.status_code}: {response.text}")

if __name__ == "__main__":
    test_question("¿Donde saco la licencia de conducir?")
