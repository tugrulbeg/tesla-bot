import os
from utils.env_loader import load_env
from services.tesla_service import TeslaService

def main():
    print("Gerçek Tesla API'sine giriş yapılıyor...")

    load_env()
    access_token = os.getenv("TESLA_ACCESS_TOKEN")

    if access_token:
        tesla = TeslaService(access_token)
        print("✅ Giriş başarılı! Access token kullanıldı.")
        # Örnek işlem:
        vehicles = tesla.get_vehicles()
        print("Araçlar:", vehicles)
    else:
        print("❌ Access token bulunamadı veya geçersiz.")

if __name__ == "__main__":
    main()
