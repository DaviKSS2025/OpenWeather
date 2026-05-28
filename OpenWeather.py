import os
import requests
from requests.exceptions import RequestException

class CidadeClima:
    """Classe com atributos da cidade"""
    def __init__(self, nome: str, temperatura: float, umidade: int, condicao: str):
        self.nome = nome
        self.temperatura = temperatura
        self.umidade = umidade
        self.condicao = condicao
    
    def exibir_informacoes(self):
        print(f"Cidade: {self.nome}")
        print(f"Temperatura: {self.temperatura}°C")
        print(f"Umidade: {self.umidade}%")
        print(f"Condição: {self.condicao.capitalize()}")
        print("-" * 30)

class OpenWeatherService:
    """API do OpenWeather."""
    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def obter_clima(self, cidade: str) -> CidadeClima | None:
        params = {
            'q': cidade,
            'appid': self.api_key,
            'units': 'metric',
            'lang': 'pt_br'
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            
            if response.status_code != 200:
                print(f"Status Inesperado: {response.status_code}")
                print(f"Conteúdo do servidor: {response.text}")
                return None
                
            dados = response.json()
            return CidadeClima(
                nome=dados['name'],
                temperatura=dados['main']['temp'],
                umidade=dados['main']['humidity'],
                condicao=dados['weather'][0]['description']
            )
            
        except RequestException as e:
            print(f"✗ Erro na requisição para {cidade}: {e}")
            return None
        except Exception as e:
            print(f"✗ Erro inesperado ao processar {cidade}: {e}")
            return None

# ==============================================================================
# EXECUÇÃO PRINCIPAL
# ==============================================================================
if __name__ == "__main__":
    API_KEY = os.getenv("OPENWEATHER_API_KEY", "32b3e8468d1f0735817f961e6f2d5e27")
    
    cidades = ['São Paulo', 'London', 'Tokyo', 'New York', 'Paris']
    relatorio_clima = []

    weather_service = OpenWeatherService(API_KEY)

    print("Iniciando busca de dados climáticos...")
    print("=" * 50)

    for cidade in cidades:
        info_clima = weather_service.obter_clima(cidade)
        if info_clima:
            relatorio_clima.append(info_clima)
            print(f"✓ Dados de {cidade} obtidos.")

    print("\n" + "="*50)
    print("RELATÓRIO CLIMÁTICO COMPLETO")
    print("="*50)

    for clima in relatorio_clima:
        clima.exibir_informacoes()
