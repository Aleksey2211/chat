from fastapi import FastAPI, APIRouter, HTTPException, Body,  status, Depends
from datetime import datetime
from fastapi.testclient import TestClient
from pydantic import BaseModel, create_model

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy import select
from database.connection import get_session
from models.events import EventRequest, EventCreate, EventUpdate, Event


events = []


event_router = APIRouter(tags=["Event"])


@event_router.get("/", response_model=list[EventRequest])
async def retrieve_all_events(
    session: AsyncSession = Depends(get_session)) -> list[Event]:
    statement = select(Event)
    result = await session.execute(statement)
    events = result.scalars().all()
    return events


@event_router.get("/{id}", response_model=EventRequest)
async def retrieve_event(id: int,
    session: AsyncSession = Depends(get_session)) -> Event | dict:
    event = await session.get(Event, id)
    if event:
        return event
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Event with supplied ID does not exist"
    )


@event_router.post("/new")
async def create_event(
    new_event: EventCreate, session: AsyncSession = Depends(get_session)) -> dict:
    event = Event(**new_event.model_dump())
    session.add(event)
    await session.commit()
    await session.refresh(event)
    return {"message": "Event successfully created!"}


@event_router.patch("/edit/{id}", response_model=EventCreate)
async  def update_event(id: int, new_data: EventUpdate,
    session: AsyncSession = Depends(get_session)) -> Event | dict:
    event = await session.get(Event, id)
    if event:
        event_data = new_data.model_dump(exclude_unset=True)
        for key, value in event_data.items():
            setattr(event, key, value)
        session.add(event)
        await session.commit()
        await session.refresh(event)
        return event
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Event with supplied ID does not exist",
    )


@event_router.delete("/delete/{id}")
async def delete_event(id: int, session: AsyncSession = Depends(get_session)) -> dict:
    event = await session.get(Event, id)
    if event:
        await session.delete(event)
        await session.commit()
        return {
        "message": "Event successfully deleted!"
        }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Event with such ID does not exists"
    )

