# Big Data Analysis on Online Retail

Online Retail II verisi üzerinde Python ve Apache Spark ile geliştirilen YMH421 Büyük Veri Analitiği ders projesi. Proje adım adım geliştirilmekte olup bu sürüm Spark kurulumu ve veri ön işleme çalışmalarını içerir.

## Mevcut içerik

- `notebooks/00_spark_setup.ipynb`: Java ve Spark ortamının kontrolü, yerel Spark oturumunun başlatılması.
- `notebooks/01_preprocessing_mapreduce.ipynb`: Excel sayfalarını CSV'ye aktarma, Spark ile yükleme, veri tiplerini düzenleme, eksik değer analizi, partition dağılımı, tekrar temizliği, miktar/fiyat ve iptal filtreleri, türetilmiş alanlar ve temizlik özeti. RDD MapReduce bölümü henüz eklenmemiştir.
- `data/raw/online_retail_II.xlsx`: Çalışmada kullanılan özgün veri dosyası.
- `outputs/`: Eksik değer ve partition dağılımı grafikleri.

## Çalıştırma

1. Java ve Python ortamını hazırlayın. Mevcut notebook'lar PySpark 3.5.3 kullanır.
2. Gerekli Python paketlerini kurun:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Notebook'lardaki `JAVA_HOME` ve `java_bin` değerlerini kendi Java kurulumunuza göre düzenleyin. Veri yolları varsayılan olarak kullanıcı ana klasörü altındaki `RetailSparkProject` dizinini kullanır; farklı bir konumda çalıştırıyorsanız `PROJECT_ROOT` değerini düzenleyin.
4. Grafiklerin kaydedileceği `outputs` klasörünün mevcut olduğundan emin olun ve Jupyter Notebook'u başlatın:

   ```powershell
   python -m notebook
   ```

5. Notebook'ları numara sırasıyla, hücrelerini yukarıdan aşağıya çalıştırın. İkinci notebook özgün Excel dosyasının iki sayfasından ham CSV dosyasını oluşturur.

`requirements.txt` mevcut yerel ortamda kurulu ana paketlerin sürümlerini kaydeder. Farklı bilgisayardaki Java/Python yapılandırması ayrıca kontrol edilmelidir.

## Veri ve analiz kapsamı

Her kayıt bir faturadaki ürün kalemidir. Alanlar fatura numarası, ürün kodu, açıklama, miktar, tarih, birim fiyat, müşteri kimliği ve ülkedir. Müşteri kimliği eksik kayıtlar genel satış analizinde korunur; müşteri bazlı kullanım için ayrı görünüm hazırlanır.

Pozitif miktar ve fiyat filtreleri uygulanır, `C` ile başlayan iptal/iade satırları ayrılır. Bu yaklaşımın çıktısı iade sonrası net satış veya kâr değildir. Kaynak para değerleri notebook'ta Double türüne çevrilir ve kalem tutarı iki ondalığa yuvarlanır; sonuçlar bu hesaplama tercihine göre yorumlanmalıdır.

Kaynak veri: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii).

Yeniden oluşturulabilir CSV, işlenmiş veriler, Anaconda uygulama veritabanı ve Jupyter otomatik yedekleri Git'e dahil edilmez. Yerel dosyalar silinmez.

## Planlanan aşamalar

- RDD API ile MapReduce
- Spark MLlib ile makine öğrenmesi
- Mesajlaşma sistemi üzerinden Structured Streaming
- Spark SQL ile analiz
- GraphFrames ile graf analizi

## Lisans

Depodaki `LICENSE` dosyası proje kodunun lisansını içerir. Veri setinin lisans ve atıf bilgileri için UCI kaynak sayfasına bakın.
