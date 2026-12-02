import re

TR_CHAR_MAP = str.maketrans({
    "ç": "c", "Ç": "c",
    "ğ": "g", "Ğ": "g",
    "ı": "i", "İ": "i",
    "ö": "o", "Ö": "o",
    "ş": "s", "Ş": "s",
    "ü": "u", "Ü": "u",
})


def sanitize_token(text: str) -> str:
    """Türkçe karakterleri ASCII karşılıklarına çevirir ve yalnızca harfleri tutar."""
    ascii_text = text.translate(TR_CHAR_MAP).lower().strip()
    return re.sub(r"[^a-z]", "", ascii_text)


def generate_corporate_identity(first_name: str, last_name: str, domain: str, existing_usernames: set) -> dict:
    """Çakışma kontrolü yaparak benzersiz samAccountName ve UPN (e-posta) üretir."""
    first_parts = [sanitize_token(p) for p in first_name.split() if sanitize_token(p)]
    last_clean = sanitize_token(last_name)

    base_username = f"{'.'.join(first_parts)}.{last_clean}"
    username = base_username
    counter = 1

    while username in existing_usernames:
        username = f"{base_username}{counter}"
        counter += 1

    existing_usernames.add(username)
    return {
        "sam_account_name": username[:20],
        "user_principal_name": f"{username}@{domain}",
    }
