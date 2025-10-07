import webview
import os

# Store data in user's home directory
storage_dir = os.path.join(os.path.expanduser('~'), '.myapp_data')

window = webview.create_window(
    'My Application',
    'index.html',
    storage_path=storage_dir
)

webview.start()