# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['ui_main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('sounds/*.wav', 'sounds'),
        ('icon.png', '.'),
        ('config.json', '.'),
    ],
    hiddenimports=[
        'PyQt6.QtCore',
        'PyQt6.QtGui', 
        'PyQt6.QtWidgets',
        'PyQt6.QtMultimedia',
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
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='concen-cy',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Set to False for windowed app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='icon.png'  # App icon
)

# For macOS, create an app bundle
app = BUNDLE(
    exe,
    name='concen-cy.app',
    icon='icon.png',
    bundle_identifier='com.concen-cy.app',
    info_plist={
        'NSPrincipalClass': 'NSApplication',
        'NSAppleScriptEnabled': False,
        'CFBundleDocumentTypes': [
            {
                'CFBundleTypeName': 'Concen-cy',
                'CFBundleTypeIconFile': 'icon.png',
                'LSItemContentTypes': ['com.concen-cy.app'],
                'LSHandlerRank': 'Owner'
            }
        ]
    },
)
