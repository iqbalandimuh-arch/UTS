from fastapi import FastAPI
from database import engine, Base
import models.models as models

from routers import advisor, feedback, auth

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GlowInsight API",
    description="Sistem Evaluasi Beauty Advisor untuk UTS Pemrograman Web Lanjutan",
    version="1.0.0"
)

app.include_router(advisor.router)
app.include_router(feedback.router)
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "Selamat datang di GlowInsight API! Server berjalan dengan baik."}