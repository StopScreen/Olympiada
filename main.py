import json
import random

from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime
import asyncio


class User:
    def __init__(self, user_id):
        self.solved = []
        self.user_id = user_id
        self.stats = {
            "количество попыток": 0,
            "правильные ответы": 0,
            "предметы": {}
        }

    def add_solved(self, task_id: str, correct: bool):
        if task_id not in [i["task_id"] for i in self.solved]:
            self.solved.append({
                "id задания": task_id,
                "правильные ответы": correct,
                "время": datetime.now().isoformat()
            })
        self.stats["количество попыток"] += 1
        if correct:
            self.stats["правильные ответы"] += 1

    def to_dict(self):
        return {
            "id пользователя": self.user_id,
            "решенные задания": self.solved,
            "статистика": self.stats,

        }

    @classmethod
    def from_dict(cls, data: dict):
        user = cls(data["id пользователя"])
        user.solved = data.get("решенные задания", [])
        user.stats = data.get("статистика", {"количество попыток": 0, "правильные ответы": 0, "предметы": {}})
        return user


class TaskManager:
    def __init__(self):
        self.task_file = "tasks.json"
        self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.task_file, "r", encoding="utf-8") as f:
                self.tasks = json.load(f)
        except FileNotFoundError:
            print("Произошла ошибка, файл не найден")

    def get_by_id(self, task_id):
        for i in self.tasks:
            if i["id"] == task_id:
                return i
        return None

    def get_by_subject(self, subject: str):
        return [i for i in self.tasks if i["предмет"]]

    def random_task(self):
        return random.choice(self.tasks)

    def save_tasks(self):
        with open(self.task_file, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f)

    def add_task(self, task_data: dict):
        self.tasks.append(task_data)
        self.save_tasks()

