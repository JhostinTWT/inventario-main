#Contiene las funciones específicas de consulta
#como buscarPorCodigo() o guardarNuevoProducto()

from app.database.supabase_client import get_supabase_client


class BaseRepository:
    """
    Repositorio base del cual heredarán todos los repositorios específicos.
    Centraliza la instancia del cliente de Supabase mediante `get_supabase_client()`.
    """
    def __init__(self):
        self.client = get_supabase_client()