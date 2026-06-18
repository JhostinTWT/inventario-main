
# Inicialización perezosa del cliente Supabase para evitar fallos en importación
from supabase import create_client, Client
from app.config.settings import settings
import logging

_supabase_client: Client | None = None

def get_supabase_client() -> Client:
    global _supabase_client
    if _supabase_client is not None:
        return _supabase_client

    url = getattr(settings, "SUPABASE_URL", None)
    key = getattr(settings, "SUPABASE_KEY", None)
    if not url or not key:
        raise RuntimeError("SUPABASE_URL and SUPABASE_KEY must be set in environment or .env")

    try:
        _supabase_client = create_client(url, key)
        return _supabase_client
    except Exception as e:
        logging.exception("Error conectando a Supabase")
        raise RuntimeError(f"Error crítico conectando a Supabase: {str(e)}")

# Nota: para compatibilidad con módulos existentes, no exponemos un cliente global inmediato.