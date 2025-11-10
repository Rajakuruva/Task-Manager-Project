from apps.tasks.models import Task, TaskAssignment, Team
from apps.users.models import User
from django.utils import timezone


class TaskDAO:
    @staticmethod
    def create_task(title, created_by, description="", team=None, due_date=None):
        return Task.objects.create(
            title=title,
            description=description,
            created_by=created_by,
            team=team,
            due_date=due_date
        )

    @staticmethod
    def get_task_by_id(task_id):
        return Task.objects.filter(id=task_id).first()

    @staticmethod
    def list_tasks_by_team(team_id):
        return Task.objects.filter(team_id=team_id)

    @staticmethod
    def update_task_status(task_id, status):
        task = Task.objects.filter(id=task_id).first()
        if task:
            task.status = status
            task.save()
        return task


class TeamDAO:
    @staticmethod
    def create_team(name, description=""):
        return Team.objects.create(name=name, description=description)

    @staticmethod
    def add_member_to_team(team_id, user):
        team = Team.objects.filter(id=team_id).first()
        if team:
            team.members.add(user)
            return team
        return None


class TaskAssignmentDAO:
    @staticmethod
    def assign_task(task, assigned_to, assigned_by=None, due_date=None):
        return TaskAssignment.objects.create(
            task=task,
            assigned_to=assigned_to,
            assigned_by=assigned_by,
            assigned_at=timezone.now(),
            due_date=due_date
        )

    @staticmethod
    def get_assignments_by_user(user_id):
        return TaskAssignment.objects.filter(assigned_to_id=user_id)
