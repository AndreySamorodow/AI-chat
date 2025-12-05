from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped

engine = create_async_engine(url = "sqlite+aiosqlite:///chat_requests.db")

session = async_sessionmaker(engine)


class Base(DeclarativeBase):
    pass

class ChatRequests(Base):
    __tablename__ = "chat_requests"
    id: Mapped[int] = mapped_column(primary_key=True)
    ip_address: Mapped[str] = mapped_column(index=True)
    prompt: Mapped[str]
    response: Mapped[str]


async def get_user_requests(ip_address: str):
    async with session() as new_session:
        query = select(ChatRequests).filter_by(ip_address=ip_address)
        result = await new_session.execute(query)
        return result.scalars().all()
        

async def add_request_data(ip_address: str, prompt:str, response:str) -> None:
    async with session() as new_session:
        new_request = ChatRequests(
            ip_address = ip_address,
            prompt=prompt,
            response=response
        )
        print(new_request)
        new_session.add(new_request)
        await new_session.commit()
