# from sqlalchemy import Column, String, Integer, BigInteger, Boolean, DateTime, ForeignKey
# from sqlalchemy.dialects.mssql import UNIQUEIDENTIFIER
# from sqlalchemy.sql import func
# from sqlalchemy.orm import relationship
# from db.base import Base
# import uuid

# class User(Base):
#     __tablename__ = "Users"
    
#     Id = Column(UNIQUEIDENTIFIER, primary_key=True, default=uuid.uuid4)
#     Name = Column(String(100))
#     Email = Column(String(100), unique=True, nullable=False)
#     Phone = Column(String(255))
#     Company = Column(String(255))

#     # Relacionamentos
#     plan = relationship("Plan", back_populates="users")
#     folders = relationship("Folder", back_populates="user")
