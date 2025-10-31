# services/db.py  — 나중에 실제 DB 붙일 때 사용
# import os
# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

# DATABASE_URL = os.getenv(
#     "DATABASE_URL",
#     "postgresql+asyncpg://user:password@localhost:5432/ingredients"
# )

# engine = create_async_engine(DATABASE_URL, echo=False, future=True)
# AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
