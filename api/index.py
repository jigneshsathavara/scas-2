import os
import sys

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from app import app, init_db

try:
    init_db(app)
except Exception as e:
    app.logger.warning(f"[Vercel Init] Cold-start database init notice: {e}")

handler = app

__all__ = ['app', 'handler']
