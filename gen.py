import os, textwrap

os.makedirs("app/src/main/java/com/darktf/burmalnet", exist_ok=True)
os.makedirs("app/src/main/assets", exist_ok=True)

def w(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(content).lstrip("\n"))

w("settings.gradle", """
pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositories { google(); mavenCentral() } }
rootProject.name = "Burmalnet"
include ":app"
""")

w("build.gradle", """
plugins {
    id 'com.android.application' version '8.2.0' apply false
}
""")

w("gradle.properties", """
org.gradle.jvmargs=-Xmx2048m
android.useAndroidX=true
""")

w("local.properties", "sdk.dir=" + os.environ.get("ANDROID_SDK_ROOT", "/usr/local/lib/android/sdk") + "\n")

w("app/build.gradle", """
plugins { id 'com.android.application' }
android {
    namespace 'com.darktf.burmalnet'
    compileSdk 34
    buildToolsVersion "34.0.0"
    defaultConfig {
        applicationId "com.darktf.burmalnet"
        minSdk 24
        targetSdk 34
        versionCode 1
        versionName "1.0"
    }
    buildTypes { release { minifyEnabled false } }
}
""")

w("app/src/main/AndroidManifest.xml", """
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET"/>
    <application
        android:label="Burmalnet"
        android:icon="@android:drawable/sym_def_app_icon"
        android:theme="@android:style/Theme.NoTitleBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
    </application>
</manifest>
""")

w("app/src/main/java/com/darktf/burmalnet/MainActivity.java", """
package com.darktf.burmalnet;

import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
    private WebView web;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        web = new WebView(this);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);
        web.setWebViewClient(new WebViewClient());
        web.loadUrl("file:///android_asset/index.html");
        setContentView(web);
    }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }
}
""")

HTML = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Burmalnet</title>
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{font-family:'Segoe UI',Arial,sans-serif;
    background:radial-gradient(circle at 20% 0%,rgba(255,77,77,.14),transparent 42%),
    radial-gradient(circle at 80% 10%,rgba(77,255,136,.12),transparent 46%),
    radial-gradient(circle at 50% 110%,rgba(255,217,61,.10),transparent 50%),
    linear-gradient(180deg,#0a1c30,#081424 45%,#040a12);
    color:#e8f1ff;min-height:100vh;overflow-x:hidden;position:relative}
  .snow{position:fixed;top:-10vh;color:#fff;pointer-events:none;
    animation:fall linear infinite;z-index:0;text-shadow:0 0 6px rgba(255,255,255,.6)}
  @keyframes fall{0%{transform:translateY(-10vh) rotate(0)}
    100%{transform:translateY(110vh) rotate(360deg)}}
  .garland{display:flex;justify-content:center;gap:12px;padding:16px 0 4px;position:relative;z-index:3;flex-wrap:wrap}
  .bulb{width:14px;height:14px;border-radius:50%;animation:blink 1.4s infinite alternate}
  .bulb:nth-child(1){background:#ff4d4d}
  .bulb:nth-child(2){background:#ffd93d;animation-delay:.15s}
  .bulb:nth-child(3){background:#4dff88;animation-delay:.3s}
  .bulb:nth-child(4){background:#4dc3ff;animation-delay:.45s}
  .bulb:nth-child(5){background:#c04dff;animation-delay:.6s}
  .bulb:nth-child(6){background:#ff8a3d;animation-delay:.75s}
  .bulb:nth-child(7){background:#ff4d9e;animation-delay:.9s}
  .bulb:nth-child(8){background:#7dff4d;animation-delay:1.05s}
  @keyframes blink{from{opacity:.25;box-shadow:none}to{opacity:1;box-shadow:0 0 14px currentColor}}
  .wrap{max-width:900px;margin:0 auto;padding:0 18px 70px;position:relative;z-index:2}
  header{text-align:center;padding:10px 0 20px}
  .ornaments{font-size:22px;letter-spacing:8px;margin-bottom:4px;filter:drop-shadow(0 0 8px rgba(255,217,61,.5))}
  header h1{font-size:36px;letter-spacing:3px;font-weight:800;
    background:linear-gradient(90deg,#ff4d4d,#ffd93d,#4dff88,#4dc3ff,#c04dff,#ff4d4d);
    background-size:200% auto;-webkit-background-clip:text;background-clip:text;color:transparent;
    animation:shine 6s linear infinite;filter:drop-shadow(0 0 12px rgba(255,217,61,.35))}
  @keyframes shine{to{background-position:200% center}}
  header p{color:#9fc1e0;margin-top:8px;font-size:14px}
  .snowman{font-size:30px;margin-top:6px}
  .tinsel{height:6px;margin:4px 0 20px;border-radius:6px;
    background:linear-gradient(90deg,#c0263a,#ffd93d,#4dff88,#4dc3ff,#c04dff,#c0263a);
    background-size:200% auto;animation:shine 5s linear infinite;box-shadow:0 0 16px rgba(255,217,61,.35)}
  .search{display:flex;gap:10px;margin:6px 0 24px;flex-wrap:wrap}
  .search input{flex:1;min-width:180px;padding:16px 18px;border-radius:16px;
    border:2px solid rgba(255,217,61,.45);background:rgba(255,255,255,.06);
    color:#fff;font-size:16px;outline:none}
  .search input:focus{border-color:#ffd93d;box-shadow:0 0 20px rgba(255,217,61,.55)}
  .search button{padding:16px 24px;border:none;border-radius:16px;cursor:pointer;
    font-size:16px;font-weight:700;color:#fff;
    background:linear-gradient(135deg,#e0324a,#8a1525);box-shadow:0 6px 20px rgba(192,38,58,.5)}
  .panel{background:rgba(255,255,255,.045);border:1px solid rgba(255,217,61,.3);
    border-radius:20px;padding:18px;backdrop-filter:blur(6px);box-shadow:0 10px 28px rgba(0,0,0,.4)}
  .panel h2{font-size:18px;margin-bottom:14px;color:#ffd93d}
  ul{list-style:none}
  li{padding:12px 14px;margin-bottom:8px;border-radius:12px;background:rgba(255,255,255,.03);
    font-size:15px;border-left:3px solid transparent;transition:.2s}
  li:hover{background:rgba(255,217,61,.1);border-left-color:#ffd93d}
  li a{color:#aee3ff;text-decoration:none;display:block}
  li a:hover{color:#ffd93d}
  .footer{text-align:center;margin-top:36px;color:#7a9bb8;font-size:13px;line-height:1.7}
  .footer .tree{font-size:44px;display:block;margin-bottom:8px;
    filter:drop-shadow(0 0 14px rgba(77,255,136,.45));animation:sway 3s ease-in-out infinite}
  @keyframes sway{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
</style>
</head>
<body>
<div class="garland">
  <span class="bulb"></span><span class="bulb"></span><span class="bulb"></span>
  <span class="bulb"></span><span class="bulb"></span><span class="bulb"></span>
  <span class="bulb"></span><span class="bulb"></span>
</div>
<div class="wrap">
  <header>
    <div class="ornaments">🎄 ✨ 🎁 ✨ 🎄</div>
    <h1>❄ BURMALNET ❄</h1>
    <p>Новогодний браузер · зима 2021 · снег идёт</p>
    <div class="snowman">⛄</div>
  </header>
  <div class="tinsel"></div>
  <div class="search">
    <input id="q" placeholder="Поиск в Google..." autofocus>
    <button onclick="go()">🎅 Найти</button>
  </div>
  <div class="panel">
    <h2>⭐ Быстрые ссылки</h2>
    <ul>
      <li><a href="https://www.google.com" target="_blank">🔍 Google</a></li>
      <li><a href="https://www.youtube.com" target="_blank">▶️ YouTube</a></li>
      <li><a href="https://t.me" target="_blank">✈️ Telegram</a></li>
      <li><a href="https://www.roblox.com" target="_blank">⚽ Roblox</a></li>
      <li><a href="https://www.wikipedia.org" target="_blank">📖 Wikipedia</a></li>
    </ul>
  </div>
  <div class="footer">
    <span class="tree">🎄</span>
    Сделано человеком DarkTF<br>
    С наступающим Новым годом! ❄️🎁❄️
  </div>
</div>
<script>
function go(){
  const q=document.getElementById('q').value.trim();
  if(!q)return;
  let url;
  if(/^https?:\/\//i.test(q))url=q;
  else if(/^[\w-]+(\.[\w-]+)+/.test(q)&&!q.includes(' '))url='https://'+q;
  else url='https://www.google.com/search?q='+encodeURIComponent(q);
  location.href=url;
}
document.getElementById('q').addEventListener('keydown',e=>{if(e.key==='Enter')go()});
for(let i=0;i<80;i++){
  const s=document.createElement('div');s.className='snow';
  s.textContent=['❄','❅','❆','•','✻'][i%5];
  s.style.left=Math.random()*100+'vw';
  s.style.fontSize=(8+Math.random()*16)+'px';
  s.style.animationDuration=(6+Math.random()*12)+'s';
  s.style.animationDelay=(-Math.random()*12)+'s';
  s.style.opacity=(0.3+Math.random()*0.6);
  document.body.appendChild(s);
}
</script>
</body>
</html>"""

with open("app/src/main/assets/index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

print("Проект сгенерирован")
