from androguard.core.apk import APK

class APKScanner:

    def analyze(self, apk_path):
        apk = APK(apk_path)

        permissions = apk.get_permissions()

        dangerous = [
            p for p in permissions if any(x in p for x in [
                "SMS", "CALL", "CONTACTS", "LOCATION", "RECORD_AUDIO"
            ])
        ]

        score = len(dangerous) * 10

        if score > 50:
            level = "High"
        elif score > 20:
            level = "Medium"
        else:
            level = "Low"

        return {
            "total_permissions": len(permissions),
            "dangerous_permissions": dangerous,
            "risk_score": score,
            "risk_level": level
        }