import objc
from Foundation import NSObject, NSURL, NSURLRequest, NSMakeRect
from AppKit import (
    NSApplication,
    NSWindow,
    NSApp,
    NSWindowStyleMaskTitled,
    NSWindowStyleMaskClosable,
    NSWindowStyleMaskMiniaturizable,
    NSWindowStyleMaskResizable,
    NSBackingStoreBuffered,
    NSApplicationActivationPolicyRegular,
)
from WebKit import WKWebView


class AppDelegate(NSObject):
    def applicationShouldTerminateAfterLastWindowClosed_(self, sender):
        return True


def main():
    app = NSApplication.sharedApplication()
    app.setActivationPolicy_(NSApplicationActivationPolicyRegular)

    delegate = AppDelegate.alloc().init()
    app.setDelegate_(delegate)

    # ATTENTION ALEXANDRE, CETTE FOIS C'EST GRAVÉ EN PUR PYOBJC DANS MACOS !!! 👑🔥🍎
    rect = NSMakeRect(0, 0, 1000, 700)
    style = (
        NSWindowStyleMaskTitled
        | NSWindowStyleMaskClosable
        | NSWindowStyleMaskMiniaturizable
        | NSWindowStyleMaskResizable
    )

    window = NSWindow.alloc().initWithContentRect_styleMask_backing_defer_(
        rect, style, NSBackingStoreBuffered, False
    )
    window.setTitle_("Le Thermomètre Fou d'Alexandre (9 ans) 🌡️🔥")
    window.center()

    # On crée le vrai navigateur Safari/WebKit natif d'Apple ! 🧭⚡
    webview = WKWebView.alloc().initWithFrame_(window.contentView().bounds())
    webview.setAutoresizingMask_(18)  # Redimensionnement automatique largeur + hauteur

    url = NSURL.URLWithString_("https://nononononiooiuniuiol.netlify.app")
    request = NSURLRequest.requestWithURL_(url)
    webview.loadRequest_(request)

    window.setContentView_(webview)
    window.makeKeyAndOrderFront_(None)

    app.activateIgnoringOtherApps_(True)
    # On lance la machine infernale en pur Cocoa !
    app.run()


if __name__ == "__main__":
    main()
