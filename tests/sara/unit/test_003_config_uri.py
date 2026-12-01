# tests/unit/test_003_config_uri.py
"""UNIT 003 · Config · URI de conexión a la base de datos."""

from app.config.settings import Config


def test_uri_de_base_de_datos_usa_el_driver_pymysql():
    """La cadena de conexión debe usar MySQL (PyMySQL) o SQLite en pruebas."""
    # Arrange
    prefijos_validos = ("mysql+pymysql://", "sqlite:///")

    # Act
    uri_configurada = Config.SQLALCHEMY_DATABASE_URI

    # Assert
    assert uri_configurada.startswith(prefijos_validos)
