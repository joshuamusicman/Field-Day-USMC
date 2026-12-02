# USMC Barracks Inspection — Android APK Build (GitHub Actions)

This repository wraps the hand-drawn cartoon **USMC Barracks Inspection** HTML5 game in **Capacitor** and automatically compiles an installable Android `.apk` using **GitHub Actions** (no local Android Studio required).

## How to Build & Download Your `.apk`

1. Create a new repository on GitHub (public or private).
2. Unzip this package and push all files (including the `.github/` folder) to your repo's `main` branch:
   ```bash
   git init
   git add .
   git commit -m "Initial USMC Barracks Inspection Android build"
   git branch -M main
   git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPO>.git
   git push -u origin main
   ```
3. Open your repository on GitHub and click the **Actions** tab.
4. Wait ~2–3 minutes for **Build Android APK** to finish (or click **Run workflow** manually).
5. Open the completed workflow run, scroll to **Artifacts**, and download **`usmc-barracks-inspection-apk`**.
6. Unzip it on your Android phone and tap **`usmc-barracks-inspection.apk`** to install (enable *Install unknown apps* if prompted).

## Updating the Game Later

Replace `www/index.html` with any updated export of the game and push to `main`—GitHub Actions will automatically build a fresh `.apk`.
