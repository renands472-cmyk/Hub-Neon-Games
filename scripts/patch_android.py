import glob
import os
import re

styles_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
  <style name="AppTheme" parent="Theme.AppCompat.NoActionBar">
    <item name="colorPrimary">@color/colorPrimary</item>
    <item name="colorPrimaryDark">@color/colorPrimaryDark</item>
    <item name="colorAccent">@color/colorAccent</item>
    <item name="android:windowBackground">@android:color/black</item>
    <item name="android:windowFullscreen">true</item>
    <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>
    <item name="android:statusBarColor">@android:color/transparent</item>
    <item name="android:navigationBarColor">@android:color/transparent</item>
  </style>
  <style name="AppTheme.NoActionBar" parent="AppTheme">
    <item name="windowActionBar">false</item>
    <item name="windowNoTitle">true</item>
  </style>
  <style name="AppTheme.NoActionBarLaunch" parent="Theme.SplashScreen">
    <item name="android:background">@drawable/splash</item>
    <item name="android:windowFullscreen">true</item>
    <item name="android:windowLayoutInDisplayCutoutMode">shortEdges</item>
  </style>
</resources>
"""
os.makedirs("android/app/src/main/res/values", exist_ok=True)
with open("android/app/src/main/res/values/styles.xml", "w", encoding="utf-8") as f:
    f.write(styles_xml)

layout_path = "android/app/src/main/res/layout/activity_main.xml"
if os.path.exists(layout_path):
    with open(layout_path, encoding="utf-8") as f:
        layout = f.read()
    layout = layout.replace('android:fitsSystemWindows="true"', 'android:fitsSystemWindows="false"')
    with open(layout_path, "w", encoding="utf-8") as f:
        f.write(layout)

manifest_path = "android/app/src/main/AndroidManifest.xml"
if os.path.exists(manifest_path):
    with open(manifest_path, encoding="utf-8") as f:
        mf = f.read()
    if "android:screenOrientation" not in mf:
        mf = mf.replace("<activity", '<activity android:screenOrientation="fullSensor"', 1)
    with open(manifest_path, "w", encoding="utf-8") as f:
        f.write(mf)

for mp in glob.glob("android/app/src/main/**/MainActivity.java", recursive=True):
    with open(mp, encoding="utf-8") as f:
        orig = f.read()
    pkg_match = re.search(r"^\s*package\s+[\w\.]+;", orig, re.MULTILINE)
    pkg_line = pkg_match.group(0).strip() if pkg_match else "package com.renands472.neongames;"
    java_code = f"""{pkg_line}

import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import androidx.core.view.ViewCompat;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {{
  @Override
  public void onCreate(Bundle savedInstanceState) {{
    super.onCreate(savedInstanceState);
    applyImmersiveMode();
    View content = findViewById(android.R.id.content);
    if (content != null) {{
      ViewCompat.setOnApplyWindowInsetsListener(content, (v, insets) -> {{
        v.setPadding(0, 0, 0, 0);
        return insets;
      }});
    }}
  }}

  @Override
  public void onResume() {{
    super.onResume();
    applyImmersiveMode();
  }}

  @Override
  public void onWindowFocusChanged(boolean hasFocus) {{
    super.onWindowFocusChanged(hasFocus);
    if (hasFocus) {{
      applyImmersiveMode();
    }}
  }}

  private void applyImmersiveMode() {{
    Window w = getWindow();
    WindowCompat.setDecorFitsSystemWindows(w, false);
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {{
      WindowManager.LayoutParams lp = w.getAttributes();
      lp.layoutInDisplayCutoutMode =
        WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
      w.setAttributes(lp);
    }}
    WindowInsetsControllerCompat controller =
      WindowCompat.getInsetsController(w, w.getDecorView());
    if (controller != null) {{
      controller.setSystemBarsBehavior(
        WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
      );
      controller.hide(WindowInsetsCompat.Type.systemBars());
    }}
  }}
}}
"""
    with open(mp, "w", encoding="utf-8") as f:
        f.write(java_code)
    print("PATCHED_MAIN_ACTIVITY:", mp)

icon_candidates = sorted(glob.glob("assets/icon.*"))
if icon_candidates:
    from PIL import Image, ImageDraw

    icon_path = icon_candidates[0]
    img = Image.open(icon_path).convert("RGBA")
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))

    r, g, b, _ = img.getpixel((2, 2))
    bg_hex = f"#{r:02X}{g:02X}{b:02X}"
    resample = getattr(Image, "Resampling", Image).LANCZOS

    res_dir = "android/app/src/main/res"
    densities = {
        "mdpi": (48, 108),
        "hdpi": (72, 162),
        "xhdpi": (96, 216),
        "xxhdpi": (144, 324),
        "xxxhdpi": (192, 432),
    }

    for density, (legacy_size, fg_size) in densities.items():
        d_path = os.path.join(res_dir, f"mipmap-{density}")
        os.makedirs(d_path, exist_ok=True)

        legacy = img.resize((legacy_size, legacy_size), resample)
        legacy.save(os.path.join(d_path, "ic_launcher.png"), "PNG")

        mask = Image.new("L", (legacy_size, legacy_size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, legacy_size - 1, legacy_size - 1), fill=255)
        round_icon = Image.new("RGBA", (legacy_size, legacy_size), (0, 0, 0, 0))
        round_icon.paste(legacy, (0, 0), mask)
        round_icon.save(os.path.join(d_path, "ic_launcher_round.png"), "PNG")

        # Margem segura (76%) para o launcher do Android nao cortar o texto nem os aneis neon
        fg_canvas = Image.new("RGBA", (fg_size, fg_size), (r, g, b, 255))
        inner_size = int(fg_size * 0.76)
        inner = img.resize((inner_size, inner_size), resample)
        offset = (fg_size - inner_size) // 2
        fg_canvas.paste(inner, (offset, offset), inner)
        fg_canvas.save(os.path.join(d_path, "ic_launcher_foreground.png"), "PNG")

    with open(os.path.join(res_dir, "values", "ic_launcher_bg.xml"), "w", encoding="utf-8") as f:
        f.write(
            f'<?xml version="1.0" encoding="utf-8"?>\n'
            f'<resources>\n'
            f'  <color name="ic_launcher_bg">{bg_hex}</color>\n'
            f'</resources>\n'
        )

    anydpi_dir = os.path.join(res_dir, "mipmap-anydpi-v26")
    os.makedirs(anydpi_dir, exist_ok=True)
    adaptive_xml = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
  <background android:drawable="@color/ic_launcher_bg"/>
  <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
"""
    for xml_name in ("ic_launcher.xml", "ic_launcher_round.xml"):
        with open(os.path.join(anydpi_dir, xml_name), "w", encoding="utf-8") as f:
            f.write(adaptive_xml)

    print("PATCHED_ICON:", icon_path, "BG:", bg_hex)
else:
    print("NO_CUSTOM_ICON_FOUND")

print("ANDROID_PATCH_OK")
