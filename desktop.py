
import threading
import time
import socket
import os
import sys
import base64
import webview


def resource_path(relative_path):
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base, relative_path)


def start_server():
    from app import app

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )


def wait_for_server(window):
    start_time = time.monotonic()

    while time.monotonic() - start_time < 30:
        try:
            connection = socket.create_connection(
                ("127.0.0.1", 5000),
                timeout=0.3
            )
            connection.close()

            window.load_url("http://127.0.0.1:5000")
            return

        except OSError:
            time.sleep(0.2)


if __name__ == "__main__":

    # Load PriceWise logo
    logo_path = resource_path(
        "static/images/pricewise-logo.png.jpeg"
    )

    with open(logo_path, "rb") as logo_file:
        logo_data = base64.b64encode(
            logo_file.read()
        ).decode("utf-8")

    # Splash screen design
    splash_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">

        <style>
            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                flex-direction: column;
                background: #f4f1ff;
                font-family: Arial, sans-serif;
            }}

            img {{
                width: 145px;
                height: 145px;
                object-fit: contain;
            }}

            h2 {{
                color: #24145c;
                margin-top: 15px;
            }}

            p {{
                color: #777;
                font-size: 14px;
            }}

            .loader {{
                width: 35px;
                height: 35px;
                border: 4px solid #ddd;
                border-top: 4px solid #5425a8;
                border-radius: 50%;
                animation: spin 0.8s linear infinite;
                margin-top: 15px;
            }}

            @keyframes spin {{
                to {{
                    transform: rotate(360deg);
                }}
            }}
        </style>
    </head>

    <body>
        <img src="data:image/jpeg;base64,{logo_data}">

        <h2>PriceWise</h2>

        <p>Preparing your smart shopping experience...</p>

        <div class="loader"></div>
    </body>
    </html>
    """

    # Start Flask server
    server_thread = threading.Thread(
        target=start_server,
        daemon=True
    )

    server_thread.start()

    # Create desktop application window
    window = webview.create_window(
        "PriceWise - Product Price Comparison",
        html=splash_html,
        width=1200,
        height=800,
        min_size=(900, 600),
        resizable=True
    )

    # Load dashboard after splash screen
    def on_splash_loaded():
        window.events.loaded -= on_splash_loaded

        threading.Thread(
            target=wait_for_server,
            args=(window,),
            daemon=True
        ).start()

    window.events.loaded += on_splash_loaded

    # Start desktop application
    webview.start()
