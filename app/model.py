from .database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import TIMESTAMP, Boolean, Column, ForeignKey, Integer, String, text

class Post(Base):
    __tablename__ = "posts"
    __table_args__ = {"schema": "fastapi"}
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    owner_id = Column(
        Integer,
        ForeignKey("fastapi.users.id", ondelete="CASCADE"),
        nullable=False,
    )
    published = Column(Boolean, server_default='TRUE', nullable=False)
    rating = Column(Integer, nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False,server_default=text('now()'))
    owner = relationship("User", back_populates="posts")
    
class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "fastapi"}
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False,server_default=text('now()'))
    posts = relationship("Post", back_populates="owner")

class Vote(Base):
    __tablename__ = "votes"
    __table_args__ = {"schema": "fastapi"}
    user_id = Column(Integer, ForeignKey("fastapi.users.id", ondelete="CASCADE"), primary_key=True)
    post_id = Column(Integer, ForeignKey("fastapi.posts.id", ondelete="CASCADE"), primary_key=True)
