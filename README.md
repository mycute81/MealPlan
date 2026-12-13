# 집밥식단표

2주 집밥 식단표 — 체크하면 바로 저장되는 식단표 앱입니다.

- 웹앱: https://mycute81.github.io/MealPlan/
- Android 앱(APK): https://github.com/mycute81/MealPlan/releases/download/v1.0/MealPlan.apk

## 구성

- `index.html` — 식단표 화면 전체(그대로 열면 바로 동작하는 한 파일 웹앱). **이 파일만 고치면 됩니다** — 빌드할 때 앱 안(`android/app/src/main/assets/index.html`)으로 자동 복사됩니다.
- `android/` — 위 화면을 WebView로 띄우는 안드로이드 앱 (`com.mycute81.mealplan`, 앱 이름 `집밥식단표`)
- `scripts/build-apk.sh` + `.github/workflows/build-apk.yml` — 푸시하면 APK를 빌드·서명해 Releases(v1.0)에 올립니다.

## APK 설치

1. 휴대폰에서 위 APK 링크를 엽니다.
2. 내려받은 `MealPlan.apk`를 눌러 설치합니다(출처를 알 수 없는 앱 설치 허용이 필요할 수 있습니다).

서명 키는 저장소 Secrets(`MEALPLAN_KEYSTORE_B64`)에 보관되어 있어, 새 버전도 기존 앱 위에 그대로 업데이트됩니다.
