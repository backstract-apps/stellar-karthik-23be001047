from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AiChatMessages(BaseModel):
    session_id: int
    sender: str
    message_text: str
    message_type: str
    metadata: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAiChatMessages(BaseModel):
    session_id: int
    sender: str
    message_text: str
    message_type: str
    metadata: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiChatSessions(BaseModel):
    user_id: int
    session_title: Optional[str]=None
    started_at_dt: Optional[Any]=None
    last_message_at_dt: Optional[Any]=None


class ReadAiChatSessions(BaseModel):
    user_id: int
    session_title: Optional[str]=None
    started_at_dt: Optional[Any]=None
    last_message_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AiRoadmaps(BaseModel):
    user_id: int
    dance_category: str
    current_level: str
    roadmap_data: str
    generated_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAiRoadmaps(BaseModel):
    user_id: int
    dance_category: str
    current_level: str
    roadmap_data: str
    generated_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AppContentPages(BaseModel):
    slug: str
    title: str
    content: str
    updated_at_dt: Optional[Any]=None


class ReadAppContentPages(BaseModel):
    slug: str
    title: str
    content: str
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Badges(BaseModel):
    name: str
    description: Optional[str]=None
    icon_url: Optional[str]=None
    badge_type: str
    criteria_value: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadBadges(BaseModel):
    name: str
    description: Optional[str]=None
    icon_url: Optional[str]=None
    badge_type: str
    criteria_value: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Challenges(BaseModel):
    title: str
    description: Optional[str]=None
    challenge_type: str
    dance_category: Optional[str]=None
    xp_reward: int
    badge_id: Optional[Union[int, float]]=None
    start_dt: Any
    end_dt: Any
    created_at_dt: Optional[Any]=None


class ReadChallenges(BaseModel):
    title: str
    description: Optional[str]=None
    challenge_type: str
    dance_category: Optional[str]=None
    xp_reward: int
    badge_id: Optional[Union[int, float]]=None
    start_dt: Any
    end_dt: Any
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CommunityPosts(BaseModel):
    author_id: int
    media_url: Optional[str]=None
    media_type: Optional[str]=None
    caption: Optional[str]=None
    dance_category: Optional[str]=None
    likes_count: int
    comments_count: int
    is_competition_entry: int
    competition_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCommunityPosts(BaseModel):
    author_id: int
    media_url: Optional[str]=None
    media_type: Optional[str]=None
    caption: Optional[str]=None
    dance_category: Optional[str]=None
    likes_count: int
    comments_count: int
    is_competition_entry: int
    competition_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CompetitionEntries(BaseModel):
    competition_id: int
    user_id: int
    post_id: Optional[Union[int, float]]=None
    score: Optional[float]=None
    rank: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None


class ReadCompetitionEntries(BaseModel):
    competition_id: int
    user_id: int
    post_id: Optional[Union[int, float]]=None
    score: Optional[float]=None
    rank: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ContactMessages(BaseModel):
    name: str
    email: str
    subject: str
    message: str
    is_resolved: int
    submitted_at_dt: Optional[Any]=None


class ReadContactMessages(BaseModel):
    name: str
    email: str
    subject: str
    message: str
    is_resolved: int
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CourseReviews(BaseModel):
    course_id: int
    user_id: int
    rating: float
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCourseReviews(BaseModel):
    course_id: int
    user_id: int
    rating: float
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    instructor_id: int
    title: str
    description: Optional[str]=None
    dance_category: str
    level: str
    thumbnail_url: Optional[str]=None
    price: float
    total_lessons: int
    total_duration_seconds: int
    is_published: int
    is_premium: int
    tags: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCourses(BaseModel):
    instructor_id: int
    title: str
    description: Optional[str]=None
    dance_category: str
    level: str
    thumbnail_url: Optional[str]=None
    price: float
    total_lessons: int
    total_duration_seconds: int
    is_published: int
    is_premium: int
    tags: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyGoals(BaseModel):
    user_id: int
    goal_date: str
    target_practice_minutes: int
    actual_practice_minutes: int
    lessons_target: int
    lessons_completed: int
    is_achieved: int
    created_at_dt: Optional[Any]=None


class ReadDailyGoals(BaseModel):
    user_id: int
    goal_date: str
    target_practice_minutes: int
    actual_practice_minutes: int
    lessons_target: int
    lessons_completed: int
    is_achieved: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DanceCompetitions(BaseModel):
    title: str
    description: Optional[str]=None
    dance_category: Optional[str]=None
    organizer_id: int
    prize_description: Optional[str]=None
    start_dt: Any
    end_dt: Any
    max_participants: Optional[Union[int, float]]=None
    participant_count: int
    status: str
    created_at_dt: Optional[Any]=None


class ReadDanceCompetitions(BaseModel):
    title: str
    description: Optional[str]=None
    dance_category: Optional[str]=None
    organizer_id: int
    prize_description: Optional[str]=None
    start_dt: Any
    end_dt: Any
    max_participants: Optional[Union[int, float]]=None
    participant_count: int
    status: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    user_id: int
    course_id: int
    progress: int
    completed_lessons_count: int
    enrolled_at_dt: Optional[Any]=None
    last_accessed_at_dt: Optional[Any]=None


class ReadEnrollments(BaseModel):
    user_id: int
    course_id: int
    progress: int
    completed_lessons_count: int
    enrolled_at_dt: Optional[Any]=None
    last_accessed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FaqItems(BaseModel):
    question: str
    answer: str
    category: Optional[str]=None
    display_order: int
    is_published: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadFaqItems(BaseModel):
    question: str
    answer: str
    category: Optional[str]=None
    display_order: int
    is_published: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FeedbackSubmissions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject: str
    message: str
    feedback_type: str
    status: str
    submitted_at_dt: Optional[Any]=None


class ReadFeedbackSubmissions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject: str
    message: str
    feedback_type: str
    status: str
    submitted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ForumReplies(BaseModel):
    thread_id: int
    author_id: int
    parent_reply_id: Optional[Union[int, float]]=None
    body: str
    likes_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadForumReplies(BaseModel):
    thread_id: int
    author_id: int
    parent_reply_id: Optional[Union[int, float]]=None
    body: str
    likes_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ForumThreads(BaseModel):
    group_id: Optional[Union[int, float]]=None
    author_id: int
    title: str
    body: str
    dance_category: Optional[str]=None
    views_count: int
    replies_count: int
    is_pinned: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadForumThreads(BaseModel):
    group_id: Optional[Union[int, float]]=None
    author_id: int
    title: str
    body: str
    dance_category: Optional[str]=None
    views_count: int
    replies_count: int
    is_pinned: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: str
    joined_at_dt: Optional[Any]=None


class ReadGroupMembers(BaseModel):
    group_id: int
    user_id: int
    role: str
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class InstructorEarnings(BaseModel):
    instructor_id: int
    course_id: Optional[Union[int, float]]=None
    source_type: str
    gross_amount: float
    platform_fee: float
    net_amount: float
    currency: str
    transaction_ref: Optional[str]=None
    earned_at_dt: Optional[Any]=None


class ReadInstructorEarnings(BaseModel):
    instructor_id: int
    course_id: Optional[Union[int, float]]=None
    source_type: str
    gross_amount: float
    platform_fee: float
    net_amount: float
    currency: str
    transaction_ref: Optional[str]=None
    earned_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaderboardEntries(BaseModel):
    user_id: int
    leaderboard_type: str
    dance_category: Optional[str]=None
    xp_points: int
    rank: Optional[Union[int, float]]=None
    period_start_dt: Any
    period_end_dt: Any
    updated_at_dt: Optional[Any]=None


class ReadLeaderboardEntries(BaseModel):
    user_id: int
    leaderboard_type: str
    dance_category: Optional[str]=None
    xp_points: int
    rank: Optional[Union[int, float]]=None
    period_start_dt: Any
    period_end_dt: Any
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LessonCompletions(BaseModel):
    user_id: int
    lesson_id: int
    enrollment_id: int
    xp_earned: int
    completed_at_dt: Optional[Any]=None


class ReadLessonCompletions(BaseModel):
    user_id: int
    lesson_id: int
    enrollment_id: int
    xp_earned: int
    completed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Lessons(BaseModel):
    course_id: int
    title: str
    lesson_order: int
    video_url: Optional[str]=None
    duration_seconds: int
    has_pose_detection: int
    pose_reference_data_url: Optional[str]=None
    notes_content: Optional[str]=None
    is_downloadable: int
    is_free_preview: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLessons(BaseModel):
    course_id: int
    title: str
    lesson_order: int
    video_url: Optional[str]=None
    duration_seconds: int
    has_pose_detection: int
    pose_reference_data_url: Optional[str]=None
    notes_content: Optional[str]=None
    is_downloadable: int
    is_free_preview: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LibraryResources(BaseModel):
    title: str
    resource_type: str
    dance_category: Optional[str]=None
    description: Optional[str]=None
    file_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    author_id: Optional[Union[int, float]]=None
    is_premium: int
    view_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLibraryResources(BaseModel):
    title: str
    resource_type: str
    dance_category: Optional[str]=None
    description: Optional[str]=None
    file_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    author_id: Optional[Union[int, float]]=None
    is_premium: int
    view_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LiveClassRegistrations(BaseModel):
    live_class_id: int
    user_id: int
    registered_at_dt: Optional[Any]=None
    attended: int


class ReadLiveClassRegistrations(BaseModel):
    live_class_id: int
    user_id: int
    registered_at_dt: Optional[Any]=None
    attended: int
    class Config:
        from_attributes = True


class LiveClasses(BaseModel):
    instructor_id: int
    course_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    scheduled_start_dt: Any
    scheduled_end_dt: Any
    meeting_url: Optional[str]=None
    max_participants: Optional[Union[int, float]]=None
    enrolled_count: int
    status: str
    recording_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadLiveClasses(BaseModel):
    instructor_id: int
    course_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    scheduled_start_dt: Any
    scheduled_end_dt: Any
    meeting_url: Optional[str]=None
    max_participants: Optional[Union[int, float]]=None
    enrolled_count: int
    status: str
    recording_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MentorshipSessions(BaseModel):
    student_id: int
    instructor_id: int
    scheduled_start_dt: Any
    scheduled_end_dt: Any
    status: str
    meeting_url: Optional[str]=None
    notes: Optional[str]=None
    rating: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadMentorshipSessions(BaseModel):
    student_id: int
    instructor_id: int
    scheduled_start_dt: Any
    scheduled_end_dt: Any
    status: str
    meeting_url: Optional[str]=None
    notes: Optional[str]=None
    rating: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: int
    title: str
    body: str
    notification_type: str
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    is_read: int
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    title: str
    body: str
    notification_type: str
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    is_read: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OfflineDownloads(BaseModel):
    user_id: int
    lesson_id: int
    file_size_bytes: Optional[Union[int, float]]=None
    status: str
    downloaded_at_dt: Optional[Any]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadOfflineDownloads(BaseModel):
    user_id: int
    lesson_id: int
    file_size_bytes: Optional[Union[int, float]]=None
    status: str
    downloaded_at_dt: Optional[Any]=None
    expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PayoutRequests(BaseModel):
    instructor_id: int
    amount: float
    currency: str
    payout_method: Optional[str]=None
    status: str
    requested_at_dt: Optional[Any]=None
    processed_at_dt: Optional[Any]=None


class ReadPayoutRequests(BaseModel):
    instructor_id: int
    amount: float
    currency: str
    payout_method: Optional[str]=None
    status: str
    requested_at_dt: Optional[Any]=None
    processed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PostComments(BaseModel):
    post_id: int
    author_id: int
    parent_comment_id: Optional[Union[int, float]]=None
    content: str
    likes_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPostComments(BaseModel):
    post_id: int
    author_id: int
    parent_comment_id: Optional[Union[int, float]]=None
    content: str
    likes_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PostLikes(BaseModel):
    user_id: int
    post_id: int
    created_at_dt: Optional[Any]=None


class ReadPostLikes(BaseModel):
    user_id: int
    post_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PracticeSessions(BaseModel):
    user_id: int
    lesson_id: int
    accuracy_score: Optional[float]=None
    grade: Optional[str]=None
    joint_errors_log: Optional[str]=None
    duration_seconds: int
    session_date_dt: Optional[Any]=None


class ReadPracticeSessions(BaseModel):
    user_id: int
    lesson_id: int
    accuracy_score: Optional[float]=None
    grade: Optional[str]=None
    joint_errors_log: Optional[str]=None
    duration_seconds: int
    session_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    bio: Optional[str]=None
    role: str
    subscription_tier: str
    xp_points: int
    current_streak: int
    longest_streak: int
    preferred_dance_categories: Optional[str]=None
    theme_preference: Optional[str]=None
    language: Optional[str]=None
    is_instructor_verified: int
    last_active_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    bio: Optional[str]=None
    role: str
    subscription_tier: str
    xp_points: int
    current_streak: int
    longest_streak: int
    preferred_dance_categories: Optional[str]=None
    theme_preference: Optional[str]=None
    language: Optional[str]=None
    is_instructor_verified: int
    last_active_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SkillAssessments(BaseModel):
    user_id: int
    dance_category: str
    assessed_level: str
    score: float
    posture_score: Optional[float]=None
    rhythm_score: Optional[float]=None
    expression_score: Optional[float]=None
    footwork_score: Optional[float]=None
    assessed_at_dt: Optional[Any]=None


class ReadSkillAssessments(BaseModel):
    user_id: int
    dance_category: str
    assessed_level: str
    score: float
    posture_score: Optional[float]=None
    rhythm_score: Optional[float]=None
    expression_score: Optional[float]=None
    footwork_score: Optional[float]=None
    assessed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StudentGroups(BaseModel):
    name: str
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    dance_category: Optional[str]=None
    creator_id: int
    member_count: int
    is_private: int
    created_at_dt: Optional[Any]=None


class ReadStudentGroups(BaseModel):
    name: str
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    dance_category: Optional[str]=None
    creator_id: int
    member_count: int
    is_private: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SubscriptionPlans(BaseModel):
    name: str
    tier: str
    price_monthly: float
    price_yearly: float
    features: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None


class ReadSubscriptionPlans(BaseModel):
    name: str
    tier: str
    price_monthly: float
    price_yearly: float
    features: Optional[str]=None
    is_active: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserBadges(BaseModel):
    user_id: int
    badge_id: int
    earned_at_dt: Optional[Any]=None


class ReadUserBadges(BaseModel):
    user_id: int
    badge_id: int
    earned_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserChallenges(BaseModel):
    user_id: int
    challenge_id: int
    status: str
    progress: int
    completed_at_dt: Optional[Any]=None
    joined_at_dt: Optional[Any]=None


class ReadUserChallenges(BaseModel):
    user_id: int
    challenge_id: int
    status: str
    progress: int
    completed_at_dt: Optional[Any]=None
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserFollows(BaseModel):
    follower_id: int
    following_id: int
    created_at_dt: Optional[Any]=None


class ReadUserFollows(BaseModel):
    follower_id: int
    following_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserNotificationSettings(BaseModel):
    user_id: int
    streak_reminders: int
    challenge_alerts: int
    community_interactions: int
    new_lesson_alerts: int
    live_class_reminders: int
    marketing_emails: int
    push_enabled: int
    updated_at_dt: Optional[Any]=None


class ReadUserNotificationSettings(BaseModel):
    user_id: int
    streak_reminders: int
    challenge_alerts: int
    community_interactions: int
    new_lesson_alerts: int
    live_class_reminders: int
    marketing_emails: int
    push_enabled: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSubscriptions(BaseModel):
    user_id: int
    plan_id: int
    billing_cycle: str
    status: str
    payment_provider: Optional[str]=None
    payment_ref: Optional[str]=None
    started_at_dt: Any
    expires_at_dt: Any
    cancelled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUserSubscriptions(BaseModel):
    user_id: int
    plan_id: int
    billing_cycle: str
    status: str
    payment_provider: Optional[str]=None
    payment_ref: Optional[str]=None
    started_at_dt: Any
    expires_at_dt: Any
    cancelled_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUserSubscriptions(BaseModel):
    user_id: Union[int, float] = Field(...)
    plan_id: Union[int, float] = Field(...)
    billing_cycle: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    payment_provider: Optional[str]=None
    payment_ref: Optional[str]=None
    started_at_dt: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    cancelled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFaqItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    question: str = Field(..., max_length=100)
    answer: str = Field(..., max_length=100)
    category: Optional[str]=None
    display_order: Union[int, float] = Field(...)
    is_published: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFaqItems(BaseModel):
    question: str = Field(..., max_length=100)
    answer: str = Field(..., max_length=100)
    category: Optional[str]=None
    display_order: Union[int, float] = Field(...)
    is_published: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContactMessages(BaseModel):
    name: str = Field(..., max_length=150)
    email: str = Field(..., max_length=255)
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_resolved: Union[int, float] = Field(...)
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    email: str = Field(..., max_length=255)
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    is_resolved: Union[int, float] = Field(...)
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCompetitionEntries(BaseModel):
    competition_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    post_id: Optional[Union[int, float]]=None
    score: Optional[Any]=None
    rank: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCompetitionEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    competition_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    post_id: Optional[Union[int, float]]=None
    score: Optional[Any]=None
    rank: Optional[Union[int, float]]=None
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDanceCompetitions(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    dance_category: Optional[str]=None
    organizer_id: Union[int, float] = Field(...)
    prize_description: Optional[str]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    max_participants: Optional[Union[int, float]]=None
    participant_count: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChallenges(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    challenge_type: str = Field(..., max_length=20)
    dance_category: Optional[str]=None
    xp_reward: Union[int, float] = Field(...)
    badge_id: Optional[Union[int, float]]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChallengesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    challenge_type: str = Field(..., max_length=20)
    dance_category: Optional[str]=None
    xp_reward: Union[int, float] = Field(...)
    badge_id: Optional[Union[int, float]]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDanceCompetitionsId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    dance_category: Optional[str]=None
    organizer_id: Union[int, float] = Field(...)
    prize_description: Optional[str]=None
    start_dt: str = Field(..., max_length=100)
    end_dt: str = Field(..., max_length=100)
    max_participants: Optional[Union[int, float]]=None
    participant_count: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    user_id: Union[int, float] = Field(...)
    course_id: Union[int, float] = Field(...)
    progress: Union[int, float] = Field(...)
    completed_lessons_count: Union[int, float] = Field(...)
    enrolled_at_dt: Optional[str]=None
    last_accessed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    course_id: Union[int, float] = Field(...)
    progress: Union[int, float] = Field(...)
    completed_lessons_count: Union[int, float] = Field(...)
    enrolled_at_dt: Optional[str]=None
    last_accessed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFeedbackSubmissions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    feedback_type: str = Field(..., max_length=30)
    status: str = Field(..., max_length=20)
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFeedbackSubmissionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    subject: str = Field(..., max_length=255)
    message: str = Field(..., max_length=100)
    feedback_type: str = Field(..., max_length=30)
    status: str = Field(..., max_length=20)
    submitted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSubscriptionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    plan_id: Union[int, float] = Field(...)
    billing_cycle: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    payment_provider: Optional[str]=None
    payment_ref: Optional[str]=None
    started_at_dt: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    cancelled_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostForumReplies(BaseModel):
    thread_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_reply_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    likes_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutForumRepliesId(BaseModel):
    id: str = Field(..., max_length=100)
    thread_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_reply_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    likes_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostForumThreads(BaseModel):
    group_id: Optional[Union[int, float]]=None
    author_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    dance_category: Optional[str]=None
    views_count: Union[int, float] = Field(...)
    replies_count: Union[int, float] = Field(...)
    is_pinned: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutForumThreadsId(BaseModel):
    id: str = Field(..., max_length=100)
    group_id: Optional[Union[int, float]]=None
    author_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    dance_category: Optional[str]=None
    views_count: Union[int, float] = Field(...)
    replies_count: Union[int, float] = Field(...)
    is_pinned: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiChatMessages(BaseModel):
    session_id: Union[int, float] = Field(...)
    sender: str = Field(..., max_length=10)
    message_text: str = Field(..., max_length=100)
    message_type: str = Field(..., max_length=20)
    metadata: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiChatMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    session_id: Union[int, float] = Field(...)
    sender: str = Field(..., max_length=10)
    message_text: str = Field(..., max_length=100)
    message_type: str = Field(..., max_length=20)
    metadata: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserBadges(BaseModel):
    user_id: Union[int, float] = Field(...)
    badge_id: Union[int, float] = Field(...)
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCommunityPosts(BaseModel):
    author_id: Union[int, float] = Field(...)
    media_url: Optional[str]=None
    media_type: Optional[str]=None
    caption: Optional[str]=None
    dance_category: Optional[str]=None
    likes_count: Union[int, float] = Field(...)
    comments_count: Union[int, float] = Field(...)
    is_competition_entry: Union[int, float] = Field(...)
    competition_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommunityPostsId(BaseModel):
    id: str = Field(..., max_length=100)
    author_id: Union[int, float] = Field(...)
    media_url: Optional[str]=None
    media_type: Optional[str]=None
    caption: Optional[str]=None
    dance_category: Optional[str]=None
    likes_count: Union[int, float] = Field(...)
    comments_count: Union[int, float] = Field(...)
    is_competition_entry: Union[int, float] = Field(...)
    competition_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroupMembers(BaseModel):
    group_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupMembersId(BaseModel):
    id: str = Field(..., max_length=100)
    group_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    role: str = Field(..., max_length=20)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiChatSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    session_title: Optional[str]=None
    started_at_dt: Optional[str]=None
    last_message_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiChatSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    session_title: Optional[str]=None
    started_at_dt: Optional[str]=None
    last_message_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourseReviews(BaseModel):
    course_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    rating: Any = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCourseReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    course_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    rating: Any = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLiveClasses(BaseModel):
    instructor_id: Union[int, float] = Field(...)
    course_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    scheduled_start_dt: str = Field(..., max_length=100)
    scheduled_end_dt: str = Field(..., max_length=100)
    meeting_url: Optional[str]=None
    max_participants: Optional[Union[int, float]]=None
    enrolled_count: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    recording_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppContentPages(BaseModel):
    slug: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppContentPagesId(BaseModel):
    id: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInstructorEarnings(BaseModel):
    instructor_id: Union[int, float] = Field(...)
    course_id: Optional[Union[int, float]]=None
    source_type: str = Field(..., max_length=30)
    gross_amount: Any = Field(...)
    platform_fee: Any = Field(...)
    net_amount: Any = Field(...)
    currency: str = Field(..., max_length=5)
    transaction_ref: Optional[str]=None
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInstructorEarningsId(BaseModel):
    id: str = Field(..., max_length=100)
    instructor_id: Union[int, float] = Field(...)
    course_id: Optional[Union[int, float]]=None
    source_type: str = Field(..., max_length=30)
    gross_amount: Any = Field(...)
    platform_fee: Any = Field(...)
    net_amount: Any = Field(...)
    currency: str = Field(..., max_length=5)
    transaction_ref: Optional[str]=None
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyGoals(BaseModel):
    user_id: Union[int, float] = Field(...)
    goal_date: str = Field(..., max_length=100)
    target_practice_minutes: Union[int, float] = Field(...)
    actual_practice_minutes: Union[int, float] = Field(...)
    lessons_target: Union[int, float] = Field(...)
    lessons_completed: Union[int, float] = Field(...)
    is_achieved: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyGoalsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    goal_date: str = Field(..., max_length=100)
    target_practice_minutes: Union[int, float] = Field(...)
    actual_practice_minutes: Union[int, float] = Field(...)
    lessons_target: Union[int, float] = Field(...)
    lessons_completed: Union[int, float] = Field(...)
    is_achieved: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBadges(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    icon_url: Optional[str]=None
    badge_type: str = Field(..., max_length=30)
    criteria_value: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBadgesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    icon_url: Optional[str]=None
    badge_type: str = Field(..., max_length=30)
    criteria_value: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudentGroups(BaseModel):
    name: str = Field(..., max_length=150)
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    dance_category: Optional[str]=None
    creator_id: Union[int, float] = Field(...)
    member_count: Union[int, float] = Field(...)
    is_private: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAiRoadmaps(BaseModel):
    user_id: Union[int, float] = Field(...)
    dance_category: str = Field(..., max_length=50)
    current_level: str = Field(..., max_length=20)
    roadmap_data: str = Field(..., max_length=100)
    generated_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAiRoadmapsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    dance_category: str = Field(..., max_length=50)
    current_level: str = Field(..., max_length=20)
    roadmap_data: str = Field(..., max_length=100)
    generated_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    instructor_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    dance_category: str = Field(..., max_length=50)
    level: str = Field(..., max_length=20)
    thumbnail_url: Optional[str]=None
    price: Any = Field(...)
    total_lessons: Union[int, float] = Field(...)
    total_duration_seconds: Union[int, float] = Field(...)
    is_published: Union[int, float] = Field(...)
    is_premium: Union[int, float] = Field(...)
    tags: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: str = Field(..., max_length=100)
    instructor_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    dance_category: str = Field(..., max_length=50)
    level: str = Field(..., max_length=20)
    thumbnail_url: Optional[str]=None
    price: Any = Field(...)
    total_lessons: Union[int, float] = Field(...)
    total_duration_seconds: Union[int, float] = Field(...)
    is_published: Union[int, float] = Field(...)
    is_premium: Union[int, float] = Field(...)
    tags: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserNotificationSettings(BaseModel):
    user_id: Union[int, float] = Field(...)
    streak_reminders: Union[int, float] = Field(...)
    challenge_alerts: Union[int, float] = Field(...)
    community_interactions: Union[int, float] = Field(...)
    new_lesson_alerts: Union[int, float] = Field(...)
    live_class_reminders: Union[int, float] = Field(...)
    marketing_emails: Union[int, float] = Field(...)
    push_enabled: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserNotificationSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    streak_reminders: Union[int, float] = Field(...)
    challenge_alerts: Union[int, float] = Field(...)
    community_interactions: Union[int, float] = Field(...)
    new_lesson_alerts: Union[int, float] = Field(...)
    live_class_reminders: Union[int, float] = Field(...)
    marketing_emails: Union[int, float] = Field(...)
    push_enabled: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPracticeSessions(BaseModel):
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    accuracy_score: Optional[Any]=None
    grade: Optional[str]=None
    joint_errors_log: Optional[str]=None
    duration_seconds: Union[int, float] = Field(...)
    session_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPracticeSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    accuracy_score: Optional[Any]=None
    grade: Optional[str]=None
    joint_errors_log: Optional[str]=None
    duration_seconds: Union[int, float] = Field(...)
    session_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    notification_type: str = Field(..., max_length=40)
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    is_read: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    body: str = Field(..., max_length=100)
    notification_type: str = Field(..., max_length=40)
    reference_type: Optional[str]=None
    reference_id: Optional[Union[int, float]]=None
    is_read: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLiveClassRegistrations(BaseModel):
    live_class_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    registered_at_dt: Optional[str]=None
    attended: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutLiveClassRegistrationsId(BaseModel):
    id: str = Field(..., max_length=100)
    live_class_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    registered_at_dt: Optional[str]=None
    attended: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutLiveClassesId(BaseModel):
    id: str = Field(..., max_length=100)
    instructor_id: Union[int, float] = Field(...)
    course_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    scheduled_start_dt: str = Field(..., max_length=100)
    scheduled_end_dt: str = Field(..., max_length=100)
    meeting_url: Optional[str]=None
    max_participants: Optional[Union[int, float]]=None
    enrolled_count: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    recording_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaderboardEntries(BaseModel):
    user_id: Union[int, float] = Field(...)
    leaderboard_type: str = Field(..., max_length=20)
    dance_category: Optional[str]=None
    xp_points: Union[int, float] = Field(...)
    rank: Optional[Union[int, float]]=None
    period_start_dt: str = Field(..., max_length=100)
    period_end_dt: str = Field(..., max_length=100)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaderboardEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    leaderboard_type: str = Field(..., max_length=20)
    dance_category: Optional[str]=None
    xp_points: Union[int, float] = Field(...)
    rank: Optional[Union[int, float]]=None
    period_start_dt: str = Field(..., max_length=100)
    period_end_dt: str = Field(..., max_length=100)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserChallenges(BaseModel):
    user_id: Union[int, float] = Field(...)
    challenge_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    progress: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserChallengesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    challenge_id: Union[int, float] = Field(...)
    status: str = Field(..., max_length=20)
    progress: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentGroupsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=150)
    description: Optional[str]=None
    cover_image_url: Optional[str]=None
    dance_category: Optional[str]=None
    creator_id: Union[int, float] = Field(...)
    member_count: Union[int, float] = Field(...)
    is_private: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    bio: Optional[str]=None
    role: str = Field(..., max_length=20)
    subscription_tier: str = Field(..., max_length=20)
    xp_points: Union[int, float] = Field(...)
    current_streak: Union[int, float] = Field(...)
    longest_streak: Union[int, float] = Field(...)
    preferred_dance_categories: Optional[str]=None
    theme_preference: Optional[str]=None
    language: Optional[str]=None
    is_instructor_verified: Union[int, float] = Field(...)
    last_active_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    bio: Optional[str]=None
    role: str = Field(..., max_length=20)
    subscription_tier: str = Field(..., max_length=20)
    xp_points: Union[int, float] = Field(...)
    current_streak: Union[int, float] = Field(...)
    longest_streak: Union[int, float] = Field(...)
    preferred_dance_categories: Optional[str]=None
    theme_preference: Optional[str]=None
    language: Optional[str]=None
    is_instructor_verified: Union[int, float] = Field(...)
    last_active_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLessons(BaseModel):
    course_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    lesson_order: Union[int, float] = Field(...)
    video_url: Optional[str]=None
    duration_seconds: Union[int, float] = Field(...)
    has_pose_detection: Union[int, float] = Field(...)
    pose_reference_data_url: Optional[str]=None
    notes_content: Optional[str]=None
    is_downloadable: Union[int, float] = Field(...)
    is_free_preview: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLessonsId(BaseModel):
    id: str = Field(..., max_length=100)
    course_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    lesson_order: Union[int, float] = Field(...)
    video_url: Optional[str]=None
    duration_seconds: Union[int, float] = Field(...)
    has_pose_detection: Union[int, float] = Field(...)
    pose_reference_data_url: Optional[str]=None
    notes_content: Optional[str]=None
    is_downloadable: Union[int, float] = Field(...)
    is_free_preview: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPostComments(BaseModel):
    post_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_comment_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    likes_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    post_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_comment_id: Optional[Union[int, float]]=None
    content: str = Field(..., max_length=100)
    likes_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPostLikes(BaseModel):
    user_id: Union[int, float] = Field(...)
    post_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostLikesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    post_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMentorshipSessions(BaseModel):
    student_id: Union[int, float] = Field(...)
    instructor_id: Union[int, float] = Field(...)
    scheduled_start_dt: str = Field(..., max_length=100)
    scheduled_end_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    meeting_url: Optional[str]=None
    notes: Optional[str]=None
    rating: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMentorshipSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    student_id: Union[int, float] = Field(...)
    instructor_id: Union[int, float] = Field(...)
    scheduled_start_dt: str = Field(..., max_length=100)
    scheduled_end_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    meeting_url: Optional[str]=None
    notes: Optional[str]=None
    rating: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserBadgesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    badge_id: Union[int, float] = Field(...)
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOfflineDownloads(BaseModel):
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    file_size_bytes: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    downloaded_at_dt: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOfflineDownloadsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    file_size_bytes: Optional[Union[int, float]]=None
    status: str = Field(..., max_length=20)
    downloaded_at_dt: Optional[str]=None
    expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayoutRequests(BaseModel):
    instructor_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    currency: str = Field(..., max_length=5)
    payout_method: Optional[str]=None
    status: str = Field(..., max_length=20)
    requested_at_dt: Optional[str]=None
    processed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPayoutRequestsId(BaseModel):
    id: str = Field(..., max_length=100)
    instructor_id: Union[int, float] = Field(...)
    amount: Any = Field(...)
    currency: str = Field(..., max_length=5)
    payout_method: Optional[str]=None
    status: str = Field(..., max_length=20)
    requested_at_dt: Optional[str]=None
    processed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptionPlans(BaseModel):
    name: str = Field(..., max_length=50)
    tier: str = Field(..., max_length=20)
    price_monthly: Any = Field(...)
    price_yearly: Any = Field(...)
    features: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionPlansId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    tier: str = Field(..., max_length=20)
    price_monthly: Any = Field(...)
    price_yearly: Any = Field(...)
    features: Optional[str]=None
    is_active: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserFollows(BaseModel):
    follower_id: Union[int, float] = Field(...)
    following_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserFollowsId(BaseModel):
    id: str = Field(..., max_length=100)
    follower_id: Union[int, float] = Field(...)
    following_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLessonCompletions(BaseModel):
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    enrollment_id: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLessonCompletionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    lesson_id: Union[int, float] = Field(...)
    enrollment_id: Union[int, float] = Field(...)
    xp_earned: Union[int, float] = Field(...)
    completed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSkillAssessments(BaseModel):
    user_id: Union[int, float] = Field(...)
    dance_category: str = Field(..., max_length=50)
    assessed_level: str = Field(..., max_length=20)
    score: Any = Field(...)
    posture_score: Optional[Any]=None
    rhythm_score: Optional[Any]=None
    expression_score: Optional[Any]=None
    footwork_score: Optional[Any]=None
    assessed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSkillAssessmentsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    dance_category: str = Field(..., max_length=50)
    assessed_level: str = Field(..., max_length=20)
    score: Any = Field(...)
    posture_score: Optional[Any]=None
    rhythm_score: Optional[Any]=None
    expression_score: Optional[Any]=None
    footwork_score: Optional[Any]=None
    assessed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLibraryResources(BaseModel):
    title: str = Field(..., max_length=255)
    resource_type: str = Field(..., max_length=30)
    dance_category: Optional[str]=None
    description: Optional[str]=None
    file_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    author_id: Optional[Union[int, float]]=None
    is_premium: Union[int, float] = Field(...)
    view_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLibraryResourcesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    resource_type: str = Field(..., max_length=30)
    dance_category: Optional[str]=None
    description: Optional[str]=None
    file_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    author_id: Optional[Union[int, float]]=None
    is_premium: Union[int, float] = Field(...)
    view_count: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_student_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFaqItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_faq_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCompetitionEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_competition_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCompetitionEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_competition_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_contact_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDanceCompetitionsIdQueryParams(BaseModel):
    """Query parameter validation for get_dance_competitions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChallengesIdQueryParams(BaseModel):
    """Query parameter validation for get_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChallengesIdQueryParams(BaseModel):
    """Query parameter validation for delete_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDanceCompetitionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_dance_competitions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEnrollmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_enrollments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFeedbackSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for get_feedback_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFeedbackSubmissionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_feedback_submissions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetForumRepliesIdQueryParams(BaseModel):
    """Query parameter validation for get_forum_replies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteForumRepliesIdQueryParams(BaseModel):
    """Query parameter validation for delete_forum_replies_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetForumThreadsIdQueryParams(BaseModel):
    """Query parameter validation for get_forum_threads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteForumThreadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_forum_threads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiChatMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_chat_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppContentPagesIdQueryParams(BaseModel):
    """Query parameter validation for get_app_content_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFaqItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_faq_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserBadgesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_badges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommunityPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_community_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupMembersIdQueryParams(BaseModel):
    """Query parameter validation for get_group_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiChatSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_chat_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiChatSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_chat_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCourseReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_course_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupMembersIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLiveClassesIdQueryParams(BaseModel):
    """Query parameter validation for get_live_classes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCoursesIdQueryParams(BaseModel):
    """Query parameter validation for get_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserNotificationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_notification_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInstructorEarningsIdQueryParams(BaseModel):
    """Query parameter validation for get_instructor_earnings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInstructorEarningsIdQueryParams(BaseModel):
    """Query parameter validation for delete_instructor_earnings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppContentPagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_content_pages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommunityPostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_community_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBadgesIdQueryParams(BaseModel):
    """Query parameter validation for get_badges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAiRoadmapsIdQueryParams(BaseModel):
    """Query parameter validation for get_ai_roadmaps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAiRoadmapsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ai_roadmaps_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCoursesIdQueryParams(BaseModel):
    """Query parameter validation for delete_courses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCourseReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_course_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserNotificationSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_notification_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBadgesIdQueryParams(BaseModel):
    """Query parameter validation for delete_badges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPracticeSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_practice_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLiveClassRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for get_live_class_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLiveClassRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_live_class_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLiveClassesIdQueryParams(BaseModel):
    """Query parameter validation for delete_live_classes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaderboardEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leaderboard_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserChallengesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserChallengesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_challenges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_student_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLessonsIdQueryParams(BaseModel):
    """Query parameter validation for get_lessons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLessonsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lessons_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_post_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_post_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePracticeSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_practice_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostLikesIdQueryParams(BaseModel):
    """Query parameter validation for get_post_likes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostLikesIdQueryParams(BaseModel):
    """Query parameter validation for delete_post_likes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMentorshipSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_mentorship_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserFollowsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_follows_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPayoutRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_payout_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOfflineDownloadsIdQueryParams(BaseModel):
    """Query parameter validation for get_offline_downloads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOfflineDownloadsIdQueryParams(BaseModel):
    """Query parameter validation for delete_offline_downloads_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePayoutRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payout_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_subscription_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscription_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserFollowsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_follows_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLessonCompletionsIdQueryParams(BaseModel):
    """Query parameter validation for get_lesson_completions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLessonCompletionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_lesson_completions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMentorshipSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_mentorship_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserBadgesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_badges_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSkillAssessmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_skill_assessments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSkillAssessmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_skill_assessments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLibraryResourcesIdQueryParams(BaseModel):
    """Query parameter validation for get_library_resources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLibraryResourcesIdQueryParams(BaseModel):
    """Query parameter validation for delete_library_resources_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
