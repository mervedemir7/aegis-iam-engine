import csv
import json
from pathlib import Path
from src.audit_logger import AuditLogger
from src.normalizer import generate_corporate_identity
from src.security_engine import SecurityEngine


class ProvisioningRunner:
    """İK CSV dosyasını okuyup tüm IAM yaşam döngüsü adımlarını koordine eder."""

    def __init__(self, policy_path: Path, logger: AuditLogger):
        self.security = SecurityEngine(policy_path)
        self.logger = logger
        self.existing_usernames = set()

    def process_csv(self, csv_path: Path, output_json_path: Path) -> list:
        provisioned_list = []

        with open(csv_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                identity = generate_corporate_identity(
                    row["first_name"],
                    row["last_name"],
                    self.security.domain,
                    self.existing_usernames,
                )
                rbac = self.security.resolve_rbac(row["department"])
                temp_password = self.security.generate_temp_password()

                account_record = {
                    "employee_id": row["employee_id"],
                    "full_name": f"{row['first_name']} {row['last_name']}",
                    "department": row["department"],
                    "role": row["role"],
                    "sam_account_name": identity["sam_account_name"],
                    "user_principal_name": identity["user_principal_name"],
                    "temporary_password": temp_password,
                    "force_password_change_at_next_logon": True,
                    "organizational_unit": rbac.get("ou"),
                    "security_groups": rbac.get("security_groups", []),
                    "assigned_license": rbac.get("license"),
                    "vpn_access": rbac.get("vpn_enabled", False),
                }

                provisioned_list.append(account_record)
                self.logger.record(
                    "ACCOUNT_PROVISIONED",
                    identity["user_principal_name"],
                    f"Dept={row['department']} | Groups={','.join(rbac.get('security_groups', []))}",
                )
                print(f"[OK] {identity['user_principal_name']} -> {rbac.get('license')} | Gruplar: {rbac.get('security_groups')}")

        output_json_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_json_path, "w", encoding="utf-8") as out_f:
            json.dump(provisioned_list, out_f, ensure_ascii=False, indent=2)

        return provisioned_list
