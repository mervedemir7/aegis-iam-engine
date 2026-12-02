from pathlib import Path
from src.audit_logger import AuditLogger
from src.provisioning_runner import ProvisioningRunner


def main():
    base_dir = Path(__file__).resolve().parent
    policy_path = base_dir / "config" / "rbac_policies.json"
    csv_input_path = base_dir / "data" / "hr_new_hires.csv"
    output_json_path = base_dir / "output" / "provisioned_accounts.json"
    audit_log_path = base_dir / "output" / "iam_audit.log"

    logger = AuditLogger(audit_log_path)
    runner = ProvisioningRunner(policy_path=policy_path, logger=logger)

    print("=" * 60)
    print("IDENTITYFLOW IAM - OTONOM PERSONEL ONBOARDING BAŞLATILDI")
    print("=" * 60)

    accounts = runner.process_csv(csv_input_path, output_json_path)
    print(f"\nToplam {len(accounts)} personel hesabı başarıyla oluşturuldu.")
    print(f"Çıktı Raporu : {output_json_path}")
    print(f"Denetim İzi   : {audit_log_path}")


if __name__ == "__main__":
    main()
