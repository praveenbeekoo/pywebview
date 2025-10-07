# printer_app.spec
# PyInstaller build specification for Posterita Printer Utility
# --------------------------------------------------------------

# You can rebuild this with:
#   pyinstaller printer_app.spec
# or directly:
#   pyinstaller --onefile --noconsole --icon app.ico --add-data "config.properties;." main.py

import os
import sys

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        # ('config.properties', '.'),  # ❌ Don't bundle - read from exe directory instead
        ('app.ico', '.'),           # ✅ include your app icon
    ],
    hiddenimports=[
        'win32print', 'win32api', 'win32ui',  # ensure pywin32 modules are included
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='PosteritaPrinterUtility',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,                   # ✅ compress the output to reduce size
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,              # ✅ hide the console window (GUI only)
    icon='app.ico',            # ✅ your app icon
    company_name='Posterita Ltd',
    product_name='Posterita Client',
    description='Posterita POS Client using pywebview',
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='PosteritaPOSClient'
)
