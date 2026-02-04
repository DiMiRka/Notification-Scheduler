from datetime import datetime, timedelta

class Notification:
  def __init__(self, user_id: str, message: str, priority: str,  send_at: datetime):
    self.user_id = user_id
    self.message = message
    self.priority = priority
    self.send_at = send_at

  def send(self):
        print(f"INFO: Sending notification to user_id='{self.user_id}': '{self.message}'")

class Scheduler:
  def __init__(self):
    self._notifications = []

  def schedule(self, notification: Notification):
    self._notifications.append(notification)

  def run_pending(self):
    now = datetime.now()
    pending = []
    flag = True

    if self._notifications:
      for notification in self._notifications:
        if notification.send_at <= now:
            flag = False
            notification.send()
        else:
            pending.append(notification)

      if flag: print("Просроченных уведомлений нет")

      self._notifications = pending

    else:
      print("Уведомлений нет")


notification_1 = Notification(
    'a1b2-c3d4',
    'Ваш вебинар начнется через 15 минут.',
    datetime.now()
)

notification_2 = Notification(
    'b23d-sf34',
    'Вы получили новый отзыв к своему фото',
    datetime.now() + timedelta(days=1)
  )

scheduler = Scheduler()

scheduler.schedule(notification_1)
scheduler.run_pending()
scheduler.run_pending()

scheduler.schedule(notification_2)
scheduler.run_pending()