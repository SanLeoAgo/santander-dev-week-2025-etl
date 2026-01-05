import requests
import os
import json
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=GOOGLE_API_KEY)
MODEL_ID = "gemini-1.5-flash"

#ETL - Extract, Transform, Load
 
def extract_data(endpoint):
    response = requests.get(endpoint)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Erro ao extrair dados da API: {response.status_code}")
        return None

def transform_user_with_ai(user):
    name = user.get('firstName')
    age = user.get('age')
    
    prompt = (f"Como consultor do Santander, crie uma frase de investimento de "
              f"até 15 palavras para {name}, que tem {age} anos.")

    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt
        )
        user['investment_message'] = response.text.strip()
        print(f"Mensagem gerada para {name}")
    except Exception as e:
        print(f"Erro na IA para {name}: {e}")
        user['investment_message'] = "Planeje seu futuro com o Santander."
        # print(f"ERRO DETALHADO: {e}")         
    
    return user

def load_data(user_data,path):
    user_id = user_data["id"]
    if not os.path.exists(path):
        os.makedirs(path)   
    with open(f"{path}/{user_id}.json","w") as file:
        json.dump(user_data,file,indent=4)
    print(f"Usuario {user_id} salvo com sucesso!")

    


ENDPOINT_USERS = 'https://dummyjson.com/users'
data = extract_data(ENDPOINT_USERS)



if data and 'users' in data:
    for user in data['users'][:5]:
        transformed_user = transform_user_with_ai(user)
        load_data(transformed_user, "./desafio_santander/users_data")
        
        print("Aguardando 10 segundos para não estourar a cota...")
        time.sleep(10) 