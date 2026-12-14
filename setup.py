from setuptools import setup

APP = ['main.py']
OPTIONS = {
    'argv_emulation': False,
    'iconfile': 'icone.icns',
    'packages': ['objc', 'AppKit', 'Foundation', 'WebKit'],
    'plist': {
        'CFBundleName': "LeThermometreFou",
        'CFBundleDisplayName': "Le Thermometre Fou d'Alexandre (9 ans)",
        'CFBundleIdentifier': "fr.alexandre.thermometrefou",
        'CFBundleVersion': "1.0.0",
        'CFBundleShortVersionString': "1.0.0",
        'NSHighResolutionCapable': True,
    }
}

setup(
    app=APP,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
