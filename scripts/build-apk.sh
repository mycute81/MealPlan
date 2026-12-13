#!/usr/bin/env bash
# 집밥식단표 APK 빌드: 릴리스 APK를 만들어 서명하고 GitHub Release(v1.0)에 올립니다.
# 서명 키는 저장소 Secrets의 MEALPLAN_KEYSTORE_B64 (base64로 인코딩한 PKCS12, 비밀번호 mealplan123).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "== Android SDK 패키지 확인 =="
SDKMANAGER="${ANDROID_HOME:-}/cmdline-tools/latest/bin/sdkmanager"
if [ -x "$SDKMANAGER" ]; then
  yes | "$SDKMANAGER" --licenses >/dev/null 2>&1 || true
  "$SDKMANAGER" "platforms;android-34" "build-tools;34.0.0" >/dev/null 2>&1 || true
fi
echo "ANDROID_HOME=${ANDROID_HOME:-unset}"
ls "${ANDROID_HOME:-/nonexistent}/platforms" || true

echo "== 버전 올리기 (versionCode = 실행 번호) =="
cd android
sed -i "s/versionCode [0-9]*/versionCode ${GITHUB_RUN_NUMBER:-1}/" app/build.gradle
sed -i "s/versionName \"[^\"]*\"/versionName \"1.0.${GITHUB_RUN_NUMBER:-1}\"/" app/build.gradle
grep -E "applicationId|namespace|versionCode|versionName" app/build.gradle

echo "== 릴리스 APK 빌드 =="
gradle assembleRelease --no-daemon --stacktrace

echo "== 서명 =="
APK="app/build/outputs/apk/release/app-release-unsigned.apk"
test -f "$APK"
if [ -z "${KEYSTORE_B64:-}" ]; then
  echo "MEALPLAN_KEYSTORE_B64 시크릿이 없습니다." >&2
  exit 1
fi
BUILD_TOOLS="$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)"
echo "build-tools: $BUILD_TOOLS"
echo "$KEYSTORE_B64" | base64 -d > mealplan.p12
"$BUILD_TOOLS/zipalign" -v -p 4 "$APK" aligned.apk
"$BUILD_TOOLS/apksigner" sign \
  --ks mealplan.p12 --ks-type PKCS12 \
  --ks-pass pass:mealplan123 --key-pass pass:mealplan123 \
  --ks-key-alias mealplan \
  --out "MealPlan.apk" aligned.apk
"$BUILD_TOOLS/apksigner" verify --print-certs "MealPlan.apk"
ls -la "MealPlan.apk"

echo "== Release(v1.0)에 올리기 =="
export GH_TOKEN="${GH_TOKEN:-$GITHUB_TOKEN}"
gh release view v1.0 >/dev/null 2>&1 \
  || gh release create v1.0 --title "집밥식단표 v1.0" \
       --notes "2주 집밥 식단표 — 체크하면 바로 저장되는 식단표 앱 (Android APK)"
gh release upload v1.0 "MealPlan.apk" --clobber
