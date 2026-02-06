from fastapi import FastAPI

from database import engine, SQLModel

from utils import users


app = FastAPI()

def on_startup():
    SQLModel.metadata.create_all(engine)   # creates tables on startup
                                           # this needs to import models
                                           #because importing just SQLModel
                                           # doesn't run the code that inherits it
                                           # therefore have to import models for them to 
                                           # be created on_startup 
                                           #https://sqlmodel.tiangolo.com/tutorial/create-db-and-table/#sqlmodel-metadata-order-matters:~:text=This%20would%20work%20because%20by%20importing%20the%20models%2C%20Python%20executes%20all%20the%20code%20creating%20the%20classes%20inheriting%20from%20SQLModel%20and%20registering%20them%20in%20the%20SQLModel.metadata.
app.add_event_handler("startup", on_startup)

app.include_router(users.router, prefix= "/users", tags=["Users"])
