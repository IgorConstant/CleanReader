class Config:
    """Configurações base"""

    # Configurações de timeout para requisições
    REQUEST_TIMEOUT = 30

    # User Agent para requisições HTTP
    USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

    # Configurações de cache
    CACHE_TYPE = "simple"
    CACHE_DEFAULT_TIMEOUT = 3600  # 1 hora


class DevelopmentConfig(Config):
    """Configurações de desenvolvimento"""

    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Configurações de produção"""

    DEBUG = False
    TESTING = False


# Dicionário de configurações
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
