from src import create_app
import os


app = create_app()

if __name__ == "__main__":
    debug_mode = os.getenv("APP_DEBUG", False)
    port = os.getenv("APP_PORT", 5000)
    app.run(debug=debug_mode,port=port)
