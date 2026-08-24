import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))

    if app.config['DEBUG']:
        app.run(debug=True, port=port)
    else:
        from waitress import serve
        print(f'Starting production server on http://0.0.0.0:{port}')
        serve(app, host='0.0.0.0', port=port)