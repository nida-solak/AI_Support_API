
# 1. Resmi, hafif bir Python sürümü kullan
FROM python:3.10-slim

# 2. Konteyner içindeki çalışma dizinini ayarla
WORKDIR /code

# 3. Kütüphane listesini kopyala ve yükle
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Projedeki tüm dosyaları konteynerin içine kopyala
COPY . .

# 5. Konteyner inşa edilirken modelleri otomatik olarak baştan eğit (Çapraz platform sorunlarını önler)
RUN python train_model.py

# 6. Uygulamanın 8000 portundan dışarı açılacağını belirt
EXPOSE 8000

# 7. Konteyner çalıştığında Uvicorn sunucusunu başlat
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
