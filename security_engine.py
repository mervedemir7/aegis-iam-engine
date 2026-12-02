import json
import secrets
import string
from pathlib import Path


class SecurityEngine:
    """CSPRNG tabanlı güçlü parola üretimi ve RBAC yetki eşleştirme motoru."""

    def __init__(self, policy_path: Path):
        with open(policy_path, "r", encoding="utf-8") as f:
            self.policy_data = json.load(f)

    @property
    def domain(self) -> str:
        return self.policy_data.get("domain", "kurumsal.local")

    def generate_temp_password(self) -> str:
        """En az 1 büyük, 1 küçük, 1 rakam ve 1 özel karakter içeren güvenli parola üretir."""
        length = max(12, self.policy_data.get("password_length", 14))
        alphabet = string.ascii_letters + string.digits + "!@#$%&*"
        while True:
            pwd = "".join(secrets.choice(alphabet) for _ in range(length))
            if (
                any(c.islower() for c in pwd)
                and any(c.isupper() for c in pwd)
                and any(c.isdigit() for c in pwd)
                and any(c in "!@#$%&*" for c in pwd)
            ):
                return pwd

    def resolve_rbac(self, department: str) -> dict:
        """Departmana göre en az yetki (Least Privilege) ilkesiyle grup ve lisans atar."""
        dept_policies = self.policy_data.get("departments", {})
        return dept_policies.get(department, self.policy_data.get("default_policy", {}))
