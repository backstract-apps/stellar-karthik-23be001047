from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_courses(
    request: Request,
    db: Session,
):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_group_members(
    request: Request,
    db: Session,
):

    query = db.query(models.GroupMembers)

    group_members_all = query.all()
    group_members_all = (
        [new_data.to_dict() for new_data in group_members_all]
        if group_members_all
        else group_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_all": group_members_all},
    }
    return res


async def get_live_class_registrations(
    request: Request,
    db: Session,
):

    query = db.query(models.LiveClassRegistrations)

    live_class_registrations_all = query.all()
    live_class_registrations_all = (
        [new_data.to_dict() for new_data in live_class_registrations_all]
        if live_class_registrations_all
        else live_class_registrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_class_registrations_all": live_class_registrations_all},
    }
    return res


async def get_ai_roadmaps(
    request: Request,
    db: Session,
):

    query = db.query(models.AiRoadmaps)

    ai_roadmaps_all = query.all()
    ai_roadmaps_all = (
        [new_data.to_dict() for new_data in ai_roadmaps_all]
        if ai_roadmaps_all
        else ai_roadmaps_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_roadmaps_all": ai_roadmaps_all},
    }
    return res


async def get_challenges(
    request: Request,
    db: Session,
):

    query = db.query(models.Challenges)

    challenges_all = query.all()
    challenges_all = (
        [new_data.to_dict() for new_data in challenges_all]
        if challenges_all
        else challenges_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"challenges_all": challenges_all},
    }
    return res


async def get_student_groups(
    request: Request,
    db: Session,
):

    query = db.query(models.StudentGroups)

    student_groups_all = query.all()
    student_groups_all = (
        [new_data.to_dict() for new_data in student_groups_all]
        if student_groups_all
        else student_groups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_groups_all": student_groups_all},
    }
    return res


async def get_student_groups_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StudentGroups)
    query = query.filter(and_(models.StudentGroups.id == id))

    student_groups_one = query.first()

    student_groups_one = (
        (
            student_groups_one.to_dict()
            if hasattr(student_groups_one, "to_dict")
            else vars(student_groups_one)
        )
        if student_groups_one
        else student_groups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_groups_one": student_groups_one},
    }
    return res


async def get_post_comments(
    request: Request,
    db: Session,
):

    query = db.query(models.PostComments)

    post_comments_all = query.all()
    post_comments_all = (
        [new_data.to_dict() for new_data in post_comments_all]
        if post_comments_all
        else post_comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_all": post_comments_all},
    }
    return res


async def get_user_subscriptions(
    request: Request,
    db: Session,
):

    query = db.query(models.UserSubscriptions)

    user_subscriptions_all = query.all()
    user_subscriptions_all = (
        [new_data.to_dict() for new_data in user_subscriptions_all]
        if user_subscriptions_all
        else user_subscriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_subscriptions_all": user_subscriptions_all},
    }
    return res


async def get_user_subscriptions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserSubscriptions)
    query = query.filter(and_(models.UserSubscriptions.id == id))

    user_subscriptions_one = query.first()

    user_subscriptions_one = (
        (
            user_subscriptions_one.to_dict()
            if hasattr(user_subscriptions_one, "to_dict")
            else vars(user_subscriptions_one)
        )
        if user_subscriptions_one
        else user_subscriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_subscriptions_one": user_subscriptions_one},
    }
    return res


async def post_user_subscriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserSubscriptions,
):
    user_id: Union[int, float] = raw_data.user_id
    plan_id: Union[int, float] = raw_data.plan_id
    billing_cycle: str = raw_data.billing_cycle
    status: str = raw_data.status
    payment_provider: str = raw_data.payment_provider
    payment_ref: str = raw_data.payment_ref
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    cancelled_at_dt: str = convert_to_datetime(raw_data.cancelled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "plan_id": plan_id,
        "user_id": user_id,
        "payment_ref": payment_ref,
        "billing_cycle": billing_cycle,
        "created_at_dt": created_at_dt,
        "expires_at_dt": expires_at_dt,
        "started_at_dt": started_at_dt,
        "cancelled_at_dt": cancelled_at_dt,
        "payment_provider": payment_provider,
    }
    new_user_subscriptions = models.UserSubscriptions(**record_to_be_added)
    db.add(new_user_subscriptions)
    db.commit()
    db.refresh(new_user_subscriptions)
    user_subscriptions_inserted_record = new_user_subscriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_subscriptions_inserted_record": user_subscriptions_inserted_record
        },
    }
    return res


async def put_faq_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFaqItemsId,
):
    id: str = raw_data.id
    question: str = raw_data.question
    answer: str = raw_data.answer
    category: str = raw_data.category
    display_order: Union[int, float] = raw_data.display_order
    is_published: Union[int, float] = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.FaqItems)
    query = query.filter(and_(models.FaqItems.id == id))
    faq_items_edited_record = query.first()

    if faq_items_edited_record:
        for key, value in {
            "id": id,
            "answer": answer,
            "category": category,
            "question": question,
            "is_published": is_published,
            "created_at_dt": created_at_dt,
            "display_order": display_order,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(faq_items_edited_record, key, value)

        db.commit()

        db.refresh(faq_items_edited_record)

        faq_items_edited_record = (
            faq_items_edited_record.to_dict()
            if hasattr(faq_items_edited_record, "to_dict")
            else vars(faq_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"faq_items_edited_record": faq_items_edited_record},
    }
    return res


async def get_faq_items(
    request: Request,
    db: Session,
):

    query = db.query(models.FaqItems)

    faq_items_all = query.all()
    faq_items_all = (
        [new_data.to_dict() for new_data in faq_items_all]
        if faq_items_all
        else faq_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"faq_items_all": faq_items_all},
    }
    return res


async def get_faq_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FaqItems)
    query = query.filter(and_(models.FaqItems.id == id))

    faq_items_one = query.first()

    faq_items_one = (
        (
            faq_items_one.to_dict()
            if hasattr(faq_items_one, "to_dict")
            else vars(faq_items_one)
        )
        if faq_items_one
        else faq_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"faq_items_one": faq_items_one},
    }
    return res


async def get_competition_entries(
    request: Request,
    db: Session,
):

    query = db.query(models.CompetitionEntries)

    competition_entries_all = query.all()
    competition_entries_all = (
        [new_data.to_dict() for new_data in competition_entries_all]
        if competition_entries_all
        else competition_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"competition_entries_all": competition_entries_all},
    }
    return res


async def get_enrollments(
    request: Request,
    db: Session,
):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def post_faq_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostFaqItems,
):
    question: str = raw_data.question
    answer: str = raw_data.answer
    category: str = raw_data.category
    display_order: Union[int, float] = raw_data.display_order
    is_published: Union[int, float] = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "answer": answer,
        "category": category,
        "question": question,
        "is_published": is_published,
        "created_at_dt": created_at_dt,
        "display_order": display_order,
        "updated_at_dt": updated_at_dt,
    }
    new_faq_items = models.FaqItems(**record_to_be_added)
    db.add(new_faq_items)
    db.commit()
    db.refresh(new_faq_items)
    faq_items_inserted_record = new_faq_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"faq_items_inserted_record": faq_items_inserted_record},
    }
    return res


async def get_contact_messages(
    request: Request,
    db: Session,
):

    query = db.query(models.ContactMessages)

    contact_messages_all = query.all()
    contact_messages_all = (
        [new_data.to_dict() for new_data in contact_messages_all]
        if contact_messages_all
        else contact_messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_all": contact_messages_all},
    }
    return res


async def get_contact_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))

    contact_messages_one = query.first()

    contact_messages_one = (
        (
            contact_messages_one.to_dict()
            if hasattr(contact_messages_one, "to_dict")
            else vars(contact_messages_one)
        )
        if contact_messages_one
        else contact_messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_one": contact_messages_one},
    }
    return res


async def post_contact_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostContactMessages,
):
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    is_resolved: Union[int, float] = raw_data.is_resolved
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    record_to_be_added = {
        "name": name,
        "email": email,
        "message": message,
        "subject": subject,
        "is_resolved": is_resolved,
        "submitted_at_dt": submitted_at_dt,
    }
    new_contact_messages = models.ContactMessages(**record_to_be_added)
    db.add(new_contact_messages)
    db.commit()
    db.refresh(new_contact_messages)
    contact_messages_inserted_record = new_contact_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_inserted_record": contact_messages_inserted_record},
    }
    return res


async def put_contact_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutContactMessagesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    subject: str = raw_data.subject
    message: str = raw_data.message
    is_resolved: Union[int, float] = raw_data.is_resolved
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))
    contact_messages_edited_record = query.first()

    if contact_messages_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "message": message,
            "subject": subject,
            "is_resolved": is_resolved,
            "submitted_at_dt": submitted_at_dt,
        }.items():
            setattr(contact_messages_edited_record, key, value)

        db.commit()

        db.refresh(contact_messages_edited_record)

        contact_messages_edited_record = (
            contact_messages_edited_record.to_dict()
            if hasattr(contact_messages_edited_record, "to_dict")
            else vars(contact_messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_edited_record": contact_messages_edited_record},
    }
    return res


async def get_competition_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CompetitionEntries)
    query = query.filter(and_(models.CompetitionEntries.id == id))

    competition_entries_one = query.first()

    competition_entries_one = (
        (
            competition_entries_one.to_dict()
            if hasattr(competition_entries_one, "to_dict")
            else vars(competition_entries_one)
        )
        if competition_entries_one
        else competition_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"competition_entries_one": competition_entries_one},
    }
    return res


async def post_competition_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompetitionEntries,
):
    competition_id: Union[int, float] = raw_data.competition_id
    user_id: Union[int, float] = raw_data.user_id
    post_id: Union[int, float] = raw_data.post_id
    score: float = raw_data.score
    rank: Union[int, float] = raw_data.rank
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    record_to_be_added = {
        "rank": rank,
        "score": score,
        "post_id": post_id,
        "user_id": user_id,
        "competition_id": competition_id,
        "submitted_at_dt": submitted_at_dt,
    }
    new_competition_entries = models.CompetitionEntries(**record_to_be_added)
    db.add(new_competition_entries)
    db.commit()
    db.refresh(new_competition_entries)
    competition_entries_inserted_record = new_competition_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "competition_entries_inserted_record": competition_entries_inserted_record
        },
    }
    return res


async def put_competition_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompetitionEntriesId,
):
    id: str = raw_data.id
    competition_id: Union[int, float] = raw_data.competition_id
    user_id: Union[int, float] = raw_data.user_id
    post_id: Union[int, float] = raw_data.post_id
    score: float = raw_data.score
    rank: Union[int, float] = raw_data.rank
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    query = db.query(models.CompetitionEntries)
    query = query.filter(and_(models.CompetitionEntries.id == id))
    competition_entries_edited_record = query.first()

    if competition_entries_edited_record:
        for key, value in {
            "id": id,
            "rank": rank,
            "score": score,
            "post_id": post_id,
            "user_id": user_id,
            "competition_id": competition_id,
            "submitted_at_dt": submitted_at_dt,
        }.items():
            setattr(competition_entries_edited_record, key, value)

        db.commit()

        db.refresh(competition_entries_edited_record)

        competition_entries_edited_record = (
            competition_entries_edited_record.to_dict()
            if hasattr(competition_entries_edited_record, "to_dict")
            else vars(competition_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "competition_entries_edited_record": competition_entries_edited_record
        },
    }
    return res


async def delete_competition_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CompetitionEntries)
    query = query.filter(and_(models.CompetitionEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        competition_entries_deleted = record_to_delete.to_dict()
    else:
        competition_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"competition_entries_deleted": competition_entries_deleted},
    }
    return res


async def delete_contact_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ContactMessages)
    query = query.filter(and_(models.ContactMessages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contact_messages_deleted = record_to_delete.to_dict()
    else:
        contact_messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contact_messages_deleted": contact_messages_deleted},
    }
    return res


async def get_dance_competitions(
    request: Request,
    db: Session,
):

    query = db.query(models.DanceCompetitions)

    dance_competitions_all = query.all()
    dance_competitions_all = (
        [new_data.to_dict() for new_data in dance_competitions_all]
        if dance_competitions_all
        else dance_competitions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dance_competitions_all": dance_competitions_all},
    }
    return res


async def get_dance_competitions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DanceCompetitions)
    query = query.filter(and_(models.DanceCompetitions.id == id))

    dance_competitions_one = query.first()

    dance_competitions_one = (
        (
            dance_competitions_one.to_dict()
            if hasattr(dance_competitions_one, "to_dict")
            else vars(dance_competitions_one)
        )
        if dance_competitions_one
        else dance_competitions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dance_competitions_one": dance_competitions_one},
    }
    return res


async def post_dance_competitions(
    request: Request,
    db: Session,
    raw_data: schemas.PostDanceCompetitions,
):
    title: str = raw_data.title
    description: str = raw_data.description
    dance_category: str = raw_data.dance_category
    organizer_id: Union[int, float] = raw_data.organizer_id
    prize_description: str = raw_data.prize_description
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    end_dt: str = convert_to_datetime(raw_data.end_dt)
    max_participants: Union[int, float] = raw_data.max_participants
    participant_count: Union[int, float] = raw_data.participant_count
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "end_dt": end_dt,
        "status": status,
        "start_dt": start_dt,
        "description": description,
        "organizer_id": organizer_id,
        "created_at_dt": created_at_dt,
        "dance_category": dance_category,
        "max_participants": max_participants,
        "participant_count": participant_count,
        "prize_description": prize_description,
    }
    new_dance_competitions = models.DanceCompetitions(**record_to_be_added)
    db.add(new_dance_competitions)
    db.commit()
    db.refresh(new_dance_competitions)
    dance_competitions_inserted_record = new_dance_competitions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "dance_competitions_inserted_record": dance_competitions_inserted_record
        },
    }
    return res


async def get_forum_threads(
    request: Request,
    db: Session,
):

    query = db.query(models.ForumThreads)

    forum_threads_all = query.all()
    forum_threads_all = (
        [new_data.to_dict() for new_data in forum_threads_all]
        if forum_threads_all
        else forum_threads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_threads_all": forum_threads_all},
    }
    return res


async def get_challenges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Challenges)
    query = query.filter(and_(models.Challenges.id == id))

    challenges_one = query.first()

    challenges_one = (
        (
            challenges_one.to_dict()
            if hasattr(challenges_one, "to_dict")
            else vars(challenges_one)
        )
        if challenges_one
        else challenges_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"challenges_one": challenges_one},
    }
    return res


async def post_challenges(
    request: Request,
    db: Session,
    raw_data: schemas.PostChallenges,
):
    title: str = raw_data.title
    description: str = raw_data.description
    challenge_type: str = raw_data.challenge_type
    dance_category: str = raw_data.dance_category
    xp_reward: Union[int, float] = raw_data.xp_reward
    badge_id: Union[int, float] = raw_data.badge_id
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    end_dt: str = convert_to_datetime(raw_data.end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "end_dt": end_dt,
        "badge_id": badge_id,
        "start_dt": start_dt,
        "xp_reward": xp_reward,
        "description": description,
        "created_at_dt": created_at_dt,
        "challenge_type": challenge_type,
        "dance_category": dance_category,
    }
    new_challenges = models.Challenges(**record_to_be_added)
    db.add(new_challenges)
    db.commit()
    db.refresh(new_challenges)
    challenges_inserted_record = new_challenges.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"challenges_inserted_record": challenges_inserted_record},
    }
    return res


async def put_challenges_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutChallengesId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    challenge_type: str = raw_data.challenge_type
    dance_category: str = raw_data.dance_category
    xp_reward: Union[int, float] = raw_data.xp_reward
    badge_id: Union[int, float] = raw_data.badge_id
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    end_dt: str = convert_to_datetime(raw_data.end_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Challenges)
    query = query.filter(and_(models.Challenges.id == id))
    challenges_edited_record = query.first()

    if challenges_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "end_dt": end_dt,
            "badge_id": badge_id,
            "start_dt": start_dt,
            "xp_reward": xp_reward,
            "description": description,
            "created_at_dt": created_at_dt,
            "challenge_type": challenge_type,
            "dance_category": dance_category,
        }.items():
            setattr(challenges_edited_record, key, value)

        db.commit()

        db.refresh(challenges_edited_record)

        challenges_edited_record = (
            challenges_edited_record.to_dict()
            if hasattr(challenges_edited_record, "to_dict")
            else vars(challenges_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"challenges_edited_record": challenges_edited_record},
    }
    return res


async def delete_challenges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Challenges)
    query = query.filter(and_(models.Challenges.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        challenges_deleted = record_to_delete.to_dict()
    else:
        challenges_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"challenges_deleted": challenges_deleted},
    }
    return res


async def get_forum_replies(
    request: Request,
    db: Session,
):

    query = db.query(models.ForumReplies)

    forum_replies_all = query.all()
    forum_replies_all = (
        [new_data.to_dict() for new_data in forum_replies_all]
        if forum_replies_all
        else forum_replies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_replies_all": forum_replies_all},
    }
    return res


async def put_dance_competitions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDanceCompetitionsId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    dance_category: str = raw_data.dance_category
    organizer_id: Union[int, float] = raw_data.organizer_id
    prize_description: str = raw_data.prize_description
    start_dt: str = convert_to_datetime(raw_data.start_dt)
    end_dt: str = convert_to_datetime(raw_data.end_dt)
    max_participants: Union[int, float] = raw_data.max_participants
    participant_count: Union[int, float] = raw_data.participant_count
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DanceCompetitions)
    query = query.filter(and_(models.DanceCompetitions.id == id))
    dance_competitions_edited_record = query.first()

    if dance_competitions_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "end_dt": end_dt,
            "status": status,
            "start_dt": start_dt,
            "description": description,
            "organizer_id": organizer_id,
            "created_at_dt": created_at_dt,
            "dance_category": dance_category,
            "max_participants": max_participants,
            "participant_count": participant_count,
            "prize_description": prize_description,
        }.items():
            setattr(dance_competitions_edited_record, key, value)

        db.commit()

        db.refresh(dance_competitions_edited_record)

        dance_competitions_edited_record = (
            dance_competitions_edited_record.to_dict()
            if hasattr(dance_competitions_edited_record, "to_dict")
            else vars(dance_competitions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dance_competitions_edited_record": dance_competitions_edited_record},
    }
    return res


async def delete_dance_competitions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DanceCompetitions)
    query = query.filter(and_(models.DanceCompetitions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        dance_competitions_deleted = record_to_delete.to_dict()
    else:
        dance_competitions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"dance_competitions_deleted": dance_competitions_deleted},
    }
    return res


async def get_enrollments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def post_enrollments(
    request: Request,
    db: Session,
    raw_data: schemas.PostEnrollments,
):
    user_id: Union[int, float] = raw_data.user_id
    course_id: Union[int, float] = raw_data.course_id
    progress: Union[int, float] = raw_data.progress
    completed_lessons_count: Union[int, float] = raw_data.completed_lessons_count
    enrolled_at_dt: str = convert_to_datetime(raw_data.enrolled_at_dt)
    last_accessed_at_dt: str = convert_to_datetime(raw_data.last_accessed_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "progress": progress,
        "course_id": course_id,
        "enrolled_at_dt": enrolled_at_dt,
        "last_accessed_at_dt": last_accessed_at_dt,
        "completed_lessons_count": completed_lessons_count,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def put_enrollments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEnrollmentsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    course_id: Union[int, float] = raw_data.course_id
    progress: Union[int, float] = raw_data.progress
    completed_lessons_count: Union[int, float] = raw_data.completed_lessons_count
    enrolled_at_dt: str = convert_to_datetime(raw_data.enrolled_at_dt)
    last_accessed_at_dt: str = convert_to_datetime(raw_data.last_accessed_at_dt)

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "progress": progress,
            "course_id": course_id,
            "enrolled_at_dt": enrolled_at_dt,
            "last_accessed_at_dt": last_accessed_at_dt,
            "completed_lessons_count": completed_lessons_count,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()

        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def delete_enrollments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_feedback_submissions(
    request: Request,
    db: Session,
):

    query = db.query(models.FeedbackSubmissions)

    feedback_submissions_all = query.all()
    feedback_submissions_all = (
        [new_data.to_dict() for new_data in feedback_submissions_all]
        if feedback_submissions_all
        else feedback_submissions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_submissions_all": feedback_submissions_all},
    }
    return res


async def get_feedback_submissions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FeedbackSubmissions)
    query = query.filter(and_(models.FeedbackSubmissions.id == id))

    feedback_submissions_one = query.first()

    feedback_submissions_one = (
        (
            feedback_submissions_one.to_dict()
            if hasattr(feedback_submissions_one, "to_dict")
            else vars(feedback_submissions_one)
        )
        if feedback_submissions_one
        else feedback_submissions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_submissions_one": feedback_submissions_one},
    }
    return res


async def post_feedback_submissions(
    request: Request,
    db: Session,
    raw_data: schemas.PostFeedbackSubmissions,
):
    user_id: Union[int, float] = raw_data.user_id
    subject: str = raw_data.subject
    message: str = raw_data.message
    feedback_type: str = raw_data.feedback_type
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    record_to_be_added = {
        "status": status,
        "message": message,
        "subject": subject,
        "user_id": user_id,
        "feedback_type": feedback_type,
        "submitted_at_dt": submitted_at_dt,
    }
    new_feedback_submissions = models.FeedbackSubmissions(**record_to_be_added)
    db.add(new_feedback_submissions)
    db.commit()
    db.refresh(new_feedback_submissions)
    feedback_submissions_inserted_record = new_feedback_submissions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "feedback_submissions_inserted_record": feedback_submissions_inserted_record
        },
    }
    return res


async def put_feedback_submissions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFeedbackSubmissionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    subject: str = raw_data.subject
    message: str = raw_data.message
    feedback_type: str = raw_data.feedback_type
    status: str = raw_data.status
    submitted_at_dt: str = convert_to_datetime(raw_data.submitted_at_dt)

    query = db.query(models.FeedbackSubmissions)
    query = query.filter(and_(models.FeedbackSubmissions.id == id))
    feedback_submissions_edited_record = query.first()

    if feedback_submissions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "message": message,
            "subject": subject,
            "user_id": user_id,
            "feedback_type": feedback_type,
            "submitted_at_dt": submitted_at_dt,
        }.items():
            setattr(feedback_submissions_edited_record, key, value)

        db.commit()

        db.refresh(feedback_submissions_edited_record)

        feedback_submissions_edited_record = (
            feedback_submissions_edited_record.to_dict()
            if hasattr(feedback_submissions_edited_record, "to_dict")
            else vars(feedback_submissions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "feedback_submissions_edited_record": feedback_submissions_edited_record
        },
    }
    return res


async def delete_feedback_submissions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FeedbackSubmissions)
    query = query.filter(and_(models.FeedbackSubmissions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        feedback_submissions_deleted = record_to_delete.to_dict()
    else:
        feedback_submissions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"feedback_submissions_deleted": feedback_submissions_deleted},
    }
    return res


async def get_library_resources(
    request: Request,
    db: Session,
):

    query = db.query(models.LibraryResources)

    library_resources_all = query.all()
    library_resources_all = (
        [new_data.to_dict() for new_data in library_resources_all]
        if library_resources_all
        else library_resources_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"library_resources_all": library_resources_all},
    }
    return res


async def put_user_subscriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserSubscriptionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_id: Union[int, float] = raw_data.plan_id
    billing_cycle: str = raw_data.billing_cycle
    status: str = raw_data.status
    payment_provider: str = raw_data.payment_provider
    payment_ref: str = raw_data.payment_ref
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    cancelled_at_dt: str = convert_to_datetime(raw_data.cancelled_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserSubscriptions)
    query = query.filter(and_(models.UserSubscriptions.id == id))
    user_subscriptions_edited_record = query.first()

    if user_subscriptions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "plan_id": plan_id,
            "user_id": user_id,
            "payment_ref": payment_ref,
            "billing_cycle": billing_cycle,
            "created_at_dt": created_at_dt,
            "expires_at_dt": expires_at_dt,
            "started_at_dt": started_at_dt,
            "cancelled_at_dt": cancelled_at_dt,
            "payment_provider": payment_provider,
        }.items():
            setattr(user_subscriptions_edited_record, key, value)

        db.commit()

        db.refresh(user_subscriptions_edited_record)

        user_subscriptions_edited_record = (
            user_subscriptions_edited_record.to_dict()
            if hasattr(user_subscriptions_edited_record, "to_dict")
            else vars(user_subscriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_subscriptions_edited_record": user_subscriptions_edited_record},
    }
    return res


async def get_ai_chat_messages(
    request: Request,
    db: Session,
):

    query = db.query(models.AiChatMessages)

    ai_chat_messages_all = query.all()
    ai_chat_messages_all = (
        [new_data.to_dict() for new_data in ai_chat_messages_all]
        if ai_chat_messages_all
        else ai_chat_messages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_messages_all": ai_chat_messages_all},
    }
    return res


async def get_ai_chat_sessions(
    request: Request,
    db: Session,
):

    query = db.query(models.AiChatSessions)

    ai_chat_sessions_all = query.all()
    ai_chat_sessions_all = (
        [new_data.to_dict() for new_data in ai_chat_sessions_all]
        if ai_chat_sessions_all
        else ai_chat_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_sessions_all": ai_chat_sessions_all},
    }
    return res


async def delete_user_subscriptions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserSubscriptions)
    query = query.filter(and_(models.UserSubscriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_subscriptions_deleted = record_to_delete.to_dict()
    else:
        user_subscriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_subscriptions_deleted": user_subscriptions_deleted},
    }
    return res


async def get_ai_chat_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiChatMessages)
    query = query.filter(and_(models.AiChatMessages.id == id))

    ai_chat_messages_one = query.first()

    ai_chat_messages_one = (
        (
            ai_chat_messages_one.to_dict()
            if hasattr(ai_chat_messages_one, "to_dict")
            else vars(ai_chat_messages_one)
        )
        if ai_chat_messages_one
        else ai_chat_messages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_messages_one": ai_chat_messages_one},
    }
    return res


async def get_forum_replies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ForumReplies)
    query = query.filter(and_(models.ForumReplies.id == id))

    forum_replies_one = query.first()

    forum_replies_one = (
        (
            forum_replies_one.to_dict()
            if hasattr(forum_replies_one, "to_dict")
            else vars(forum_replies_one)
        )
        if forum_replies_one
        else forum_replies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_replies_one": forum_replies_one},
    }
    return res


async def post_forum_replies(
    request: Request,
    db: Session,
    raw_data: schemas.PostForumReplies,
):
    thread_id: Union[int, float] = raw_data.thread_id
    author_id: Union[int, float] = raw_data.author_id
    parent_reply_id: Union[int, float] = raw_data.parent_reply_id
    body: str = raw_data.body
    likes_count: Union[int, float] = raw_data.likes_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "body": body,
        "author_id": author_id,
        "thread_id": thread_id,
        "likes_count": likes_count,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "parent_reply_id": parent_reply_id,
    }
    new_forum_replies = models.ForumReplies(**record_to_be_added)
    db.add(new_forum_replies)
    db.commit()
    db.refresh(new_forum_replies)
    forum_replies_inserted_record = new_forum_replies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_replies_inserted_record": forum_replies_inserted_record},
    }
    return res


async def put_forum_replies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutForumRepliesId,
):
    id: str = raw_data.id
    thread_id: Union[int, float] = raw_data.thread_id
    author_id: Union[int, float] = raw_data.author_id
    parent_reply_id: Union[int, float] = raw_data.parent_reply_id
    body: str = raw_data.body
    likes_count: Union[int, float] = raw_data.likes_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ForumReplies)
    query = query.filter(and_(models.ForumReplies.id == id))
    forum_replies_edited_record = query.first()

    if forum_replies_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "author_id": author_id,
            "thread_id": thread_id,
            "likes_count": likes_count,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "parent_reply_id": parent_reply_id,
        }.items():
            setattr(forum_replies_edited_record, key, value)

        db.commit()

        db.refresh(forum_replies_edited_record)

        forum_replies_edited_record = (
            forum_replies_edited_record.to_dict()
            if hasattr(forum_replies_edited_record, "to_dict")
            else vars(forum_replies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_replies_edited_record": forum_replies_edited_record},
    }
    return res


async def delete_forum_replies_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ForumReplies)
    query = query.filter(and_(models.ForumReplies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        forum_replies_deleted = record_to_delete.to_dict()
    else:
        forum_replies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_replies_deleted": forum_replies_deleted},
    }
    return res


async def get_lessons(
    request: Request,
    db: Session,
):

    query = db.query(models.Lessons)

    lessons_all = query.all()
    lessons_all = (
        [new_data.to_dict() for new_data in lessons_all] if lessons_all else lessons_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lessons_all": lessons_all},
    }
    return res


async def get_forum_threads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ForumThreads)
    query = query.filter(and_(models.ForumThreads.id == id))

    forum_threads_one = query.first()

    forum_threads_one = (
        (
            forum_threads_one.to_dict()
            if hasattr(forum_threads_one, "to_dict")
            else vars(forum_threads_one)
        )
        if forum_threads_one
        else forum_threads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_threads_one": forum_threads_one},
    }
    return res


async def post_forum_threads(
    request: Request,
    db: Session,
    raw_data: schemas.PostForumThreads,
):
    group_id: Union[int, float] = raw_data.group_id
    author_id: Union[int, float] = raw_data.author_id
    title: str = raw_data.title
    body: str = raw_data.body
    dance_category: str = raw_data.dance_category
    views_count: Union[int, float] = raw_data.views_count
    replies_count: Union[int, float] = raw_data.replies_count
    is_pinned: Union[int, float] = raw_data.is_pinned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "body": body,
        "title": title,
        "group_id": group_id,
        "author_id": author_id,
        "is_pinned": is_pinned,
        "views_count": views_count,
        "created_at_dt": created_at_dt,
        "replies_count": replies_count,
        "updated_at_dt": updated_at_dt,
        "dance_category": dance_category,
    }
    new_forum_threads = models.ForumThreads(**record_to_be_added)
    db.add(new_forum_threads)
    db.commit()
    db.refresh(new_forum_threads)
    forum_threads_inserted_record = new_forum_threads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_threads_inserted_record": forum_threads_inserted_record},
    }
    return res


async def put_forum_threads_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutForumThreadsId,
):
    id: str = raw_data.id
    group_id: Union[int, float] = raw_data.group_id
    author_id: Union[int, float] = raw_data.author_id
    title: str = raw_data.title
    body: str = raw_data.body
    dance_category: str = raw_data.dance_category
    views_count: Union[int, float] = raw_data.views_count
    replies_count: Union[int, float] = raw_data.replies_count
    is_pinned: Union[int, float] = raw_data.is_pinned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.ForumThreads)
    query = query.filter(and_(models.ForumThreads.id == id))
    forum_threads_edited_record = query.first()

    if forum_threads_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "title": title,
            "group_id": group_id,
            "author_id": author_id,
            "is_pinned": is_pinned,
            "views_count": views_count,
            "created_at_dt": created_at_dt,
            "replies_count": replies_count,
            "updated_at_dt": updated_at_dt,
            "dance_category": dance_category,
        }.items():
            setattr(forum_threads_edited_record, key, value)

        db.commit()

        db.refresh(forum_threads_edited_record)

        forum_threads_edited_record = (
            forum_threads_edited_record.to_dict()
            if hasattr(forum_threads_edited_record, "to_dict")
            else vars(forum_threads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_threads_edited_record": forum_threads_edited_record},
    }
    return res


async def delete_forum_threads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ForumThreads)
    query = query.filter(and_(models.ForumThreads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        forum_threads_deleted = record_to_delete.to_dict()
    else:
        forum_threads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"forum_threads_deleted": forum_threads_deleted},
    }
    return res


async def post_ai_chat_messages(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiChatMessages,
):
    session_id: Union[int, float] = raw_data.session_id
    sender: str = raw_data.sender
    message_text: str = raw_data.message_text
    message_type: str = raw_data.message_type
    metadata: str = raw_data.metadata
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "sender": sender,
        "metadata": metadata,
        "session_id": session_id,
        "message_text": message_text,
        "message_type": message_type,
        "created_at_dt": created_at_dt,
    }
    new_ai_chat_messages = models.AiChatMessages(**record_to_be_added)
    db.add(new_ai_chat_messages)
    db.commit()
    db.refresh(new_ai_chat_messages)
    ai_chat_messages_inserted_record = new_ai_chat_messages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_messages_inserted_record": ai_chat_messages_inserted_record},
    }
    return res


async def get_app_content_pages(
    request: Request,
    db: Session,
):

    query = db.query(models.AppContentPages)

    app_content_pages_all = query.all()
    app_content_pages_all = (
        [new_data.to_dict() for new_data in app_content_pages_all]
        if app_content_pages_all
        else app_content_pages_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_content_pages_all": app_content_pages_all},
    }
    return res


async def put_ai_chat_messages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiChatMessagesId,
):
    id: str = raw_data.id
    session_id: Union[int, float] = raw_data.session_id
    sender: str = raw_data.sender
    message_text: str = raw_data.message_text
    message_type: str = raw_data.message_type
    metadata: str = raw_data.metadata
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AiChatMessages)
    query = query.filter(and_(models.AiChatMessages.id == id))
    ai_chat_messages_edited_record = query.first()

    if ai_chat_messages_edited_record:
        for key, value in {
            "id": id,
            "sender": sender,
            "metadata": metadata,
            "session_id": session_id,
            "message_text": message_text,
            "message_type": message_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(ai_chat_messages_edited_record, key, value)

        db.commit()

        db.refresh(ai_chat_messages_edited_record)

        ai_chat_messages_edited_record = (
            ai_chat_messages_edited_record.to_dict()
            if hasattr(ai_chat_messages_edited_record, "to_dict")
            else vars(ai_chat_messages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_messages_edited_record": ai_chat_messages_edited_record},
    }
    return res


async def delete_ai_chat_messages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiChatMessages)
    query = query.filter(and_(models.AiChatMessages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_chat_messages_deleted = record_to_delete.to_dict()
    else:
        ai_chat_messages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_messages_deleted": ai_chat_messages_deleted},
    }
    return res


async def get_app_content_pages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AppContentPages)
    query = query.filter(and_(models.AppContentPages.id == id))

    app_content_pages_one = query.first()

    app_content_pages_one = (
        (
            app_content_pages_one.to_dict()
            if hasattr(app_content_pages_one, "to_dict")
            else vars(app_content_pages_one)
        )
        if app_content_pages_one
        else app_content_pages_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_content_pages_one": app_content_pages_one},
    }
    return res


async def delete_faq_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.FaqItems)
    query = query.filter(and_(models.FaqItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        faq_items_deleted = record_to_delete.to_dict()
    else:
        faq_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"faq_items_deleted": faq_items_deleted},
    }
    return res


async def get_user_badges(
    request: Request,
    db: Session,
):

    query = db.query(models.UserBadges)

    user_badges_all = query.all()
    user_badges_all = (
        [new_data.to_dict() for new_data in user_badges_all]
        if user_badges_all
        else user_badges_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_badges_all": user_badges_all},
    }
    return res


async def get_user_badges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserBadges)
    query = query.filter(and_(models.UserBadges.id == id))

    user_badges_one = query.first()

    user_badges_one = (
        (
            user_badges_one.to_dict()
            if hasattr(user_badges_one, "to_dict")
            else vars(user_badges_one)
        )
        if user_badges_one
        else user_badges_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_badges_one": user_badges_one},
    }
    return res


async def post_user_badges(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserBadges,
):
    user_id: Union[int, float] = raw_data.user_id
    badge_id: Union[int, float] = raw_data.badge_id
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "badge_id": badge_id,
        "earned_at_dt": earned_at_dt,
    }
    new_user_badges = models.UserBadges(**record_to_be_added)
    db.add(new_user_badges)
    db.commit()
    db.refresh(new_user_badges)
    user_badges_inserted_record = new_user_badges.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_badges_inserted_record": user_badges_inserted_record},
    }
    return res


async def get_community_posts(
    request: Request,
    db: Session,
):

    query = db.query(models.CommunityPosts)

    community_posts_all = query.all()
    community_posts_all = (
        [new_data.to_dict() for new_data in community_posts_all]
        if community_posts_all
        else community_posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_posts_all": community_posts_all},
    }
    return res


async def get_community_posts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CommunityPosts)
    query = query.filter(and_(models.CommunityPosts.id == id))

    community_posts_one = query.first()

    community_posts_one = (
        (
            community_posts_one.to_dict()
            if hasattr(community_posts_one, "to_dict")
            else vars(community_posts_one)
        )
        if community_posts_one
        else community_posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_posts_one": community_posts_one},
    }
    return res


async def post_community_posts(
    request: Request,
    db: Session,
    raw_data: schemas.PostCommunityPosts,
):
    author_id: Union[int, float] = raw_data.author_id
    media_url: str = raw_data.media_url
    media_type: str = raw_data.media_type
    caption: str = raw_data.caption
    dance_category: str = raw_data.dance_category
    likes_count: Union[int, float] = raw_data.likes_count
    comments_count: Union[int, float] = raw_data.comments_count
    is_competition_entry: Union[int, float] = raw_data.is_competition_entry
    competition_id: Union[int, float] = raw_data.competition_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "caption": caption,
        "author_id": author_id,
        "media_url": media_url,
        "media_type": media_type,
        "likes_count": likes_count,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "comments_count": comments_count,
        "competition_id": competition_id,
        "dance_category": dance_category,
        "is_competition_entry": is_competition_entry,
    }
    new_community_posts = models.CommunityPosts(**record_to_be_added)
    db.add(new_community_posts)
    db.commit()
    db.refresh(new_community_posts)
    community_posts_inserted_record = new_community_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_posts_inserted_record": community_posts_inserted_record},
    }
    return res


async def put_community_posts_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCommunityPostsId,
):
    id: str = raw_data.id
    author_id: Union[int, float] = raw_data.author_id
    media_url: str = raw_data.media_url
    media_type: str = raw_data.media_type
    caption: str = raw_data.caption
    dance_category: str = raw_data.dance_category
    likes_count: Union[int, float] = raw_data.likes_count
    comments_count: Union[int, float] = raw_data.comments_count
    is_competition_entry: Union[int, float] = raw_data.is_competition_entry
    competition_id: Union[int, float] = raw_data.competition_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.CommunityPosts)
    query = query.filter(and_(models.CommunityPosts.id == id))
    community_posts_edited_record = query.first()

    if community_posts_edited_record:
        for key, value in {
            "id": id,
            "caption": caption,
            "author_id": author_id,
            "media_url": media_url,
            "media_type": media_type,
            "likes_count": likes_count,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "comments_count": comments_count,
            "competition_id": competition_id,
            "dance_category": dance_category,
            "is_competition_entry": is_competition_entry,
        }.items():
            setattr(community_posts_edited_record, key, value)

        db.commit()

        db.refresh(community_posts_edited_record)

        community_posts_edited_record = (
            community_posts_edited_record.to_dict()
            if hasattr(community_posts_edited_record, "to_dict")
            else vars(community_posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_posts_edited_record": community_posts_edited_record},
    }
    return res


async def get_notifications(
    request: Request,
    db: Session,
):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def get_group_members_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.id == id))

    group_members_one = query.first()

    group_members_one = (
        (
            group_members_one.to_dict()
            if hasattr(group_members_one, "to_dict")
            else vars(group_members_one)
        )
        if group_members_one
        else group_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_one": group_members_one},
    }
    return res


async def get_instructor_earnings(
    request: Request,
    db: Session,
):

    query = db.query(models.InstructorEarnings)

    instructor_earnings_all = query.all()
    instructor_earnings_all = (
        [new_data.to_dict() for new_data in instructor_earnings_all]
        if instructor_earnings_all
        else instructor_earnings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructor_earnings_all": instructor_earnings_all},
    }
    return res


async def post_group_members(
    request: Request,
    db: Session,
    raw_data: schemas.PostGroupMembers,
):
    group_id: Union[int, float] = raw_data.group_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "group_id": group_id,
        "joined_at_dt": joined_at_dt,
    }
    new_group_members = models.GroupMembers(**record_to_be_added)
    db.add(new_group_members)
    db.commit()
    db.refresh(new_group_members)
    group_members_inserted_record = new_group_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_inserted_record": group_members_inserted_record},
    }
    return res


async def put_group_members_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGroupMembersId,
):
    id: str = raw_data.id
    group_id: Union[int, float] = raw_data.group_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.id == id))
    group_members_edited_record = query.first()

    if group_members_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "user_id": user_id,
            "group_id": group_id,
            "joined_at_dt": joined_at_dt,
        }.items():
            setattr(group_members_edited_record, key, value)

        db.commit()

        db.refresh(group_members_edited_record)

        group_members_edited_record = (
            group_members_edited_record.to_dict()
            if hasattr(group_members_edited_record, "to_dict")
            else vars(group_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_edited_record": group_members_edited_record},
    }
    return res


async def get_post_likes(
    request: Request,
    db: Session,
):

    query = db.query(models.PostLikes)

    post_likes_all = query.all()
    post_likes_all = (
        [new_data.to_dict() for new_data in post_likes_all]
        if post_likes_all
        else post_likes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_likes_all": post_likes_all},
    }
    return res


async def get_ai_chat_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiChatSessions)
    query = query.filter(and_(models.AiChatSessions.id == id))

    ai_chat_sessions_one = query.first()

    ai_chat_sessions_one = (
        (
            ai_chat_sessions_one.to_dict()
            if hasattr(ai_chat_sessions_one, "to_dict")
            else vars(ai_chat_sessions_one)
        )
        if ai_chat_sessions_one
        else ai_chat_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_sessions_one": ai_chat_sessions_one},
    }
    return res


async def get_user_notification_settings(
    request: Request,
    db: Session,
):

    query = db.query(models.UserNotificationSettings)

    user_notification_settings_all = query.all()
    user_notification_settings_all = (
        [new_data.to_dict() for new_data in user_notification_settings_all]
        if user_notification_settings_all
        else user_notification_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_notification_settings_all": user_notification_settings_all},
    }
    return res


async def post_ai_chat_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiChatSessions,
):
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    last_message_at_dt: str = convert_to_datetime(raw_data.last_message_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "session_title": session_title,
        "started_at_dt": started_at_dt,
        "last_message_at_dt": last_message_at_dt,
    }
    new_ai_chat_sessions = models.AiChatSessions(**record_to_be_added)
    db.add(new_ai_chat_sessions)
    db.commit()
    db.refresh(new_ai_chat_sessions)
    ai_chat_sessions_inserted_record = new_ai_chat_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_sessions_inserted_record": ai_chat_sessions_inserted_record},
    }
    return res


async def put_ai_chat_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiChatSessionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    session_title: str = raw_data.session_title
    started_at_dt: str = convert_to_datetime(raw_data.started_at_dt)
    last_message_at_dt: str = convert_to_datetime(raw_data.last_message_at_dt)

    query = db.query(models.AiChatSessions)
    query = query.filter(and_(models.AiChatSessions.id == id))
    ai_chat_sessions_edited_record = query.first()

    if ai_chat_sessions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "session_title": session_title,
            "started_at_dt": started_at_dt,
            "last_message_at_dt": last_message_at_dt,
        }.items():
            setattr(ai_chat_sessions_edited_record, key, value)

        db.commit()

        db.refresh(ai_chat_sessions_edited_record)

        ai_chat_sessions_edited_record = (
            ai_chat_sessions_edited_record.to_dict()
            if hasattr(ai_chat_sessions_edited_record, "to_dict")
            else vars(ai_chat_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_sessions_edited_record": ai_chat_sessions_edited_record},
    }
    return res


async def delete_ai_chat_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiChatSessions)
    query = query.filter(and_(models.AiChatSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_chat_sessions_deleted = record_to_delete.to_dict()
    else:
        ai_chat_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_chat_sessions_deleted": ai_chat_sessions_deleted},
    }
    return res


async def get_badges(
    request: Request,
    db: Session,
):

    query = db.query(models.Badges)

    badges_all = query.all()
    badges_all = (
        [new_data.to_dict() for new_data in badges_all] if badges_all else badges_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"badges_all": badges_all},
    }
    return res


async def get_course_reviews(
    request: Request,
    db: Session,
):

    query = db.query(models.CourseReviews)

    course_reviews_all = query.all()
    course_reviews_all = (
        [new_data.to_dict() for new_data in course_reviews_all]
        if course_reviews_all
        else course_reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_reviews_all": course_reviews_all},
    }
    return res


async def get_course_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CourseReviews)
    query = query.filter(and_(models.CourseReviews.id == id))

    course_reviews_one = query.first()

    course_reviews_one = (
        (
            course_reviews_one.to_dict()
            if hasattr(course_reviews_one, "to_dict")
            else vars(course_reviews_one)
        )
        if course_reviews_one
        else course_reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_reviews_one": course_reviews_one},
    }
    return res


async def post_course_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostCourseReviews,
):
    course_id: Union[int, float] = raw_data.course_id
    user_id: Union[int, float] = raw_data.user_id
    rating: float = raw_data.rating
    review_text: str = raw_data.review_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "rating": rating,
        "user_id": user_id,
        "course_id": course_id,
        "review_text": review_text,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
    }
    new_course_reviews = models.CourseReviews(**record_to_be_added)
    db.add(new_course_reviews)
    db.commit()
    db.refresh(new_course_reviews)
    course_reviews_inserted_record = new_course_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_reviews_inserted_record": course_reviews_inserted_record},
    }
    return res


async def put_course_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCourseReviewsId,
):
    id: str = raw_data.id
    course_id: Union[int, float] = raw_data.course_id
    user_id: Union[int, float] = raw_data.user_id
    rating: float = raw_data.rating
    review_text: str = raw_data.review_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.CourseReviews)
    query = query.filter(and_(models.CourseReviews.id == id))
    course_reviews_edited_record = query.first()

    if course_reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "user_id": user_id,
            "course_id": course_id,
            "review_text": review_text,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(course_reviews_edited_record, key, value)

        db.commit()

        db.refresh(course_reviews_edited_record)

        course_reviews_edited_record = (
            course_reviews_edited_record.to_dict()
            if hasattr(course_reviews_edited_record, "to_dict")
            else vars(course_reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_reviews_edited_record": course_reviews_edited_record},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_group_members_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        group_members_deleted = record_to_delete.to_dict()
    else:
        group_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_deleted": group_members_deleted},
    }
    return res


async def get_live_classes(
    request: Request,
    db: Session,
):

    query = db.query(models.LiveClasses)

    live_classes_all = query.all()
    live_classes_all = (
        [new_data.to_dict() for new_data in live_classes_all]
        if live_classes_all
        else live_classes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_classes_all": live_classes_all},
    }
    return res


async def get_live_classes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LiveClasses)
    query = query.filter(and_(models.LiveClasses.id == id))

    live_classes_one = query.first()

    live_classes_one = (
        (
            live_classes_one.to_dict()
            if hasattr(live_classes_one, "to_dict")
            else vars(live_classes_one)
        )
        if live_classes_one
        else live_classes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_classes_one": live_classes_one},
    }
    return res


async def post_live_classes(
    request: Request,
    db: Session,
    raw_data: schemas.PostLiveClasses,
):
    instructor_id: Union[int, float] = raw_data.instructor_id
    course_id: Union[int, float] = raw_data.course_id
    title: str = raw_data.title
    description: str = raw_data.description
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    scheduled_end_dt: str = convert_to_datetime(raw_data.scheduled_end_dt)
    meeting_url: str = raw_data.meeting_url
    max_participants: Union[int, float] = raw_data.max_participants
    enrolled_count: Union[int, float] = raw_data.enrolled_count
    status: str = raw_data.status
    recording_url: str = raw_data.recording_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "status": status,
        "course_id": course_id,
        "description": description,
        "meeting_url": meeting_url,
        "created_at_dt": created_at_dt,
        "instructor_id": instructor_id,
        "recording_url": recording_url,
        "enrolled_count": enrolled_count,
        "max_participants": max_participants,
        "scheduled_end_dt": scheduled_end_dt,
        "scheduled_start_dt": scheduled_start_dt,
    }
    new_live_classes = models.LiveClasses(**record_to_be_added)
    db.add(new_live_classes)
    db.commit()
    db.refresh(new_live_classes)
    live_classes_inserted_record = new_live_classes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_classes_inserted_record": live_classes_inserted_record},
    }
    return res


async def get_leaderboard_entries(
    request: Request,
    db: Session,
):

    query = db.query(models.LeaderboardEntries)

    leaderboard_entries_all = query.all()
    leaderboard_entries_all = (
        [new_data.to_dict() for new_data in leaderboard_entries_all]
        if leaderboard_entries_all
        else leaderboard_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_all": leaderboard_entries_all},
    }
    return res


async def get_courses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def get_daily_goals(
    request: Request,
    db: Session,
):

    query = db.query(models.DailyGoals)

    daily_goals_all = query.all()
    daily_goals_all = (
        [new_data.to_dict() for new_data in daily_goals_all]
        if daily_goals_all
        else daily_goals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_goals_all": daily_goals_all},
    }
    return res


async def post_app_content_pages(
    request: Request,
    db: Session,
    raw_data: schemas.PostAppContentPages,
):
    slug: str = raw_data.slug
    title: str = raw_data.title
    content: str = raw_data.content
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "slug": slug,
        "title": title,
        "content": content,
        "updated_at_dt": updated_at_dt,
    }
    new_app_content_pages = models.AppContentPages(**record_to_be_added)
    db.add(new_app_content_pages)
    db.commit()
    db.refresh(new_app_content_pages)
    app_content_pages_inserted_record = new_app_content_pages.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "app_content_pages_inserted_record": app_content_pages_inserted_record
        },
    }
    return res


async def put_app_content_pages_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAppContentPagesId,
):
    id: str = raw_data.id
    slug: str = raw_data.slug
    title: str = raw_data.title
    content: str = raw_data.content
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.AppContentPages)
    query = query.filter(and_(models.AppContentPages.id == id))
    app_content_pages_edited_record = query.first()

    if app_content_pages_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "title": title,
            "content": content,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(app_content_pages_edited_record, key, value)

        db.commit()

        db.refresh(app_content_pages_edited_record)

        app_content_pages_edited_record = (
            app_content_pages_edited_record.to_dict()
            if hasattr(app_content_pages_edited_record, "to_dict")
            else vars(app_content_pages_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_content_pages_edited_record": app_content_pages_edited_record},
    }
    return res


async def get_user_notification_settings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserNotificationSettings)
    query = query.filter(and_(models.UserNotificationSettings.id == id))

    user_notification_settings_one = query.first()

    user_notification_settings_one = (
        (
            user_notification_settings_one.to_dict()
            if hasattr(user_notification_settings_one, "to_dict")
            else vars(user_notification_settings_one)
        )
        if user_notification_settings_one
        else user_notification_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_notification_settings_one": user_notification_settings_one},
    }
    return res


async def get_instructor_earnings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InstructorEarnings)
    query = query.filter(and_(models.InstructorEarnings.id == id))

    instructor_earnings_one = query.first()

    instructor_earnings_one = (
        (
            instructor_earnings_one.to_dict()
            if hasattr(instructor_earnings_one, "to_dict")
            else vars(instructor_earnings_one)
        )
        if instructor_earnings_one
        else instructor_earnings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructor_earnings_one": instructor_earnings_one},
    }
    return res


async def post_instructor_earnings(
    request: Request,
    db: Session,
    raw_data: schemas.PostInstructorEarnings,
):
    instructor_id: Union[int, float] = raw_data.instructor_id
    course_id: Union[int, float] = raw_data.course_id
    source_type: str = raw_data.source_type
    gross_amount: float = raw_data.gross_amount
    platform_fee: float = raw_data.platform_fee
    net_amount: float = raw_data.net_amount
    currency: str = raw_data.currency
    transaction_ref: str = raw_data.transaction_ref
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    record_to_be_added = {
        "currency": currency,
        "course_id": course_id,
        "net_amount": net_amount,
        "source_type": source_type,
        "earned_at_dt": earned_at_dt,
        "gross_amount": gross_amount,
        "platform_fee": platform_fee,
        "instructor_id": instructor_id,
        "transaction_ref": transaction_ref,
    }
    new_instructor_earnings = models.InstructorEarnings(**record_to_be_added)
    db.add(new_instructor_earnings)
    db.commit()
    db.refresh(new_instructor_earnings)
    instructor_earnings_inserted_record = new_instructor_earnings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "instructor_earnings_inserted_record": instructor_earnings_inserted_record
        },
    }
    return res


async def put_instructor_earnings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutInstructorEarningsId,
):
    id: str = raw_data.id
    instructor_id: Union[int, float] = raw_data.instructor_id
    course_id: Union[int, float] = raw_data.course_id
    source_type: str = raw_data.source_type
    gross_amount: float = raw_data.gross_amount
    platform_fee: float = raw_data.platform_fee
    net_amount: float = raw_data.net_amount
    currency: str = raw_data.currency
    transaction_ref: str = raw_data.transaction_ref
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    query = db.query(models.InstructorEarnings)
    query = query.filter(and_(models.InstructorEarnings.id == id))
    instructor_earnings_edited_record = query.first()

    if instructor_earnings_edited_record:
        for key, value in {
            "id": id,
            "currency": currency,
            "course_id": course_id,
            "net_amount": net_amount,
            "source_type": source_type,
            "earned_at_dt": earned_at_dt,
            "gross_amount": gross_amount,
            "platform_fee": platform_fee,
            "instructor_id": instructor_id,
            "transaction_ref": transaction_ref,
        }.items():
            setattr(instructor_earnings_edited_record, key, value)

        db.commit()

        db.refresh(instructor_earnings_edited_record)

        instructor_earnings_edited_record = (
            instructor_earnings_edited_record.to_dict()
            if hasattr(instructor_earnings_edited_record, "to_dict")
            else vars(instructor_earnings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "instructor_earnings_edited_record": instructor_earnings_edited_record
        },
    }
    return res


async def delete_instructor_earnings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.InstructorEarnings)
    query = query.filter(and_(models.InstructorEarnings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        instructor_earnings_deleted = record_to_delete.to_dict()
    else:
        instructor_earnings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"instructor_earnings_deleted": instructor_earnings_deleted},
    }
    return res


async def get_daily_goals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DailyGoals)
    query = query.filter(and_(models.DailyGoals.id == id))

    daily_goals_one = query.first()

    daily_goals_one = (
        (
            daily_goals_one.to_dict()
            if hasattr(daily_goals_one, "to_dict")
            else vars(daily_goals_one)
        )
        if daily_goals_one
        else daily_goals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_goals_one": daily_goals_one},
    }
    return res


async def delete_app_content_pages_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AppContentPages)
    query = query.filter(and_(models.AppContentPages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        app_content_pages_deleted = record_to_delete.to_dict()
    else:
        app_content_pages_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"app_content_pages_deleted": app_content_pages_deleted},
    }
    return res


async def post_daily_goals(
    request: Request,
    db: Session,
    raw_data: schemas.PostDailyGoals,
):
    user_id: Union[int, float] = raw_data.user_id
    goal_date: str = convert_to_datetime(raw_data.goal_date)
    target_practice_minutes: Union[int, float] = raw_data.target_practice_minutes
    actual_practice_minutes: Union[int, float] = raw_data.actual_practice_minutes
    lessons_target: Union[int, float] = raw_data.lessons_target
    lessons_completed: Union[int, float] = raw_data.lessons_completed
    is_achieved: Union[int, float] = raw_data.is_achieved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "goal_date": goal_date,
        "is_achieved": is_achieved,
        "created_at_dt": created_at_dt,
        "lessons_target": lessons_target,
        "lessons_completed": lessons_completed,
        "actual_practice_minutes": actual_practice_minutes,
        "target_practice_minutes": target_practice_minutes,
    }
    new_daily_goals = models.DailyGoals(**record_to_be_added)
    db.add(new_daily_goals)
    db.commit()
    db.refresh(new_daily_goals)
    daily_goals_inserted_record = new_daily_goals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_goals_inserted_record": daily_goals_inserted_record},
    }
    return res


async def put_daily_goals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDailyGoalsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    goal_date: str = convert_to_datetime(raw_data.goal_date)
    target_practice_minutes: Union[int, float] = raw_data.target_practice_minutes
    actual_practice_minutes: Union[int, float] = raw_data.actual_practice_minutes
    lessons_target: Union[int, float] = raw_data.lessons_target
    lessons_completed: Union[int, float] = raw_data.lessons_completed
    is_achieved: Union[int, float] = raw_data.is_achieved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.DailyGoals)
    query = query.filter(and_(models.DailyGoals.id == id))
    daily_goals_edited_record = query.first()

    if daily_goals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "goal_date": goal_date,
            "is_achieved": is_achieved,
            "created_at_dt": created_at_dt,
            "lessons_target": lessons_target,
            "lessons_completed": lessons_completed,
            "actual_practice_minutes": actual_practice_minutes,
            "target_practice_minutes": target_practice_minutes,
        }.items():
            setattr(daily_goals_edited_record, key, value)

        db.commit()

        db.refresh(daily_goals_edited_record)

        daily_goals_edited_record = (
            daily_goals_edited_record.to_dict()
            if hasattr(daily_goals_edited_record, "to_dict")
            else vars(daily_goals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_goals_edited_record": daily_goals_edited_record},
    }
    return res


async def get_user_challenges(
    request: Request,
    db: Session,
):

    query = db.query(models.UserChallenges)

    user_challenges_all = query.all()
    user_challenges_all = (
        [new_data.to_dict() for new_data in user_challenges_all]
        if user_challenges_all
        else user_challenges_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_challenges_all": user_challenges_all},
    }
    return res


async def delete_community_posts_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CommunityPosts)
    query = query.filter(and_(models.CommunityPosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        community_posts_deleted = record_to_delete.to_dict()
    else:
        community_posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"community_posts_deleted": community_posts_deleted},
    }
    return res


async def get_badges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Badges)
    query = query.filter(and_(models.Badges.id == id))

    badges_one = query.first()

    badges_one = (
        (badges_one.to_dict() if hasattr(badges_one, "to_dict") else vars(badges_one))
        if badges_one
        else badges_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"badges_one": badges_one},
    }
    return res


async def post_badges(
    request: Request,
    db: Session,
    raw_data: schemas.PostBadges,
):
    name: str = raw_data.name
    description: str = raw_data.description
    icon_url: str = raw_data.icon_url
    badge_type: str = raw_data.badge_type
    criteria_value: Union[int, float] = raw_data.criteria_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "icon_url": icon_url,
        "badge_type": badge_type,
        "description": description,
        "created_at_dt": created_at_dt,
        "criteria_value": criteria_value,
    }
    new_badges = models.Badges(**record_to_be_added)
    db.add(new_badges)
    db.commit()
    db.refresh(new_badges)
    badges_inserted_record = new_badges.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"badges_inserted_record": badges_inserted_record},
    }
    return res


async def put_badges_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutBadgesId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    icon_url: str = raw_data.icon_url
    badge_type: str = raw_data.badge_type
    criteria_value: Union[int, float] = raw_data.criteria_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Badges)
    query = query.filter(and_(models.Badges.id == id))
    badges_edited_record = query.first()

    if badges_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "icon_url": icon_url,
            "badge_type": badge_type,
            "description": description,
            "created_at_dt": created_at_dt,
            "criteria_value": criteria_value,
        }.items():
            setattr(badges_edited_record, key, value)

        db.commit()

        db.refresh(badges_edited_record)

        badges_edited_record = (
            badges_edited_record.to_dict()
            if hasattr(badges_edited_record, "to_dict")
            else vars(badges_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"badges_edited_record": badges_edited_record},
    }
    return res


async def post_student_groups(
    request: Request,
    db: Session,
    raw_data: schemas.PostStudentGroups,
):
    name: str = raw_data.name
    description: str = raw_data.description
    cover_image_url: str = raw_data.cover_image_url
    dance_category: str = raw_data.dance_category
    creator_id: Union[int, float] = raw_data.creator_id
    member_count: Union[int, float] = raw_data.member_count
    is_private: Union[int, float] = raw_data.is_private
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "creator_id": creator_id,
        "is_private": is_private,
        "description": description,
        "member_count": member_count,
        "created_at_dt": created_at_dt,
        "dance_category": dance_category,
        "cover_image_url": cover_image_url,
    }
    new_student_groups = models.StudentGroups(**record_to_be_added)
    db.add(new_student_groups)
    db.commit()
    db.refresh(new_student_groups)
    student_groups_inserted_record = new_student_groups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_groups_inserted_record": student_groups_inserted_record},
    }
    return res


async def get_ai_roadmaps_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiRoadmaps)
    query = query.filter(and_(models.AiRoadmaps.id == id))

    ai_roadmaps_one = query.first()

    ai_roadmaps_one = (
        (
            ai_roadmaps_one.to_dict()
            if hasattr(ai_roadmaps_one, "to_dict")
            else vars(ai_roadmaps_one)
        )
        if ai_roadmaps_one
        else ai_roadmaps_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_roadmaps_one": ai_roadmaps_one},
    }
    return res


async def post_ai_roadmaps(
    request: Request,
    db: Session,
    raw_data: schemas.PostAiRoadmaps,
):
    user_id: Union[int, float] = raw_data.user_id
    dance_category: str = raw_data.dance_category
    current_level: str = raw_data.current_level
    roadmap_data: str = raw_data.roadmap_data
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "roadmap_data": roadmap_data,
        "current_level": current_level,
        "updated_at_dt": updated_at_dt,
        "dance_category": dance_category,
        "generated_at_dt": generated_at_dt,
    }
    new_ai_roadmaps = models.AiRoadmaps(**record_to_be_added)
    db.add(new_ai_roadmaps)
    db.commit()
    db.refresh(new_ai_roadmaps)
    ai_roadmaps_inserted_record = new_ai_roadmaps.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_roadmaps_inserted_record": ai_roadmaps_inserted_record},
    }
    return res


async def put_ai_roadmaps_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAiRoadmapsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    dance_category: str = raw_data.dance_category
    current_level: str = raw_data.current_level
    roadmap_data: str = raw_data.roadmap_data
    generated_at_dt: str = convert_to_datetime(raw_data.generated_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.AiRoadmaps)
    query = query.filter(and_(models.AiRoadmaps.id == id))
    ai_roadmaps_edited_record = query.first()

    if ai_roadmaps_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "roadmap_data": roadmap_data,
            "current_level": current_level,
            "updated_at_dt": updated_at_dt,
            "dance_category": dance_category,
            "generated_at_dt": generated_at_dt,
        }.items():
            setattr(ai_roadmaps_edited_record, key, value)

        db.commit()

        db.refresh(ai_roadmaps_edited_record)

        ai_roadmaps_edited_record = (
            ai_roadmaps_edited_record.to_dict()
            if hasattr(ai_roadmaps_edited_record, "to_dict")
            else vars(ai_roadmaps_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_roadmaps_edited_record": ai_roadmaps_edited_record},
    }
    return res


async def delete_ai_roadmaps_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.AiRoadmaps)
    query = query.filter(and_(models.AiRoadmaps.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ai_roadmaps_deleted = record_to_delete.to_dict()
    else:
        ai_roadmaps_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ai_roadmaps_deleted": ai_roadmaps_deleted},
    }
    return res


async def get_offline_downloads(
    request: Request,
    db: Session,
):

    query = db.query(models.OfflineDownloads)

    offline_downloads_all = query.all()
    offline_downloads_all = (
        [new_data.to_dict() for new_data in offline_downloads_all]
        if offline_downloads_all
        else offline_downloads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_downloads_all": offline_downloads_all},
    }
    return res


async def post_courses(
    request: Request,
    db: Session,
    raw_data: schemas.PostCourses,
):
    instructor_id: Union[int, float] = raw_data.instructor_id
    title: str = raw_data.title
    description: str = raw_data.description
    dance_category: str = raw_data.dance_category
    level: str = raw_data.level
    thumbnail_url: str = raw_data.thumbnail_url
    price: float = raw_data.price
    total_lessons: Union[int, float] = raw_data.total_lessons
    total_duration_seconds: Union[int, float] = raw_data.total_duration_seconds
    is_published: Union[int, float] = raw_data.is_published
    is_premium: Union[int, float] = raw_data.is_premium
    tags: str = raw_data.tags
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "tags": tags,
        "level": level,
        "price": price,
        "title": title,
        "is_premium": is_premium,
        "description": description,
        "is_published": is_published,
        "created_at_dt": created_at_dt,
        "instructor_id": instructor_id,
        "thumbnail_url": thumbnail_url,
        "total_lessons": total_lessons,
        "updated_at_dt": updated_at_dt,
        "dance_category": dance_category,
        "total_duration_seconds": total_duration_seconds,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_courses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCoursesId,
):
    id: str = raw_data.id
    instructor_id: Union[int, float] = raw_data.instructor_id
    title: str = raw_data.title
    description: str = raw_data.description
    dance_category: str = raw_data.dance_category
    level: str = raw_data.level
    thumbnail_url: str = raw_data.thumbnail_url
    price: float = raw_data.price
    total_lessons: Union[int, float] = raw_data.total_lessons
    total_duration_seconds: Union[int, float] = raw_data.total_duration_seconds
    is_published: Union[int, float] = raw_data.is_published
    is_premium: Union[int, float] = raw_data.is_premium
    tags: str = raw_data.tags
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "tags": tags,
            "level": level,
            "price": price,
            "title": title,
            "is_premium": is_premium,
            "description": description,
            "is_published": is_published,
            "created_at_dt": created_at_dt,
            "instructor_id": instructor_id,
            "thumbnail_url": thumbnail_url,
            "total_lessons": total_lessons,
            "updated_at_dt": updated_at_dt,
            "dance_category": dance_category,
            "total_duration_seconds": total_duration_seconds,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()

        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def delete_courses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def delete_course_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CourseReviews)
    query = query.filter(and_(models.CourseReviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        course_reviews_deleted = record_to_delete.to_dict()
    else:
        course_reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"course_reviews_deleted": course_reviews_deleted},
    }
    return res


async def post_user_notification_settings(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserNotificationSettings,
):
    user_id: Union[int, float] = raw_data.user_id
    streak_reminders: Union[int, float] = raw_data.streak_reminders
    challenge_alerts: Union[int, float] = raw_data.challenge_alerts
    community_interactions: Union[int, float] = raw_data.community_interactions
    new_lesson_alerts: Union[int, float] = raw_data.new_lesson_alerts
    live_class_reminders: Union[int, float] = raw_data.live_class_reminders
    marketing_emails: Union[int, float] = raw_data.marketing_emails
    push_enabled: Union[int, float] = raw_data.push_enabled
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "push_enabled": push_enabled,
        "updated_at_dt": updated_at_dt,
        "challenge_alerts": challenge_alerts,
        "marketing_emails": marketing_emails,
        "streak_reminders": streak_reminders,
        "new_lesson_alerts": new_lesson_alerts,
        "live_class_reminders": live_class_reminders,
        "community_interactions": community_interactions,
    }
    new_user_notification_settings = models.UserNotificationSettings(
        **record_to_be_added
    )
    db.add(new_user_notification_settings)
    db.commit()
    db.refresh(new_user_notification_settings)
    user_notification_settings_inserted_record = (
        new_user_notification_settings.to_dict()
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_notification_settings_inserted_record": user_notification_settings_inserted_record
        },
    }
    return res


async def put_user_notification_settings_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserNotificationSettingsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    streak_reminders: Union[int, float] = raw_data.streak_reminders
    challenge_alerts: Union[int, float] = raw_data.challenge_alerts
    community_interactions: Union[int, float] = raw_data.community_interactions
    new_lesson_alerts: Union[int, float] = raw_data.new_lesson_alerts
    live_class_reminders: Union[int, float] = raw_data.live_class_reminders
    marketing_emails: Union[int, float] = raw_data.marketing_emails
    push_enabled: Union[int, float] = raw_data.push_enabled
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserNotificationSettings)
    query = query.filter(and_(models.UserNotificationSettings.id == id))
    user_notification_settings_edited_record = query.first()

    if user_notification_settings_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "push_enabled": push_enabled,
            "updated_at_dt": updated_at_dt,
            "challenge_alerts": challenge_alerts,
            "marketing_emails": marketing_emails,
            "streak_reminders": streak_reminders,
            "new_lesson_alerts": new_lesson_alerts,
            "live_class_reminders": live_class_reminders,
            "community_interactions": community_interactions,
        }.items():
            setattr(user_notification_settings_edited_record, key, value)

        db.commit()

        db.refresh(user_notification_settings_edited_record)

        user_notification_settings_edited_record = (
            user_notification_settings_edited_record.to_dict()
            if hasattr(user_notification_settings_edited_record, "to_dict")
            else vars(user_notification_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_notification_settings_edited_record": user_notification_settings_edited_record
        },
    }
    return res


async def delete_user_notification_settings_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserNotificationSettings)
    query = query.filter(and_(models.UserNotificationSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_notification_settings_deleted = record_to_delete.to_dict()
    else:
        user_notification_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_notification_settings_deleted": user_notification_settings_deleted
        },
    }
    return res


async def delete_daily_goals_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.DailyGoals)
    query = query.filter(and_(models.DailyGoals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        daily_goals_deleted = record_to_delete.to_dict()
    else:
        daily_goals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"daily_goals_deleted": daily_goals_deleted},
    }
    return res


async def delete_badges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Badges)
    query = query.filter(and_(models.Badges.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        badges_deleted = record_to_delete.to_dict()
    else:
        badges_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"badges_deleted": badges_deleted},
    }
    return res


async def get_practice_sessions(
    request: Request,
    db: Session,
):

    query = db.query(models.PracticeSessions)

    practice_sessions_all = query.all()
    practice_sessions_all = (
        [new_data.to_dict() for new_data in practice_sessions_all]
        if practice_sessions_all
        else practice_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"practice_sessions_all": practice_sessions_all},
    }
    return res


async def get_practice_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PracticeSessions)
    query = query.filter(and_(models.PracticeSessions.id == id))

    practice_sessions_one = query.first()

    practice_sessions_one = (
        (
            practice_sessions_one.to_dict()
            if hasattr(practice_sessions_one, "to_dict")
            else vars(practice_sessions_one)
        )
        if practice_sessions_one
        else practice_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"practice_sessions_one": practice_sessions_one},
    }
    return res


async def post_practice_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostPracticeSessions,
):
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    accuracy_score: float = raw_data.accuracy_score
    grade: str = raw_data.grade
    joint_errors_log: str = raw_data.joint_errors_log
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    session_date_dt: str = convert_to_datetime(raw_data.session_date_dt)

    record_to_be_added = {
        "grade": grade,
        "user_id": user_id,
        "lesson_id": lesson_id,
        "accuracy_score": accuracy_score,
        "session_date_dt": session_date_dt,
        "duration_seconds": duration_seconds,
        "joint_errors_log": joint_errors_log,
    }
    new_practice_sessions = models.PracticeSessions(**record_to_be_added)
    db.add(new_practice_sessions)
    db.commit()
    db.refresh(new_practice_sessions)
    practice_sessions_inserted_record = new_practice_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "practice_sessions_inserted_record": practice_sessions_inserted_record
        },
    }
    return res


async def put_practice_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPracticeSessionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    accuracy_score: float = raw_data.accuracy_score
    grade: str = raw_data.grade
    joint_errors_log: str = raw_data.joint_errors_log
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    session_date_dt: str = convert_to_datetime(raw_data.session_date_dt)

    query = db.query(models.PracticeSessions)
    query = query.filter(and_(models.PracticeSessions.id == id))
    practice_sessions_edited_record = query.first()

    if practice_sessions_edited_record:
        for key, value in {
            "id": id,
            "grade": grade,
            "user_id": user_id,
            "lesson_id": lesson_id,
            "accuracy_score": accuracy_score,
            "session_date_dt": session_date_dt,
            "duration_seconds": duration_seconds,
            "joint_errors_log": joint_errors_log,
        }.items():
            setattr(practice_sessions_edited_record, key, value)

        db.commit()

        db.refresh(practice_sessions_edited_record)

        practice_sessions_edited_record = (
            practice_sessions_edited_record.to_dict()
            if hasattr(practice_sessions_edited_record, "to_dict")
            else vars(practice_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"practice_sessions_edited_record": practice_sessions_edited_record},
    }
    return res


async def get_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(
    request: Request,
    db: Session,
    raw_data: schemas.PostNotifications,
):
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    body: str = raw_data.body
    notification_type: str = raw_data.notification_type
    reference_type: str = raw_data.reference_type
    reference_id: Union[int, float] = raw_data.reference_id
    is_read: Union[int, float] = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "body": body,
        "title": title,
        "is_read": is_read,
        "user_id": user_id,
        "reference_id": reference_id,
        "created_at_dt": created_at_dt,
        "reference_type": reference_type,
        "notification_type": notification_type,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def put_notifications_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutNotificationsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    title: str = raw_data.title
    body: str = raw_data.body
    notification_type: str = raw_data.notification_type
    reference_type: str = raw_data.reference_type
    reference_id: Union[int, float] = raw_data.reference_id
    is_read: Union[int, float] = raw_data.is_read
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "title": title,
            "is_read": is_read,
            "user_id": user_id,
            "reference_id": reference_id,
            "created_at_dt": created_at_dt,
            "reference_type": reference_type,
            "notification_type": notification_type,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()

        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def delete_notifications_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res


async def get_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_live_class_registrations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LiveClassRegistrations)
    query = query.filter(and_(models.LiveClassRegistrations.id == id))

    live_class_registrations_one = query.first()

    live_class_registrations_one = (
        (
            live_class_registrations_one.to_dict()
            if hasattr(live_class_registrations_one, "to_dict")
            else vars(live_class_registrations_one)
        )
        if live_class_registrations_one
        else live_class_registrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_class_registrations_one": live_class_registrations_one},
    }
    return res


async def post_live_class_registrations(
    request: Request,
    db: Session,
    raw_data: schemas.PostLiveClassRegistrations,
):
    live_class_id: Union[int, float] = raw_data.live_class_id
    user_id: Union[int, float] = raw_data.user_id
    registered_at_dt: str = convert_to_datetime(raw_data.registered_at_dt)
    attended: Union[int, float] = raw_data.attended

    record_to_be_added = {
        "user_id": user_id,
        "attended": attended,
        "live_class_id": live_class_id,
        "registered_at_dt": registered_at_dt,
    }
    new_live_class_registrations = models.LiveClassRegistrations(**record_to_be_added)
    db.add(new_live_class_registrations)
    db.commit()
    db.refresh(new_live_class_registrations)
    live_class_registrations_inserted_record = new_live_class_registrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "live_class_registrations_inserted_record": live_class_registrations_inserted_record
        },
    }
    return res


async def put_live_class_registrations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLiveClassRegistrationsId,
):
    id: str = raw_data.id
    live_class_id: Union[int, float] = raw_data.live_class_id
    user_id: Union[int, float] = raw_data.user_id
    registered_at_dt: str = convert_to_datetime(raw_data.registered_at_dt)
    attended: Union[int, float] = raw_data.attended

    query = db.query(models.LiveClassRegistrations)
    query = query.filter(and_(models.LiveClassRegistrations.id == id))
    live_class_registrations_edited_record = query.first()

    if live_class_registrations_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "attended": attended,
            "live_class_id": live_class_id,
            "registered_at_dt": registered_at_dt,
        }.items():
            setattr(live_class_registrations_edited_record, key, value)

        db.commit()

        db.refresh(live_class_registrations_edited_record)

        live_class_registrations_edited_record = (
            live_class_registrations_edited_record.to_dict()
            if hasattr(live_class_registrations_edited_record, "to_dict")
            else vars(live_class_registrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "live_class_registrations_edited_record": live_class_registrations_edited_record
        },
    }
    return res


async def delete_live_class_registrations_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LiveClassRegistrations)
    query = query.filter(and_(models.LiveClassRegistrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        live_class_registrations_deleted = record_to_delete.to_dict()
    else:
        live_class_registrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_class_registrations_deleted": live_class_registrations_deleted},
    }
    return res


async def get_lesson_completions(
    request: Request,
    db: Session,
):

    query = db.query(models.LessonCompletions)

    lesson_completions_all = query.all()
    lesson_completions_all = (
        [new_data.to_dict() for new_data in lesson_completions_all]
        if lesson_completions_all
        else lesson_completions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lesson_completions_all": lesson_completions_all},
    }
    return res


async def put_live_classes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLiveClassesId,
):
    id: str = raw_data.id
    instructor_id: Union[int, float] = raw_data.instructor_id
    course_id: Union[int, float] = raw_data.course_id
    title: str = raw_data.title
    description: str = raw_data.description
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    scheduled_end_dt: str = convert_to_datetime(raw_data.scheduled_end_dt)
    meeting_url: str = raw_data.meeting_url
    max_participants: Union[int, float] = raw_data.max_participants
    enrolled_count: Union[int, float] = raw_data.enrolled_count
    status: str = raw_data.status
    recording_url: str = raw_data.recording_url
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.LiveClasses)
    query = query.filter(and_(models.LiveClasses.id == id))
    live_classes_edited_record = query.first()

    if live_classes_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "course_id": course_id,
            "description": description,
            "meeting_url": meeting_url,
            "created_at_dt": created_at_dt,
            "instructor_id": instructor_id,
            "recording_url": recording_url,
            "enrolled_count": enrolled_count,
            "max_participants": max_participants,
            "scheduled_end_dt": scheduled_end_dt,
            "scheduled_start_dt": scheduled_start_dt,
        }.items():
            setattr(live_classes_edited_record, key, value)

        db.commit()

        db.refresh(live_classes_edited_record)

        live_classes_edited_record = (
            live_classes_edited_record.to_dict()
            if hasattr(live_classes_edited_record, "to_dict")
            else vars(live_classes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_classes_edited_record": live_classes_edited_record},
    }
    return res


async def delete_live_classes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LiveClasses)
    query = query.filter(and_(models.LiveClasses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        live_classes_deleted = record_to_delete.to_dict()
    else:
        live_classes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"live_classes_deleted": live_classes_deleted},
    }
    return res


async def get_leaderboard_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    leaderboard_entries_one = query.first()

    leaderboard_entries_one = (
        (
            leaderboard_entries_one.to_dict()
            if hasattr(leaderboard_entries_one, "to_dict")
            else vars(leaderboard_entries_one)
        )
        if leaderboard_entries_one
        else leaderboard_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_one": leaderboard_entries_one},
    }
    return res


async def post_leaderboard_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaderboardEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    leaderboard_type: str = raw_data.leaderboard_type
    dance_category: str = raw_data.dance_category
    xp_points: Union[int, float] = raw_data.xp_points
    rank: Union[int, float] = raw_data.rank
    period_start_dt: str = convert_to_datetime(raw_data.period_start_dt)
    period_end_dt: str = convert_to_datetime(raw_data.period_end_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "rank": rank,
        "user_id": user_id,
        "xp_points": xp_points,
        "period_end_dt": period_end_dt,
        "updated_at_dt": updated_at_dt,
        "dance_category": dance_category,
        "period_start_dt": period_start_dt,
        "leaderboard_type": leaderboard_type,
    }
    new_leaderboard_entries = models.LeaderboardEntries(**record_to_be_added)
    db.add(new_leaderboard_entries)
    db.commit()
    db.refresh(new_leaderboard_entries)
    leaderboard_entries_inserted_record = new_leaderboard_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_inserted_record": leaderboard_entries_inserted_record
        },
    }
    return res


async def put_leaderboard_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaderboardEntriesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    leaderboard_type: str = raw_data.leaderboard_type
    dance_category: str = raw_data.dance_category
    xp_points: Union[int, float] = raw_data.xp_points
    rank: Union[int, float] = raw_data.rank
    period_start_dt: str = convert_to_datetime(raw_data.period_start_dt)
    period_end_dt: str = convert_to_datetime(raw_data.period_end_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))
    leaderboard_entries_edited_record = query.first()

    if leaderboard_entries_edited_record:
        for key, value in {
            "id": id,
            "rank": rank,
            "user_id": user_id,
            "xp_points": xp_points,
            "period_end_dt": period_end_dt,
            "updated_at_dt": updated_at_dt,
            "dance_category": dance_category,
            "period_start_dt": period_start_dt,
            "leaderboard_type": leaderboard_type,
        }.items():
            setattr(leaderboard_entries_edited_record, key, value)

        db.commit()

        db.refresh(leaderboard_entries_edited_record)

        leaderboard_entries_edited_record = (
            leaderboard_entries_edited_record.to_dict()
            if hasattr(leaderboard_entries_edited_record, "to_dict")
            else vars(leaderboard_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "leaderboard_entries_edited_record": leaderboard_entries_edited_record
        },
    }
    return res


async def delete_leaderboard_entries_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LeaderboardEntries)
    query = query.filter(and_(models.LeaderboardEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leaderboard_entries_deleted = record_to_delete.to_dict()
    else:
        leaderboard_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leaderboard_entries_deleted": leaderboard_entries_deleted},
    }
    return res


async def get_user_challenges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserChallenges)
    query = query.filter(and_(models.UserChallenges.id == id))

    user_challenges_one = query.first()

    user_challenges_one = (
        (
            user_challenges_one.to_dict()
            if hasattr(user_challenges_one, "to_dict")
            else vars(user_challenges_one)
        )
        if user_challenges_one
        else user_challenges_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_challenges_one": user_challenges_one},
    }
    return res


async def post_user_challenges(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserChallenges,
):
    user_id: Union[int, float] = raw_data.user_id
    challenge_id: Union[int, float] = raw_data.challenge_id
    status: str = raw_data.status
    progress: Union[int, float] = raw_data.progress
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "progress": progress,
        "challenge_id": challenge_id,
        "joined_at_dt": joined_at_dt,
        "completed_at_dt": completed_at_dt,
    }
    new_user_challenges = models.UserChallenges(**record_to_be_added)
    db.add(new_user_challenges)
    db.commit()
    db.refresh(new_user_challenges)
    user_challenges_inserted_record = new_user_challenges.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_challenges_inserted_record": user_challenges_inserted_record},
    }
    return res


async def put_user_challenges_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserChallengesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    challenge_id: Union[int, float] = raw_data.challenge_id
    status: str = raw_data.status
    progress: Union[int, float] = raw_data.progress
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.UserChallenges)
    query = query.filter(and_(models.UserChallenges.id == id))
    user_challenges_edited_record = query.first()

    if user_challenges_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "progress": progress,
            "challenge_id": challenge_id,
            "joined_at_dt": joined_at_dt,
            "completed_at_dt": completed_at_dt,
        }.items():
            setattr(user_challenges_edited_record, key, value)

        db.commit()

        db.refresh(user_challenges_edited_record)

        user_challenges_edited_record = (
            user_challenges_edited_record.to_dict()
            if hasattr(user_challenges_edited_record, "to_dict")
            else vars(user_challenges_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_challenges_edited_record": user_challenges_edited_record},
    }
    return res


async def delete_user_challenges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserChallenges)
    query = query.filter(and_(models.UserChallenges.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_challenges_deleted = record_to_delete.to_dict()
    else:
        user_challenges_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_challenges_deleted": user_challenges_deleted},
    }
    return res


async def put_student_groups_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutStudentGroupsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    description: str = raw_data.description
    cover_image_url: str = raw_data.cover_image_url
    dance_category: str = raw_data.dance_category
    creator_id: Union[int, float] = raw_data.creator_id
    member_count: Union[int, float] = raw_data.member_count
    is_private: Union[int, float] = raw_data.is_private
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StudentGroups)
    query = query.filter(and_(models.StudentGroups.id == id))
    student_groups_edited_record = query.first()

    if student_groups_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "creator_id": creator_id,
            "is_private": is_private,
            "description": description,
            "member_count": member_count,
            "created_at_dt": created_at_dt,
            "dance_category": dance_category,
            "cover_image_url": cover_image_url,
        }.items():
            setattr(student_groups_edited_record, key, value)

        db.commit()

        db.refresh(student_groups_edited_record)

        student_groups_edited_record = (
            student_groups_edited_record.to_dict()
            if hasattr(student_groups_edited_record, "to_dict")
            else vars(student_groups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_groups_edited_record": student_groups_edited_record},
    }
    return res


async def delete_student_groups_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.StudentGroups)
    query = query.filter(and_(models.StudentGroups.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        student_groups_deleted = record_to_delete.to_dict()
    else:
        student_groups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"student_groups_deleted": student_groups_deleted},
    }
    return res


async def get_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    bio: str = raw_data.bio
    role: str = raw_data.role
    subscription_tier: str = raw_data.subscription_tier
    xp_points: Union[int, float] = raw_data.xp_points
    current_streak: Union[int, float] = raw_data.current_streak
    longest_streak: Union[int, float] = raw_data.longest_streak
    preferred_dance_categories: str = raw_data.preferred_dance_categories
    theme_preference: str = raw_data.theme_preference
    language: str = raw_data.language
    is_instructor_verified: Union[int, float] = raw_data.is_instructor_verified
    last_active_at_dt: str = convert_to_datetime(raw_data.last_active_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "bio": bio,
        "role": role,
        "user_id": user_id,
        "language": language,
        "xp_points": xp_points,
        "avatar_url": avatar_url,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "theme_preference": theme_preference,
        "last_active_at_dt": last_active_at_dt,
        "subscription_tier": subscription_tier,
        "is_instructor_verified": is_instructor_verified,
        "preferred_dance_categories": preferred_dance_categories,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    bio: str = raw_data.bio
    role: str = raw_data.role
    subscription_tier: str = raw_data.subscription_tier
    xp_points: Union[int, float] = raw_data.xp_points
    current_streak: Union[int, float] = raw_data.current_streak
    longest_streak: Union[int, float] = raw_data.longest_streak
    preferred_dance_categories: str = raw_data.preferred_dance_categories
    theme_preference: str = raw_data.theme_preference
    language: str = raw_data.language
    is_instructor_verified: Union[int, float] = raw_data.is_instructor_verified
    last_active_at_dt: str = convert_to_datetime(raw_data.last_active_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "role": role,
            "user_id": user_id,
            "language": language,
            "xp_points": xp_points,
            "avatar_url": avatar_url,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "current_streak": current_streak,
            "longest_streak": longest_streak,
            "theme_preference": theme_preference,
            "last_active_at_dt": last_active_at_dt,
            "subscription_tier": subscription_tier,
            "is_instructor_verified": is_instructor_verified,
            "preferred_dance_categories": preferred_dance_categories,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_lessons_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Lessons)
    query = query.filter(and_(models.Lessons.id == id))

    lessons_one = query.first()

    lessons_one = (
        (
            lessons_one.to_dict()
            if hasattr(lessons_one, "to_dict")
            else vars(lessons_one)
        )
        if lessons_one
        else lessons_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lessons_one": lessons_one},
    }
    return res


async def post_lessons(
    request: Request,
    db: Session,
    raw_data: schemas.PostLessons,
):
    course_id: Union[int, float] = raw_data.course_id
    title: str = raw_data.title
    lesson_order: Union[int, float] = raw_data.lesson_order
    video_url: str = raw_data.video_url
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    has_pose_detection: Union[int, float] = raw_data.has_pose_detection
    pose_reference_data_url: str = raw_data.pose_reference_data_url
    notes_content: str = raw_data.notes_content
    is_downloadable: Union[int, float] = raw_data.is_downloadable
    is_free_preview: Union[int, float] = raw_data.is_free_preview
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "course_id": course_id,
        "video_url": video_url,
        "lesson_order": lesson_order,
        "created_at_dt": created_at_dt,
        "notes_content": notes_content,
        "updated_at_dt": updated_at_dt,
        "is_downloadable": is_downloadable,
        "is_free_preview": is_free_preview,
        "duration_seconds": duration_seconds,
        "has_pose_detection": has_pose_detection,
        "pose_reference_data_url": pose_reference_data_url,
    }
    new_lessons = models.Lessons(**record_to_be_added)
    db.add(new_lessons)
    db.commit()
    db.refresh(new_lessons)
    lessons_inserted_record = new_lessons.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lessons_inserted_record": lessons_inserted_record},
    }
    return res


async def put_lessons_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLessonsId,
):
    id: str = raw_data.id
    course_id: Union[int, float] = raw_data.course_id
    title: str = raw_data.title
    lesson_order: Union[int, float] = raw_data.lesson_order
    video_url: str = raw_data.video_url
    duration_seconds: Union[int, float] = raw_data.duration_seconds
    has_pose_detection: Union[int, float] = raw_data.has_pose_detection
    pose_reference_data_url: str = raw_data.pose_reference_data_url
    notes_content: str = raw_data.notes_content
    is_downloadable: Union[int, float] = raw_data.is_downloadable
    is_free_preview: Union[int, float] = raw_data.is_free_preview
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Lessons)
    query = query.filter(and_(models.Lessons.id == id))
    lessons_edited_record = query.first()

    if lessons_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "course_id": course_id,
            "video_url": video_url,
            "lesson_order": lesson_order,
            "created_at_dt": created_at_dt,
            "notes_content": notes_content,
            "updated_at_dt": updated_at_dt,
            "is_downloadable": is_downloadable,
            "is_free_preview": is_free_preview,
            "duration_seconds": duration_seconds,
            "has_pose_detection": has_pose_detection,
            "pose_reference_data_url": pose_reference_data_url,
        }.items():
            setattr(lessons_edited_record, key, value)

        db.commit()

        db.refresh(lessons_edited_record)

        lessons_edited_record = (
            lessons_edited_record.to_dict()
            if hasattr(lessons_edited_record, "to_dict")
            else vars(lessons_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lessons_edited_record": lessons_edited_record},
    }
    return res


async def delete_lessons_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Lessons)
    query = query.filter(and_(models.Lessons.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lessons_deleted = record_to_delete.to_dict()
    else:
        lessons_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lessons_deleted": lessons_deleted},
    }
    return res


async def get_post_comments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))

    post_comments_one = query.first()

    post_comments_one = (
        (
            post_comments_one.to_dict()
            if hasattr(post_comments_one, "to_dict")
            else vars(post_comments_one)
        )
        if post_comments_one
        else post_comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_one": post_comments_one},
    }
    return res


async def post_post_comments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPostComments,
):
    post_id: Union[int, float] = raw_data.post_id
    author_id: Union[int, float] = raw_data.author_id
    parent_comment_id: Union[int, float] = raw_data.parent_comment_id
    content: str = raw_data.content
    likes_count: Union[int, float] = raw_data.likes_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "content": content,
        "post_id": post_id,
        "author_id": author_id,
        "likes_count": likes_count,
        "created_at_dt": created_at_dt,
        "updated_at_dt": updated_at_dt,
        "parent_comment_id": parent_comment_id,
    }
    new_post_comments = models.PostComments(**record_to_be_added)
    db.add(new_post_comments)
    db.commit()
    db.refresh(new_post_comments)
    post_comments_inserted_record = new_post_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_inserted_record": post_comments_inserted_record},
    }
    return res


async def put_post_comments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPostCommentsId,
):
    id: str = raw_data.id
    post_id: Union[int, float] = raw_data.post_id
    author_id: Union[int, float] = raw_data.author_id
    parent_comment_id: Union[int, float] = raw_data.parent_comment_id
    content: str = raw_data.content
    likes_count: Union[int, float] = raw_data.likes_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))
    post_comments_edited_record = query.first()

    if post_comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "post_id": post_id,
            "author_id": author_id,
            "likes_count": likes_count,
            "created_at_dt": created_at_dt,
            "updated_at_dt": updated_at_dt,
            "parent_comment_id": parent_comment_id,
        }.items():
            setattr(post_comments_edited_record, key, value)

        db.commit()

        db.refresh(post_comments_edited_record)

        post_comments_edited_record = (
            post_comments_edited_record.to_dict()
            if hasattr(post_comments_edited_record, "to_dict")
            else vars(post_comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_edited_record": post_comments_edited_record},
    }
    return res


async def delete_post_comments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PostComments)
    query = query.filter(and_(models.PostComments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_comments_deleted = record_to_delete.to_dict()
    else:
        post_comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_comments_deleted": post_comments_deleted},
    }
    return res


async def delete_practice_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PracticeSessions)
    query = query.filter(and_(models.PracticeSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        practice_sessions_deleted = record_to_delete.to_dict()
    else:
        practice_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"practice_sessions_deleted": practice_sessions_deleted},
    }
    return res


async def get_post_likes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PostLikes)
    query = query.filter(and_(models.PostLikes.id == id))

    post_likes_one = query.first()

    post_likes_one = (
        (
            post_likes_one.to_dict()
            if hasattr(post_likes_one, "to_dict")
            else vars(post_likes_one)
        )
        if post_likes_one
        else post_likes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_likes_one": post_likes_one},
    }
    return res


async def post_post_likes(
    request: Request,
    db: Session,
    raw_data: schemas.PostPostLikes,
):
    user_id: Union[int, float] = raw_data.user_id
    post_id: Union[int, float] = raw_data.post_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "post_id": post_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_post_likes = models.PostLikes(**record_to_be_added)
    db.add(new_post_likes)
    db.commit()
    db.refresh(new_post_likes)
    post_likes_inserted_record = new_post_likes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_likes_inserted_record": post_likes_inserted_record},
    }
    return res


async def put_post_likes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPostLikesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    post_id: Union[int, float] = raw_data.post_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PostLikes)
    query = query.filter(and_(models.PostLikes.id == id))
    post_likes_edited_record = query.first()

    if post_likes_edited_record:
        for key, value in {
            "id": id,
            "post_id": post_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(post_likes_edited_record, key, value)

        db.commit()

        db.refresh(post_likes_edited_record)

        post_likes_edited_record = (
            post_likes_edited_record.to_dict()
            if hasattr(post_likes_edited_record, "to_dict")
            else vars(post_likes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_likes_edited_record": post_likes_edited_record},
    }
    return res


async def delete_post_likes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PostLikes)
    query = query.filter(and_(models.PostLikes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        post_likes_deleted = record_to_delete.to_dict()
    else:
        post_likes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"post_likes_deleted": post_likes_deleted},
    }
    return res


async def get_mentorship_sessions(
    request: Request,
    db: Session,
):

    query = db.query(models.MentorshipSessions)

    mentorship_sessions_all = query.all()
    mentorship_sessions_all = (
        [new_data.to_dict() for new_data in mentorship_sessions_all]
        if mentorship_sessions_all
        else mentorship_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mentorship_sessions_all": mentorship_sessions_all},
    }
    return res


async def get_mentorship_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MentorshipSessions)
    query = query.filter(and_(models.MentorshipSessions.id == id))

    mentorship_sessions_one = query.first()

    mentorship_sessions_one = (
        (
            mentorship_sessions_one.to_dict()
            if hasattr(mentorship_sessions_one, "to_dict")
            else vars(mentorship_sessions_one)
        )
        if mentorship_sessions_one
        else mentorship_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mentorship_sessions_one": mentorship_sessions_one},
    }
    return res


async def post_mentorship_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostMentorshipSessions,
):
    student_id: Union[int, float] = raw_data.student_id
    instructor_id: Union[int, float] = raw_data.instructor_id
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    scheduled_end_dt: str = convert_to_datetime(raw_data.scheduled_end_dt)
    status: str = raw_data.status
    meeting_url: str = raw_data.meeting_url
    notes: str = raw_data.notes
    rating: float = raw_data.rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "rating": rating,
        "status": status,
        "student_id": student_id,
        "meeting_url": meeting_url,
        "created_at_dt": created_at_dt,
        "instructor_id": instructor_id,
        "scheduled_end_dt": scheduled_end_dt,
        "scheduled_start_dt": scheduled_start_dt,
    }
    new_mentorship_sessions = models.MentorshipSessions(**record_to_be_added)
    db.add(new_mentorship_sessions)
    db.commit()
    db.refresh(new_mentorship_sessions)
    mentorship_sessions_inserted_record = new_mentorship_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mentorship_sessions_inserted_record": mentorship_sessions_inserted_record
        },
    }
    return res


async def put_mentorship_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMentorshipSessionsId,
):
    id: str = raw_data.id
    student_id: Union[int, float] = raw_data.student_id
    instructor_id: Union[int, float] = raw_data.instructor_id
    scheduled_start_dt: str = convert_to_datetime(raw_data.scheduled_start_dt)
    scheduled_end_dt: str = convert_to_datetime(raw_data.scheduled_end_dt)
    status: str = raw_data.status
    meeting_url: str = raw_data.meeting_url
    notes: str = raw_data.notes
    rating: float = raw_data.rating
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MentorshipSessions)
    query = query.filter(and_(models.MentorshipSessions.id == id))
    mentorship_sessions_edited_record = query.first()

    if mentorship_sessions_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "rating": rating,
            "status": status,
            "student_id": student_id,
            "meeting_url": meeting_url,
            "created_at_dt": created_at_dt,
            "instructor_id": instructor_id,
            "scheduled_end_dt": scheduled_end_dt,
            "scheduled_start_dt": scheduled_start_dt,
        }.items():
            setattr(mentorship_sessions_edited_record, key, value)

        db.commit()

        db.refresh(mentorship_sessions_edited_record)

        mentorship_sessions_edited_record = (
            mentorship_sessions_edited_record.to_dict()
            if hasattr(mentorship_sessions_edited_record, "to_dict")
            else vars(mentorship_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mentorship_sessions_edited_record": mentorship_sessions_edited_record
        },
    }
    return res


async def put_user_badges_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserBadgesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    badge_id: Union[int, float] = raw_data.badge_id
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    query = db.query(models.UserBadges)
    query = query.filter(and_(models.UserBadges.id == id))
    user_badges_edited_record = query.first()

    if user_badges_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "badge_id": badge_id,
            "earned_at_dt": earned_at_dt,
        }.items():
            setattr(user_badges_edited_record, key, value)

        db.commit()

        db.refresh(user_badges_edited_record)

        user_badges_edited_record = (
            user_badges_edited_record.to_dict()
            if hasattr(user_badges_edited_record, "to_dict")
            else vars(user_badges_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_badges_edited_record": user_badges_edited_record},
    }
    return res


async def get_subscription_plans(
    request: Request,
    db: Session,
):

    query = db.query(models.SubscriptionPlans)

    subscription_plans_all = query.all()
    subscription_plans_all = (
        [new_data.to_dict() for new_data in subscription_plans_all]
        if subscription_plans_all
        else subscription_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_all": subscription_plans_all},
    }
    return res


async def get_payout_requests(
    request: Request,
    db: Session,
):

    query = db.query(models.PayoutRequests)

    payout_requests_all = query.all()
    payout_requests_all = (
        [new_data.to_dict() for new_data in payout_requests_all]
        if payout_requests_all
        else payout_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payout_requests_all": payout_requests_all},
    }
    return res


async def get_user_follows(
    request: Request,
    db: Session,
):

    query = db.query(models.UserFollows)

    user_follows_all = query.all()
    user_follows_all = (
        [new_data.to_dict() for new_data in user_follows_all]
        if user_follows_all
        else user_follows_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_follows_all": user_follows_all},
    }
    return res


async def get_user_follows_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserFollows)
    query = query.filter(and_(models.UserFollows.id == id))

    user_follows_one = query.first()

    user_follows_one = (
        (
            user_follows_one.to_dict()
            if hasattr(user_follows_one, "to_dict")
            else vars(user_follows_one)
        )
        if user_follows_one
        else user_follows_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_follows_one": user_follows_one},
    }
    return res


async def get_payout_requests_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PayoutRequests)
    query = query.filter(and_(models.PayoutRequests.id == id))

    payout_requests_one = query.first()

    payout_requests_one = (
        (
            payout_requests_one.to_dict()
            if hasattr(payout_requests_one, "to_dict")
            else vars(payout_requests_one)
        )
        if payout_requests_one
        else payout_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payout_requests_one": payout_requests_one},
    }
    return res


async def get_offline_downloads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OfflineDownloads)
    query = query.filter(and_(models.OfflineDownloads.id == id))

    offline_downloads_one = query.first()

    offline_downloads_one = (
        (
            offline_downloads_one.to_dict()
            if hasattr(offline_downloads_one, "to_dict")
            else vars(offline_downloads_one)
        )
        if offline_downloads_one
        else offline_downloads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_downloads_one": offline_downloads_one},
    }
    return res


async def post_offline_downloads(
    request: Request,
    db: Session,
    raw_data: schemas.PostOfflineDownloads,
):
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    file_size_bytes: Union[int, float] = raw_data.file_size_bytes
    status: str = raw_data.status
    downloaded_at_dt: str = convert_to_datetime(raw_data.downloaded_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "lesson_id": lesson_id,
        "created_at_dt": created_at_dt,
        "expires_at_dt": expires_at_dt,
        "file_size_bytes": file_size_bytes,
        "downloaded_at_dt": downloaded_at_dt,
    }
    new_offline_downloads = models.OfflineDownloads(**record_to_be_added)
    db.add(new_offline_downloads)
    db.commit()
    db.refresh(new_offline_downloads)
    offline_downloads_inserted_record = new_offline_downloads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "offline_downloads_inserted_record": offline_downloads_inserted_record
        },
    }
    return res


async def put_offline_downloads_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutOfflineDownloadsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    file_size_bytes: Union[int, float] = raw_data.file_size_bytes
    status: str = raw_data.status
    downloaded_at_dt: str = convert_to_datetime(raw_data.downloaded_at_dt)
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.OfflineDownloads)
    query = query.filter(and_(models.OfflineDownloads.id == id))
    offline_downloads_edited_record = query.first()

    if offline_downloads_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "lesson_id": lesson_id,
            "created_at_dt": created_at_dt,
            "expires_at_dt": expires_at_dt,
            "file_size_bytes": file_size_bytes,
            "downloaded_at_dt": downloaded_at_dt,
        }.items():
            setattr(offline_downloads_edited_record, key, value)

        db.commit()

        db.refresh(offline_downloads_edited_record)

        offline_downloads_edited_record = (
            offline_downloads_edited_record.to_dict()
            if hasattr(offline_downloads_edited_record, "to_dict")
            else vars(offline_downloads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_downloads_edited_record": offline_downloads_edited_record},
    }
    return res


async def delete_offline_downloads_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.OfflineDownloads)
    query = query.filter(and_(models.OfflineDownloads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        offline_downloads_deleted = record_to_delete.to_dict()
    else:
        offline_downloads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"offline_downloads_deleted": offline_downloads_deleted},
    }
    return res


async def post_payout_requests(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayoutRequests,
):
    instructor_id: Union[int, float] = raw_data.instructor_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    payout_method: str = raw_data.payout_method
    status: str = raw_data.status
    requested_at_dt: str = convert_to_datetime(raw_data.requested_at_dt)
    processed_at_dt: str = convert_to_datetime(raw_data.processed_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "currency": currency,
        "instructor_id": instructor_id,
        "payout_method": payout_method,
        "processed_at_dt": processed_at_dt,
        "requested_at_dt": requested_at_dt,
    }
    new_payout_requests = models.PayoutRequests(**record_to_be_added)
    db.add(new_payout_requests)
    db.commit()
    db.refresh(new_payout_requests)
    payout_requests_inserted_record = new_payout_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payout_requests_inserted_record": payout_requests_inserted_record},
    }
    return res


async def put_payout_requests_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPayoutRequestsId,
):
    id: str = raw_data.id
    instructor_id: Union[int, float] = raw_data.instructor_id
    amount: float = raw_data.amount
    currency: str = raw_data.currency
    payout_method: str = raw_data.payout_method
    status: str = raw_data.status
    requested_at_dt: str = convert_to_datetime(raw_data.requested_at_dt)
    processed_at_dt: str = convert_to_datetime(raw_data.processed_at_dt)

    query = db.query(models.PayoutRequests)
    query = query.filter(and_(models.PayoutRequests.id == id))
    payout_requests_edited_record = query.first()

    if payout_requests_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "currency": currency,
            "instructor_id": instructor_id,
            "payout_method": payout_method,
            "processed_at_dt": processed_at_dt,
            "requested_at_dt": requested_at_dt,
        }.items():
            setattr(payout_requests_edited_record, key, value)

        db.commit()

        db.refresh(payout_requests_edited_record)

        payout_requests_edited_record = (
            payout_requests_edited_record.to_dict()
            if hasattr(payout_requests_edited_record, "to_dict")
            else vars(payout_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payout_requests_edited_record": payout_requests_edited_record},
    }
    return res


async def delete_payout_requests_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.PayoutRequests)
    query = query.filter(and_(models.PayoutRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payout_requests_deleted = record_to_delete.to_dict()
    else:
        payout_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payout_requests_deleted": payout_requests_deleted},
    }
    return res


async def get_subscription_plans_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))

    subscription_plans_one = query.first()

    subscription_plans_one = (
        (
            subscription_plans_one.to_dict()
            if hasattr(subscription_plans_one, "to_dict")
            else vars(subscription_plans_one)
        )
        if subscription_plans_one
        else subscription_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_one": subscription_plans_one},
    }
    return res


async def post_subscription_plans(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubscriptionPlans,
):
    name: str = raw_data.name
    tier: str = raw_data.tier
    price_monthly: float = raw_data.price_monthly
    price_yearly: float = raw_data.price_yearly
    features: str = raw_data.features
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "tier": tier,
        "features": features,
        "is_active": is_active,
        "price_yearly": price_yearly,
        "created_at_dt": created_at_dt,
        "price_monthly": price_monthly,
    }
    new_subscription_plans = models.SubscriptionPlans(**record_to_be_added)
    db.add(new_subscription_plans)
    db.commit()
    db.refresh(new_subscription_plans)
    subscription_plans_inserted_record = new_subscription_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "subscription_plans_inserted_record": subscription_plans_inserted_record
        },
    }
    return res


async def put_subscription_plans_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubscriptionPlansId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    tier: str = raw_data.tier
    price_monthly: float = raw_data.price_monthly
    price_yearly: float = raw_data.price_yearly
    features: str = raw_data.features
    is_active: Union[int, float] = raw_data.is_active
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))
    subscription_plans_edited_record = query.first()

    if subscription_plans_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "tier": tier,
            "features": features,
            "is_active": is_active,
            "price_yearly": price_yearly,
            "created_at_dt": created_at_dt,
            "price_monthly": price_monthly,
        }.items():
            setattr(subscription_plans_edited_record, key, value)

        db.commit()

        db.refresh(subscription_plans_edited_record)

        subscription_plans_edited_record = (
            subscription_plans_edited_record.to_dict()
            if hasattr(subscription_plans_edited_record, "to_dict")
            else vars(subscription_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_edited_record": subscription_plans_edited_record},
    }
    return res


async def delete_subscription_plans_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SubscriptionPlans)
    query = query.filter(and_(models.SubscriptionPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscription_plans_deleted = record_to_delete.to_dict()
    else:
        subscription_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscription_plans_deleted": subscription_plans_deleted},
    }
    return res


async def post_user_follows(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserFollows,
):
    follower_id: Union[int, float] = raw_data.follower_id
    following_id: Union[int, float] = raw_data.following_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "follower_id": follower_id,
        "following_id": following_id,
        "created_at_dt": created_at_dt,
    }
    new_user_follows = models.UserFollows(**record_to_be_added)
    db.add(new_user_follows)
    db.commit()
    db.refresh(new_user_follows)
    user_follows_inserted_record = new_user_follows.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_follows_inserted_record": user_follows_inserted_record},
    }
    return res


async def put_user_follows_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserFollowsId,
):
    id: str = raw_data.id
    follower_id: Union[int, float] = raw_data.follower_id
    following_id: Union[int, float] = raw_data.following_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserFollows)
    query = query.filter(and_(models.UserFollows.id == id))
    user_follows_edited_record = query.first()

    if user_follows_edited_record:
        for key, value in {
            "id": id,
            "follower_id": follower_id,
            "following_id": following_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_follows_edited_record, key, value)

        db.commit()

        db.refresh(user_follows_edited_record)

        user_follows_edited_record = (
            user_follows_edited_record.to_dict()
            if hasattr(user_follows_edited_record, "to_dict")
            else vars(user_follows_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_follows_edited_record": user_follows_edited_record},
    }
    return res


async def delete_user_follows_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserFollows)
    query = query.filter(and_(models.UserFollows.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_follows_deleted = record_to_delete.to_dict()
    else:
        user_follows_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_follows_deleted": user_follows_deleted},
    }
    return res


async def get_skill_assessments(
    request: Request,
    db: Session,
):

    query = db.query(models.SkillAssessments)

    skill_assessments_all = query.all()
    skill_assessments_all = (
        [new_data.to_dict() for new_data in skill_assessments_all]
        if skill_assessments_all
        else skill_assessments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skill_assessments_all": skill_assessments_all},
    }
    return res


async def get_lesson_completions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LessonCompletions)
    query = query.filter(and_(models.LessonCompletions.id == id))

    lesson_completions_one = query.first()

    lesson_completions_one = (
        (
            lesson_completions_one.to_dict()
            if hasattr(lesson_completions_one, "to_dict")
            else vars(lesson_completions_one)
        )
        if lesson_completions_one
        else lesson_completions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lesson_completions_one": lesson_completions_one},
    }
    return res


async def post_lesson_completions(
    request: Request,
    db: Session,
    raw_data: schemas.PostLessonCompletions,
):
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    enrollment_id: Union[int, float] = raw_data.enrollment_id
    xp_earned: Union[int, float] = raw_data.xp_earned
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "lesson_id": lesson_id,
        "xp_earned": xp_earned,
        "enrollment_id": enrollment_id,
        "completed_at_dt": completed_at_dt,
    }
    new_lesson_completions = models.LessonCompletions(**record_to_be_added)
    db.add(new_lesson_completions)
    db.commit()
    db.refresh(new_lesson_completions)
    lesson_completions_inserted_record = new_lesson_completions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "lesson_completions_inserted_record": lesson_completions_inserted_record
        },
    }
    return res


async def put_lesson_completions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLessonCompletionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    lesson_id: Union[int, float] = raw_data.lesson_id
    enrollment_id: Union[int, float] = raw_data.enrollment_id
    xp_earned: Union[int, float] = raw_data.xp_earned
    completed_at_dt: str = convert_to_datetime(raw_data.completed_at_dt)

    query = db.query(models.LessonCompletions)
    query = query.filter(and_(models.LessonCompletions.id == id))
    lesson_completions_edited_record = query.first()

    if lesson_completions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "lesson_id": lesson_id,
            "xp_earned": xp_earned,
            "enrollment_id": enrollment_id,
            "completed_at_dt": completed_at_dt,
        }.items():
            setattr(lesson_completions_edited_record, key, value)

        db.commit()

        db.refresh(lesson_completions_edited_record)

        lesson_completions_edited_record = (
            lesson_completions_edited_record.to_dict()
            if hasattr(lesson_completions_edited_record, "to_dict")
            else vars(lesson_completions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lesson_completions_edited_record": lesson_completions_edited_record},
    }
    return res


async def delete_lesson_completions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LessonCompletions)
    query = query.filter(and_(models.LessonCompletions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lesson_completions_deleted = record_to_delete.to_dict()
    else:
        lesson_completions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lesson_completions_deleted": lesson_completions_deleted},
    }
    return res


async def delete_mentorship_sessions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.MentorshipSessions)
    query = query.filter(and_(models.MentorshipSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mentorship_sessions_deleted = record_to_delete.to_dict()
    else:
        mentorship_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mentorship_sessions_deleted": mentorship_sessions_deleted},
    }
    return res


async def delete_user_badges_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserBadges)
    query = query.filter(and_(models.UserBadges.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_badges_deleted = record_to_delete.to_dict()
    else:
        user_badges_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_badges_deleted": user_badges_deleted},
    }
    return res


async def get_skill_assessments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SkillAssessments)
    query = query.filter(and_(models.SkillAssessments.id == id))

    skill_assessments_one = query.first()

    skill_assessments_one = (
        (
            skill_assessments_one.to_dict()
            if hasattr(skill_assessments_one, "to_dict")
            else vars(skill_assessments_one)
        )
        if skill_assessments_one
        else skill_assessments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skill_assessments_one": skill_assessments_one},
    }
    return res


async def post_skill_assessments(
    request: Request,
    db: Session,
    raw_data: schemas.PostSkillAssessments,
):
    user_id: Union[int, float] = raw_data.user_id
    dance_category: str = raw_data.dance_category
    assessed_level: str = raw_data.assessed_level
    score: float = raw_data.score
    posture_score: float = raw_data.posture_score
    rhythm_score: float = raw_data.rhythm_score
    expression_score: float = raw_data.expression_score
    footwork_score: float = raw_data.footwork_score
    assessed_at_dt: str = convert_to_datetime(raw_data.assessed_at_dt)

    record_to_be_added = {
        "score": score,
        "user_id": user_id,
        "rhythm_score": rhythm_score,
        "posture_score": posture_score,
        "assessed_at_dt": assessed_at_dt,
        "assessed_level": assessed_level,
        "dance_category": dance_category,
        "footwork_score": footwork_score,
        "expression_score": expression_score,
    }
    new_skill_assessments = models.SkillAssessments(**record_to_be_added)
    db.add(new_skill_assessments)
    db.commit()
    db.refresh(new_skill_assessments)
    skill_assessments_inserted_record = new_skill_assessments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "skill_assessments_inserted_record": skill_assessments_inserted_record
        },
    }
    return res


async def put_skill_assessments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSkillAssessmentsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    dance_category: str = raw_data.dance_category
    assessed_level: str = raw_data.assessed_level
    score: float = raw_data.score
    posture_score: float = raw_data.posture_score
    rhythm_score: float = raw_data.rhythm_score
    expression_score: float = raw_data.expression_score
    footwork_score: float = raw_data.footwork_score
    assessed_at_dt: str = convert_to_datetime(raw_data.assessed_at_dt)

    query = db.query(models.SkillAssessments)
    query = query.filter(and_(models.SkillAssessments.id == id))
    skill_assessments_edited_record = query.first()

    if skill_assessments_edited_record:
        for key, value in {
            "id": id,
            "score": score,
            "user_id": user_id,
            "rhythm_score": rhythm_score,
            "posture_score": posture_score,
            "assessed_at_dt": assessed_at_dt,
            "assessed_level": assessed_level,
            "dance_category": dance_category,
            "footwork_score": footwork_score,
            "expression_score": expression_score,
        }.items():
            setattr(skill_assessments_edited_record, key, value)

        db.commit()

        db.refresh(skill_assessments_edited_record)

        skill_assessments_edited_record = (
            skill_assessments_edited_record.to_dict()
            if hasattr(skill_assessments_edited_record, "to_dict")
            else vars(skill_assessments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skill_assessments_edited_record": skill_assessments_edited_record},
    }
    return res


async def delete_skill_assessments_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.SkillAssessments)
    query = query.filter(and_(models.SkillAssessments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        skill_assessments_deleted = record_to_delete.to_dict()
    else:
        skill_assessments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"skill_assessments_deleted": skill_assessments_deleted},
    }
    return res


async def get_library_resources_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LibraryResources)
    query = query.filter(and_(models.LibraryResources.id == id))

    library_resources_one = query.first()

    library_resources_one = (
        (
            library_resources_one.to_dict()
            if hasattr(library_resources_one, "to_dict")
            else vars(library_resources_one)
        )
        if library_resources_one
        else library_resources_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"library_resources_one": library_resources_one},
    }
    return res


async def post_library_resources(
    request: Request,
    db: Session,
    raw_data: schemas.PostLibraryResources,
):
    title: str = raw_data.title
    resource_type: str = raw_data.resource_type
    dance_category: str = raw_data.dance_category
    description: str = raw_data.description
    file_url: str = raw_data.file_url
    thumbnail_url: str = raw_data.thumbnail_url
    author_id: Union[int, float] = raw_data.author_id
    is_premium: Union[int, float] = raw_data.is_premium
    view_count: Union[int, float] = raw_data.view_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "title": title,
        "file_url": file_url,
        "author_id": author_id,
        "is_premium": is_premium,
        "view_count": view_count,
        "description": description,
        "created_at_dt": created_at_dt,
        "resource_type": resource_type,
        "thumbnail_url": thumbnail_url,
        "updated_at_dt": updated_at_dt,
        "dance_category": dance_category,
    }
    new_library_resources = models.LibraryResources(**record_to_be_added)
    db.add(new_library_resources)
    db.commit()
    db.refresh(new_library_resources)
    library_resources_inserted_record = new_library_resources.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "library_resources_inserted_record": library_resources_inserted_record
        },
    }
    return res


async def put_library_resources_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLibraryResourcesId,
):
    id: str = raw_data.id
    title: str = raw_data.title
    resource_type: str = raw_data.resource_type
    dance_category: str = raw_data.dance_category
    description: str = raw_data.description
    file_url: str = raw_data.file_url
    thumbnail_url: str = raw_data.thumbnail_url
    author_id: Union[int, float] = raw_data.author_id
    is_premium: Union[int, float] = raw_data.is_premium
    view_count: Union[int, float] = raw_data.view_count
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.LibraryResources)
    query = query.filter(and_(models.LibraryResources.id == id))
    library_resources_edited_record = query.first()

    if library_resources_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "file_url": file_url,
            "author_id": author_id,
            "is_premium": is_premium,
            "view_count": view_count,
            "description": description,
            "created_at_dt": created_at_dt,
            "resource_type": resource_type,
            "thumbnail_url": thumbnail_url,
            "updated_at_dt": updated_at_dt,
            "dance_category": dance_category,
        }.items():
            setattr(library_resources_edited_record, key, value)

        db.commit()

        db.refresh(library_resources_edited_record)

        library_resources_edited_record = (
            library_resources_edited_record.to_dict()
            if hasattr(library_resources_edited_record, "to_dict")
            else vars(library_resources_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"library_resources_edited_record": library_resources_edited_record},
    }
    return res


async def delete_library_resources_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.LibraryResources)
    query = query.filter(and_(models.LibraryResources.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        library_resources_deleted = record_to_delete.to_dict()
    else:
        library_resources_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"library_resources_deleted": library_resources_deleted},
    }
    return res
