# 🚀 AD-FastAPI Servisi

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![PowerShell](https://img.shields.io/badge/PowerShell-%235391FE.svg?style=for-the-badge&logo=powershell&logoColor=white)](https://learn.microsoft.com/powershell/)

Active Directory kullanıcı yönetimi için güvenli, hız sınırlı ve doğrulamalı REST API servisi.

## 🌟 Özellikler

- ⚡ **Yüksek Performans**: FastAPI ile async/await tabanlı yüksek performanslı API
- 🔒 **Güvenlik**: Token doğrulama ve IP whitelist koruması
- 🚦 **Hız Sınırlama**: Dakikada 5 istek ile DDoS koruması
- 📝 **Loglama**: Detaylı hata ve işlem logları
- 🔄 **Asenkron PowerShell**: Bloklamayan PowerShell script entegrasyonu

## 🛠️ Kurulum

1. Gereksinimleri yükleyin:
```bash
pip install fastapi uvicorn slowapi
```

2. Servisi başlatın:
```bash
uvicorn main:app --reload
```

## 🔑 Yapılandırma

```python
# Token ve IP whitelist ayarları (main.py)
AUTH_TOKEN = "mysecrettoken123"
ALLOWED_IPS = {"192.168.1.10", "192.168.1.20", "127.0.0.1"}
```

## 📡 API Kullanımı

### Kullanıcı Silme Endpointi

\`POST /delete-user\`

**İstek:**
```json
{
    "username": "test.user"
}
```

**Başlıklar:**
- \`Authorization: Bearer mysecrettoken123\`
- \`Content-Type: application/json\`

**Örnek CURL:**
```bash
curl -X POST "http://localhost:8000/delete-user" \
     -H "Authorization: Bearer mysecrettoken123" \
     -H "Content-Type: application/json" \
     -d '{"username": "test.user"}'
```

**PowerShell:**
```powershell
.\test-api.ps1
```

## 🔒 Güvenlik Özellikleri

- Bearer token doğrulama
- IP whitelist koruması
- Rate limiting (5 istek/dakika)
- Güvenli hata yönetimi
- Asenkron PowerShell script çalıştırma

## 🚨 Hata Kodları

- `401`: Geçersiz veya eksik token
- `403`: İzinsiz IP adresi
- `429`: Çok fazla istek
- `500`: Sunucu hatası

## 📝 Loglar

Tüm işlemler ve hatalar otomatik olarak loglanır:

```python
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)
```

## 🤝 Katkıda Bulunma

1. Bu repository'yi fork edin
2. Feature branch'i oluşturun
3. Değişikliklerinizi commit edin
4. Branch'inizi push edin
5. Pull Request oluşturun

## 📄 Lisans

[MIT](LICENSE)

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!