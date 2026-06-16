from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class AiChatMessages(Base):
    __tablename__ = "ai_chat_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    session_id = Column(Integer)
    sender = Column(String)
    message_text = Column(String)
    message_type = Column(String)
    metadata = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiChatSessions(Base):
    __tablename__ = "ai_chat_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    session_title = Column(String, nullable=True)
    started_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    last_message_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AiRoadmaps(Base):
    __tablename__ = "ai_roadmaps"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    dance_category = Column(String)
    current_level = Column(String)
    roadmap_data = Column(String)
    generated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class AppContentPages(Base):
    __tablename__ = "app_content_pages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    slug = Column(String)
    title = Column(String)
    content = Column(String)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Badges(Base):
    __tablename__ = "badges"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String, nullable=True)
    icon_url = Column(String, nullable=True)
    badge_type = Column(String)
    criteria_value = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Challenges(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    description = Column(String, nullable=True)
    challenge_type = Column(String)
    dance_category = Column(String, nullable=True)
    xp_reward = Column(Integer)
    badge_id = Column(Integer, nullable=True)
    start_dt = Column(DateTime, server_default=text_sql("now()"))
    end_dt = Column(DateTime, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CommunityPosts(Base):
    __tablename__ = "community_posts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    author_id = Column(Integer)
    media_url = Column(String, nullable=True)
    media_type = Column(String, nullable=True)
    caption = Column(String, nullable=True)
    dance_category = Column(String, nullable=True)
    likes_count = Column(Integer)
    comments_count = Column(Integer)
    is_competition_entry = Column(Integer)
    competition_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CompetitionEntries(Base):
    __tablename__ = "competition_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    competition_id = Column(Integer)
    user_id = Column(Integer)
    post_id = Column(Integer, nullable=True)
    score = Column(Float, nullable=True)
    rank = Column(Integer, nullable=True)
    submitted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ContactMessages(Base):
    __tablename__ = "contact_messages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    email = Column(String)
    subject = Column(String)
    message = Column(String)
    is_resolved = Column(Integer)
    submitted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CourseReviews(Base):
    __tablename__ = "course_reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(Integer)
    user_id = Column(Integer)
    rating = Column(Float)
    review_text = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Courses(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    instructor_id = Column(Integer)
    title = Column(String)
    description = Column(String, nullable=True)
    dance_category = Column(String)
    level = Column(String)
    thumbnail_url = Column(String, nullable=True)
    price = Column(Float)
    total_lessons = Column(Integer)
    total_duration_seconds = Column(Integer)
    is_published = Column(Integer)
    is_premium = Column(Integer)
    tags = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DailyGoals(Base):
    __tablename__ = "daily_goals"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    goal_date = Column(String)
    target_practice_minutes = Column(Integer)
    actual_practice_minutes = Column(Integer)
    lessons_target = Column(Integer)
    lessons_completed = Column(Integer)
    is_achieved = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class DanceCompetitions(Base):
    __tablename__ = "dance_competitions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    description = Column(String, nullable=True)
    dance_category = Column(String, nullable=True)
    organizer_id = Column(Integer)
    prize_description = Column(String, nullable=True)
    start_dt = Column(DateTime, server_default=text_sql("now()"))
    end_dt = Column(DateTime, server_default=text_sql("now()"))
    max_participants = Column(Integer, nullable=True)
    participant_count = Column(Integer)
    status = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Enrollments(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    course_id = Column(Integer)
    progress = Column(Integer)
    completed_lessons_count = Column(Integer)
    enrolled_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    last_accessed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FaqItems(Base):
    __tablename__ = "faq_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    question = Column(String)
    answer = Column(String)
    category = Column(String, nullable=True)
    display_order = Column(Integer)
    is_published = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class FeedbackSubmissions(Base):
    __tablename__ = "feedback_submissions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    subject = Column(String)
    message = Column(String)
    feedback_type = Column(String)
    status = Column(String)
    submitted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ForumReplies(Base):
    __tablename__ = "forum_replies"

    id = Column(Integer, primary_key=True, autoincrement=True)
    thread_id = Column(Integer)
    author_id = Column(Integer)
    parent_reply_id = Column(Integer, nullable=True)
    body = Column(String)
    likes_count = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ForumThreads(Base):
    __tablename__ = "forum_threads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer, nullable=True)
    author_id = Column(Integer)
    title = Column(String)
    body = Column(String)
    dance_category = Column(String, nullable=True)
    views_count = Column(Integer)
    replies_count = Column(Integer)
    is_pinned = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class GroupMembers(Base):
    __tablename__ = "group_members"

    id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(Integer)
    user_id = Column(Integer)
    role = Column(String)
    joined_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class InstructorEarnings(Base):
    __tablename__ = "instructor_earnings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    instructor_id = Column(Integer)
    course_id = Column(Integer, nullable=True)
    source_type = Column(String)
    gross_amount = Column(Float)
    platform_fee = Column(Float)
    net_amount = Column(Float)
    currency = Column(String)
    transaction_ref = Column(String, nullable=True)
    earned_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LeaderboardEntries(Base):
    __tablename__ = "leaderboard_entries"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    leaderboard_type = Column(String)
    dance_category = Column(String, nullable=True)
    xp_points = Column(Integer)
    rank = Column(Integer, nullable=True)
    period_start_dt = Column(DateTime, server_default=text_sql("now()"))
    period_end_dt = Column(DateTime, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LessonCompletions(Base):
    __tablename__ = "lesson_completions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    lesson_id = Column(Integer)
    enrollment_id = Column(Integer)
    xp_earned = Column(Integer)
    completed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Lessons(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    course_id = Column(Integer)
    title = Column(String)
    lesson_order = Column(Integer)
    video_url = Column(String, nullable=True)
    duration_seconds = Column(Integer)
    has_pose_detection = Column(Integer)
    pose_reference_data_url = Column(String, nullable=True)
    notes_content = Column(String, nullable=True)
    is_downloadable = Column(Integer)
    is_free_preview = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LibraryResources(Base):
    __tablename__ = "library_resources"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    resource_type = Column(String)
    dance_category = Column(String, nullable=True)
    description = Column(String, nullable=True)
    file_url = Column(String, nullable=True)
    thumbnail_url = Column(String, nullable=True)
    author_id = Column(Integer, nullable=True)
    is_premium = Column(Integer)
    view_count = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class LiveClassRegistrations(Base):
    __tablename__ = "live_class_registrations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    live_class_id = Column(Integer)
    user_id = Column(Integer)
    registered_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    attended = Column(Integer)


class LiveClasses(Base):
    __tablename__ = "live_classes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    instructor_id = Column(Integer)
    course_id = Column(Integer, nullable=True)
    title = Column(String)
    description = Column(String, nullable=True)
    scheduled_start_dt = Column(DateTime, server_default=text_sql("now()"))
    scheduled_end_dt = Column(DateTime, server_default=text_sql("now()"))
    meeting_url = Column(String, nullable=True)
    max_participants = Column(Integer, nullable=True)
    enrolled_count = Column(Integer)
    status = Column(String)
    recording_url = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class MentorshipSessions(Base):
    __tablename__ = "mentorship_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer)
    instructor_id = Column(Integer)
    scheduled_start_dt = Column(DateTime, server_default=text_sql("now()"))
    scheduled_end_dt = Column(DateTime, server_default=text_sql("now()"))
    status = Column(String)
    meeting_url = Column(String, nullable=True)
    notes = Column(String, nullable=True)
    rating = Column(Float, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Notifications(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    title = Column(String)
    body = Column(String)
    notification_type = Column(String)
    reference_type = Column(String, nullable=True)
    reference_id = Column(Integer, nullable=True)
    is_read = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class OfflineDownloads(Base):
    __tablename__ = "offline_downloads"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    lesson_id = Column(Integer)
    file_size_bytes = Column(Integer, nullable=True)
    status = Column(String)
    downloaded_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    expires_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PayoutRequests(Base):
    __tablename__ = "payout_requests"

    id = Column(Integer, primary_key=True, autoincrement=True)
    instructor_id = Column(Integer)
    amount = Column(Float)
    currency = Column(String)
    payout_method = Column(String, nullable=True)
    status = Column(String)
    requested_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    processed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PostComments(Base):
    __tablename__ = "post_comments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    post_id = Column(Integer)
    author_id = Column(Integer)
    parent_comment_id = Column(Integer, nullable=True)
    content = Column(String)
    likes_count = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PostLikes(Base):
    __tablename__ = "post_likes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    post_id = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class PracticeSessions(Base):
    __tablename__ = "practice_sessions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    lesson_id = Column(Integer)
    accuracy_score = Column(Float, nullable=True)
    grade = Column(String, nullable=True)
    joint_errors_log = Column(String, nullable=True)
    duration_seconds = Column(Integer)
    session_date_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Profiles(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    display_name = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    bio = Column(String, nullable=True)
    role = Column(String)
    subscription_tier = Column(String)
    xp_points = Column(Integer)
    current_streak = Column(Integer)
    longest_streak = Column(Integer)
    preferred_dance_categories = Column(String, nullable=True)
    theme_preference = Column(String, nullable=True)
    language = Column(String, nullable=True)
    is_instructor_verified = Column(Integer)
    last_active_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SkillAssessments(Base):
    __tablename__ = "skill_assessments"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    dance_category = Column(String)
    assessed_level = Column(String)
    score = Column(Float)
    posture_score = Column(Float, nullable=True)
    rhythm_score = Column(Float, nullable=True)
    expression_score = Column(Float, nullable=True)
    footwork_score = Column(Float, nullable=True)
    assessed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class StudentGroups(Base):
    __tablename__ = "student_groups"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    description = Column(String, nullable=True)
    cover_image_url = Column(String, nullable=True)
    dance_category = Column(String, nullable=True)
    creator_id = Column(Integer)
    member_count = Column(Integer)
    is_private = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class SubscriptionPlans(Base):
    __tablename__ = "subscription_plans"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    tier = Column(String)
    price_monthly = Column(Float)
    price_yearly = Column(Float)
    features = Column(String, nullable=True)
    is_active = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserBadges(Base):
    __tablename__ = "user_badges"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    badge_id = Column(Integer)
    earned_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserChallenges(Base):
    __tablename__ = "user_challenges"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    challenge_id = Column(Integer)
    status = Column(String)
    progress = Column(Integer)
    completed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    joined_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserFollows(Base):
    __tablename__ = "user_follows"

    id = Column(Integer, primary_key=True, autoincrement=True)
    follower_id = Column(Integer)
    following_id = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserNotificationSettings(Base):
    __tablename__ = "user_notification_settings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    streak_reminders = Column(Integer)
    challenge_alerts = Column(Integer)
    community_interactions = Column(Integer)
    new_lesson_alerts = Column(Integer)
    live_class_reminders = Column(Integer)
    marketing_emails = Column(Integer)
    push_enabled = Column(Integer)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserSubscriptions(Base):
    __tablename__ = "user_subscriptions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    plan_id = Column(Integer)
    billing_cycle = Column(String)
    status = Column(String)
    payment_provider = Column(String, nullable=True)
    payment_ref = Column(String, nullable=True)
    started_at_dt = Column(DateTime, server_default=text_sql("now()"))
    expires_at_dt = Column(DateTime, server_default=text_sql("now()"))
    cancelled_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


