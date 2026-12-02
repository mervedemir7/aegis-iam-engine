# IdentityFlow IAM Güvenlik ve Mimari İlkeleri

## 1. En Az Yetki İlkesi (Principle of Least Privilege)
Kullanıcı hesapları departman bazlı tanımlanan **RBAC (Role-Based Access Control)** politikalarına göre yalnızca iş tanımının gerektirdiği Active Directory güvenlik gruplarına atanır.

## 2. Parola Hijyeni ve İlk Oturum Politikası
* Parolalar Python `secrets` (CSPRNG) modülü ile kriptografik rastgelelikle üretilir.
* Tüm yeni hesaplarda `force_password_change_at_next_logon = True` bayrağı aktiftir.

## 3. Denetlenebilirlik (ISO/IEC 27001 A.9 Uyumluluğu)
Hesap oluşturma, grup atama ve lisans tahsisi işlemleri zaman damgalı olarak `iam_audit.log` dosyasına değiştirilemez biçimde yazılır.
