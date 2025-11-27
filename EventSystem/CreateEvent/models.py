from django.db import models
from account.models import Teacher, Student

# Create your models here.
class Room(models.Model):
    room_id = models.AutoField(primary_key=True)
    room_name = models.CharField(max_length=50)

    def __str__(self):
        return self.room_name

class Event(models.Model):
    event_id = models.AutoField(primary_key=True)
    event_title = models.CharField(max_length=50)
    date_of_event = models.DateField()
    max_participants = models.IntegerField(default=0)
    room = models.ForeignKey(Room, on_delete=models.RESTRICT, related_name='events_in_room')
    teacher = models.ManyToManyField(Teacher, related_name='created_events')
    students_attending = models.ManyToManyField(Student, through="AttendEvent", related_name='event_registrations')

    def __str__(self):
        return self.event_title

class AttendEvent(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    date_registered = models.DateField()

    class Meta:
        # Ensures that a student can only have one row (registration) per event
        unique_together = (('student', 'event'),)
        verbose_name = 'Event Registration'

    def __str__(self):
        return f"{self.student.username} - {self.event.event_title} ({self.status})"