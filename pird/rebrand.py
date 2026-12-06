#!/usr/bin/env python3
"""Pird (KurdChannel) branding for this RustDesk fork.

Run from the repository root:  python3 pird/rebrand.py
It copies the Pird icons from pird/brand-assets.zip over the original ones and
replaces user-visible RustDesk names and links. It is safe to run more than once.
The AGPL-3.0 license text and the original copyright notice are kept, as the license requires.
"""
import os
import re
import sys
import zipfile

ROOT = os.getcwd()
APP = "Pird"
DEVELOPER = "Simko Amin Sardashti"
SITE = "https://kurdch.tv"
SOURCE = "https://github.com/smko1942/pird"
ANDROID_ID = "com.kurdchannel.pird"
BRAND = "KurdChannel"
problems = []


def path(p):
    return os.path.join(ROOT, p)


def edit(p, pairs, regex=False):
    full = path(p)
    with open(full, encoding="utf-8") as f:
        s = f.read()
    orig = s
    for old, new in pairs:
        if regex:
            s, n = re.subn(old, new, s)
        else:
            if new in s:
                continue  # already applied
            n = s.count(old)
            s = s.replace(old, new)
        if n == 0 and not regex:
            problems.append(f"{p}: not found: {old[:70]!r}")
    if s != orig:
        with open(full, "w", encoding="utf-8") as f:
            f.write(s)
        print("edited", p)



# 0. Migration from the first branding (KurdKanal -> KurdChannel, new Android id)
SKIP_DIRS = {".git", "pird", "target", "build", "node_modules"}
for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for fn in files:
        if not fn.endswith((".rs", ".dart", ".kt", ".xml", ".gradle", ".rc", ".cpp", ".toml", ".py", ".json")):
            continue
        full = os.path.join(root, fn)
        try:
            with open(full, encoding="utf-8") as f:
                s0 = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        s1 = s0.replace("com.kurdkanal.pird", ANDROID_ID).replace("KurdKanal", BRAND)
        if s1 != s0:
            with open(full, "w", encoding="utf-8") as f:
                f.write(s1)
            print("migrated", os.path.relpath(full, ROOT))

# 1. Icons and logos
with zipfile.ZipFile(path("pird/brand-assets.zip")) as z:
    for name in z.namelist():
        if name.endswith("/"):
            continue
        os.makedirs(os.path.dirname(path(name)) or ROOT, exist_ok=True)
        with open(path(name), "wb") as f:
            f.write(z.read(name))
        print("icon", name)

# 2. Core: hide "Powered by" and help cards that link to the original project
edit("src/common.rs", [(
    '    o.insert("key".to_owned(), PIRD_KEY.to_owned());\n}',
    '    o.insert("key".to_owned(), PIRD_KEY.to_owned());\n'
    '    drop(o);\n'
    '    let mut b = config::BUILTIN_SETTINGS.write().unwrap();\n'
    '    b.insert("hide-powered-by-me".to_owned(), "Y".to_owned());\n'
    '    b.insert("hide-help-cards".to_owned(), "Y".to_owned());\n}',
)])

# 3. Android: name, package id, notifications, icon background
edit("flutter/android/app/src/main/AndroidManifest.xml", [
    ('android:label="RustDesk Input"', f'android:label="{APP} Input"'),
    ('android:label="RustDesk"', f'android:label="{APP}"'),
])
edit("flutter/android/app/src/main/res/values/strings.xml", [(r"RustDesk", APP)], regex=True)
edit("flutter/android/app/build.gradle", [
    ('applicationId "com.carriez.flutter_hbb"', f'applicationId "{ANDROID_ID}"'),
])
for colors in ["flutter/android/app/src/main/res/values/colors.xml",
               "flutter/android/app/src/main/res/values/ic_launcher_background.xml"]:
    if os.path.exists(path(colors)):
        edit(colors, [(r'(<color name="ic_launcher_background">)[^<]*(</color>)', r"\g<1>#1450E0\g<2>")], regex=True)
kt = "flutter/android/app/src/main/kotlin/com/carriez/flutter_hbb/"
edit(kt + "MainService.kt", [
    ('const val DEFAULT_NOTIFY_TITLE = "RustDesk"', f'const val DEFAULT_NOTIFY_TITLE = "{APP}"'),
    ('val channelName = "RustDesk Service"', f'val channelName = "{APP} Service"'),
    ('description = "RustDesk Service Channel"', f'description = "{APP} Service Channel"'),
])
edit(kt + "BootReceiver.kt", [('"RustDesk is Open"', f'"{APP} is Open"')])

# 4. Windows: file properties shown in Task Manager and Explorer
edit("flutter/windows/runner/Runner.rc", [
    (r'VALUE "CompanyName", "[^"]*"', 'VALUE "CompanyName", "KurdChannel"'),
    (r'VALUE "FileDescription", "[^"]*"', f'VALUE "FileDescription", "{APP} Remote Desktop"'),
    (r'VALUE "ProductName", "[^"]*"', f'VALUE "ProductName", "{APP}"'),
    (r'VALUE "LegalCopyright", "[^"]*"', f'VALUE "LegalCopyright", "© KurdChannel - {DEVELOPER}. Portions © Purslane Tech Pte. Ltd. (AGPL-3.0)"'),
    (r'VALUE "OriginalFilename", "rustdesk.exe"', f'VALUE "OriginalFilename", "{APP}.exe"'),
], regex=True)
edit("libs/portable/Cargo.toml", [
    (r'description = "RustDesk Remote Desktop"', f'description = "{APP} Remote Desktop"'),
    (r'LegalCopyright = "[^"]*"', f'LegalCopyright = "© KurdChannel - {DEVELOPER}. Portions © Purslane Tech Pte. Ltd. (AGPL-3.0)"'),
    (r'ProductName = "RustDesk"', f'ProductName = "{APP}"'),
    (r'OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{APP}.exe"'),
    (r'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{APP} Remote Desktop"'),
    (r'CompanyName = "[^"]*"', 'CompanyName = "KurdChannel"'),
], regex=True)
edit("src/auth_2fa.rs", [('const ISSUER: &str = "RustDesk";', f'const ISSUER: &str = "{APP}";')])
edit("flutter/windows/runner/main.cpp", [('std::wstring app_name = L"RustDesk";', f'std::wstring app_name = L"{APP}";')])

# 5. Flutter UI: title, links, about pages with developer credit
edit("flutter/lib/desktop/widgets/tabbar_widget.dart", [(
    r'child: const Text\(\s*"RustDesk",',
    'child: Text(\n                              bind.mainGetAppNameSync(),',
)], regex=True)
for root, _, files in os.walk(path("flutter/lib")):
    for fn in files:
        if fn.endswith(".dart"):
            rel = os.path.relpath(os.path.join(root, fn), ROOT)
            edit(rel, [
                (r"https://rustdesk\.com[^'\"\s)]*", SITE),
                (r"Text\('rustdesk\.com'", "Text('kurdch.tv'"),
            ], regex=True)

edit("flutter/lib/desktop/pages/desktop_setting_page.dart", [(
    "'Copyright © ${DateTime.now().toString().substring(0, 4)} Purslane Tech Pte. Ltd.\\n$license'",
    f"'{APP} - KurdChannel\\nDeveloper: {DEVELOPER}\\nSource code: {SOURCE}\\n\\n"
    "Includes open-source code, Copyright © Purslane Tech Pte. Ltd., licensed under AGPL-3.0\\n$license'",
)])
edit("flutter/lib/mobile/pages/settings_page.dart", [
    ("            SettingsTile(\n                title: Text(translate(\"Build Date\")),",
     "            SettingsTile(\n"
     "                title: Text('Developer'),\n"
     "                value: Padding(\n"
     "                  padding: EdgeInsets.symmetric(vertical: 8),\n"
     f"                  child: Text('{DEVELOPER} - KurdChannel'),\n"
     "                ),\n"
     "                leading: Icon(Icons.person)),\n"
     "            SettingsTile(\n"
     f"                onPressed: (context) => launchUrlString('{SOURCE}'),\n"
     "                title: Text('Source code (AGPL-3.0)'),\n"
     "                value: Padding(\n"
     "                  padding: EdgeInsets.symmetric(vertical: 8),\n"
     "                  child: Text('Includes open-source code, Copyright © Purslane Tech Pte. Ltd.'),\n"
     "                ),\n"
     "                leading: Icon(Icons.code)),\n"
     "            SettingsTile(\n                title: Text(translate(\"Build Date\")),"),
    ("        Text('Version: $version'),\n",
     "        Text('Version: $version'),\n"
     f"        Text('Developer: {DEVELOPER}'),\n"),
])

# 6. Kurdish (Sorani) language
import shutil
shutil.copyfile(path("pird/ckb.rs"), path("src/lang/ckb.rs"))
edit("src/lang.rs", [
    ("mod gl;\n", "mod gl;\nmod ckb;\n"),
    ('    ("en", "English"),\n', '    ("en", "English"),\n    ("ckb", "کوردی"),\n'),
    ('        "fa" => fa::T.deref(),\n', '        "fa" => fa::T.deref(),\n        "ckb" => ckb::T.deref(),\n'),
    ('        if lang == "no" || lang == "nn" {\n            lang = "nb".to_owned();\n        }\n',
     '        if lang == "no" || lang == "nn" {\n            lang = "nb".to_owned();\n        }\n'
     '        // Kurdish: Windows reports ku-Arab-IQ, Android ckb_IQ; both use the Sorani table.\n'
     '        if lang == "ku" {\n            lang = "ckb".to_owned();\n        }\n'),
])

# 7. Only English, Kurdish and Persian in the app
edit("src/ui_interface.rs", [(
    "        .filter(|a| !hide_cjk || !crate::lang::is_cjk_lang(a.0))\n",
    "        .filter(|a| !hide_cjk || !crate::lang::is_cjk_lang(a.0))\n"
    "        .filter(|a| [\"en\", \"ckb\", \"fa\"].contains(&a.0))\n",
)])
edit("src/lang.rs", [(
    "        cjk_ui_unavailable(),\n    );\n    let m = match lang.as_str() {",
    "        cjk_ui_unavailable(),\n    );\n"
    "    // Pird ships only English, Kurdish (Sorani) and Persian.\n"
    "    let lang = if [\"ckb\", \"fa\"].contains(&lang.as_str()) { lang } else { \"en\".to_owned() };\n"
    "    let m = match lang.as_str() {",
)])

# 8. Pird design for the anti-scam warning dialog (Android)
sp = path("flutter/lib/mobile/pages/server_page.dart")
with open(sp, encoding="utf-8") as f:
    src = f.read()
with open(path("pird/scam_dialog.dart"), encoding="utf-8") as f:
    new_build = f.read()
start = src.find("  @override\n  Widget build(BuildContext context) {\n", src.find("class ScamWarningDialogState"))
end = src.find("\nclass ServerInfo extends StatelessWidget")
if "Pird design: brand header" in src:
    pass
elif start < 0 or end < 0 or start > end:
    problems.append("server_page.dart: scam dialog not found")
else:
    src = src[:start] + new_build + src[end:]
    with open(sp, "w", encoding="utf-8") as f:
        f.write(src)
    print("edited flutter/lib/mobile/pages/server_page.dart (scam dialog)")

# 9. Keep the Windows "Install" card visible even with help cards hidden
edit("flutter/lib/desktop/pages/desktop_home_page.dart", [(
    "        content != 'install_daemon_tip') {",
    "        content != 'install_daemon_tip' &&\n        content != 'install_tip') {",
)])

# 10. Windows fresh install: rename the copied rustdesk.exe to Pird.exe (the upgrade path already does this)
edit("src/platform/windows.rs", [
    ('md \\"{path}\\"\n{copy_exe}\nreg add {subkey} /f\n',
     'md \\"{path}\\"\n{copy_exe}\n{rename_exe}\nreg add {subkey} /f\n'),
    ("        copy_exe = copy_exe_cmd(&src_exe, &exe, &path)?,\n        import_config = get_import_config(&exe),\n",
     "        copy_exe = copy_exe_cmd(&src_exe, &exe, &path)?,\n        rename_exe = rename_exe_cmd(&src_exe, &path)?,\n        import_config = get_import_config(&exe),\n"),
])

# 11. Pird colours for the desktop status/install card (was pink)
edit("flutter/lib/desktop/pages/desktop_home_page.dart", [
    ("                  Color.fromARGB(255, 226, 66, 188),\n                  Color.fromARGB(255, 244, 114, 124),\n",
     "                  Color(0xff1450E0),\n                  Color(0xff05B4C8),\n"),
])

if problems:
    print("\nNOT APPLIED (check upstream changes):")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("\nPird branding applied.")
