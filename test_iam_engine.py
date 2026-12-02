import unittest
from pathlib import Path
from src.normalizer import generate_corporate_identity, sanitize_token
from src.security_engine import SecurityEngine


class TestIdentityFlowIAM(unittest.TestCase):
    def test_turkish_character_sanitization(self):
        self.assertEqual(sanitize_token("Çağrı Şahin"), "cagrisahin")
        self.assertEqual(sanitize_token("Ömer Faruk İnan"), "omerfarukinan")

    def test_duplicate_username_resolution(self):
        existing = set()
        u1 = generate_corporate_identity("Ahmet", "Yılmaz", "kurumsal.local", existing)
        u2 = generate_corporate_identity("Ahmet", "Yılmaz", "kurumsal.local", existing)
        self.assertEqual(u1["user_principal_name"], "ahmet.yilmaz@kurumsal.local")
        self.assertEqual(u2["user_principal_name"], "ahmet.yilmaz1@kurumsal.local")

    def test_password_complexity_and_rbac(self):
        policy_path = Path(__file__).resolve().parent.parent / "config" / "rbac_policies.json"
        engine = SecurityEngine(policy_path)
        pwd = engine.generate_temp_password()
        self.assertGreaterEqual(len(pwd), 14)

        fin_rbac = engine.resolve_rbac("Finans")
        self.assertIn("SG_ERP_Finance", fin_rbac["security_groups"])


if __name__ == "__main__":
    unittest.main()
