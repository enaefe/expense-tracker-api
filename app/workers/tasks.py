from app.workers.celery_app import celery_app


@celery_app.task
def send_notification_email(user_email: str, subject: str, body: str):
    """
    Send notification email to a user.
    Will be implemented with an email provider (e.g. SendGrid, Resend).
    """
    print(f"[EMAIL] To: {user_email} | Subject: {subject}")
    # TODO: plug in email provider


@celery_app.task
def recalculate_group_balances(group_id: int):
    """
    Trigger a full balance recalculation for a group.
    Called after expense or settlement changes.
    """
    print(f"[TASK] Recalculating balances for group {group_id}")
    # TODO: call balance service