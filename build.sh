#!/bin/bash
# Build APK RUNI Link tanpa Gradle: aapt2 -> javac -> d8 -> zipalign -> apksigner.
# Butuh JDK 17 dan Android SDK (platform android-35, build-tools 35.0.0).
# Atur JAVA_HOME dan ANDROID_SDK bila lokasinya bukan bawaan di bawah.
set -e
cd "$(dirname "$0")"
export JAVA_HOME="${JAVA_HOME:-$HOME/tools/jdk17}"
export PATH="$JAVA_HOME/bin:$PATH"
SDK="${ANDROID_SDK:-$HOME/tools/android-sdk}"
BT="$SDK/build-tools/35.0.0"
JAR="$SDK/platforms/android-35/android.jar"
OUT="dist/RUNI-Link-v1.8.apk"
mkdir -p build/gen build/classes dist
python3 tools/extract_tiles.py
python3 build-html.py
echo "[1/6] aapt2 compile"
"$BT/aapt2" compile --dir app/src/main/res -o build/res.zip
echo "[2/6] aapt2 link"
"$BT/aapt2" link -o build/unsigned.apk -I "$JAR" --manifest app/src/main/AndroidManifest.xml \
  -A app/src/main/assets build/res.zip --java build/gen
echo "[3/6] javac"
javac -encoding UTF-8 -source 17 -target 17 -cp "$JAR" -d build/classes \
  $(find app/src/main/java build/gen -name "*.java")
echo "[4/6] d8"
"$BT/d8" --lib "$JAR" --output build $(find build/classes -name "*.class")
echo "[5/6] package + align"
cd build && zip -q unsigned.apk classes.dex && cd ..
"$BT/zipalign" -f 4 build/unsigned.apk build/aligned.apk
echo "[6/6] sign"
if [ ! -f keystore.jks ]; then
  PW=$(head -c 18 /dev/urandom | base64 | tr -dc 'A-Za-z0-9' | head -c 16)
  echo "$PW" > KEYSTORE.txt
  keytool -genkeypair -keystore keystore.jks -alias arunika -keyalg RSA -keysize 2048 \
    -validity 10000 -storepass "$PW" -keypass "$PW" -dname "CN=Arunika Group, O=Arunika, C=ID" >/dev/null 2>&1
fi
PW=$(cat KEYSTORE.txt)
"$BT/apksigner" sign --ks keystore.jks --ks-key-alias arunika \
  --ks-pass "pass:$PW" --key-pass "pass:$PW" --out "$OUT" build/aligned.apk
"$BT/apksigner" verify "$OUT"
echo "APK OK: $OUT ($(stat -c%s "$OUT") bytes)"
