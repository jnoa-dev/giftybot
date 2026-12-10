from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from giftybot.config import get_settings

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# La URL viene de la configuración de la app (.env), nunca de alembic.ini
config.set_main_option(
    "sqlalchemy.url",
    get_settings().database_url.get_secret_value(),
)

# Todavía no hay modelos; cuando existan, se apunta aquí a su metadata
target_metadata = None


def run_migrations_offline() -> None:
    """Genera el SQL sin conectarse a la base."""
    context.configure(
        url=config.get_main_option("sqlalchemy.url"),
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Se conecta a la base y aplica las migraciones."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
