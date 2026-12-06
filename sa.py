from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

engine = create_engine("sqlite:///test.db", echo=True)   
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    posts = relationship("Post", back_populates="author", cascade="all, delete-orphan")

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    author = relationship("User", back_populates="posts")

Base.metadata.drop_all(engine)     
Base.metadata.create_all(engine)

db = SessionLocal()

u = User(email="a@test.com")
u.posts = [Post(title="First post"), Post(title="Second post")]
db.add(u)
db.commit()
db.refresh(u)

user = db.query(User).filter(User.email == "a@test.com").first()
print("USER:", user.id, user.email, [p.title for p in user.posts])

user.email = "new@test.com"
db.commit()

db.delete(user)
db.commit()
print("Users bache:", db.query(User).count())

db.close()