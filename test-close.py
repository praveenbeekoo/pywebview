import webview

# Function to handle the close confirmation
def on_closing():
    # Display a confirmation dialog
    result = webview.windows[0].evaluate_js("""
        if (confirm("Are you sure you want to close the application?")) {
            true;
        } else {
            false;
        }
    """)
    return result  # Return True to close, False to cancel

if __name__ == '__main__':
    # Create a webview window
    window = webview.create_window('Confirm Close Example', html="""
        <html>
        <body>
            <h1>Welcome to pywebview!</h1>
            <p>Try closing the window to see the confirmation dialog
            .</p>
        </body>
        </html>
    """)

    # Attach the close confirmation handler
    webview.start(on_closing=on_closing)
