from datetime import datetime, timezone

STATUS_ICONS = {
    "todo": "⬜",
    "in-progress": "🔄",
    "done": "✅",
}

STATUS_LABELS = {
    "todo": "A fazer",
    "in-progress": "Em andamento",
    "done": "Concluída",
}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _find(data: dict, task_id: int) -> dict:
    for task in data["tasks"]:
        if task["id"] == task_id:
            return task
    raise ValueError(f"Tarefa com ID {task_id} não encontrada.")


def add(data: dict, description: str) -> dict:
    task = {
        "id": data["next_id"],
        "description": description,
        "status": "todo",
        "createdAt": _now(),
        "updatedAt": _now(),
    }
    data["tasks"].append(task)
    data["next_id"] += 1
    return task


def update(data: dict, task_id: int, description: str) -> dict:
    task = _find(data, task_id)
    task["description"] = description
    task["updatedAt"] = _now()
    return task


def delete(data: dict, task_id: int) -> None:
    task = _find(data, task_id)
    data["tasks"].remove(task)


def mark(data: dict, task_id: int, status: str) -> dict:
    task = _find(data, task_id)
    task["status"] = status
    task["updatedAt"] = _now()
    return task


def list_tasks(data: dict, filter_status: str | None) -> None:
    items = data["tasks"]

    if filter_status:
        items = [t for t in items if t["status"] == filter_status]

    if not items:
        print("Nenhuma tarefa encontrada.")
        return

    label = STATUS_LABELS.get(filter_status, "Todas") if filter_status else "Todas"
    print(f"\n── {label} ({len(items)}) ──────────────────────")

    for t in items:
        icon = STATUS_ICONS.get(t["status"], "?")
        print(f"  {icon} [{t['id']}] {t['description']}")
        print(f"       Status: {STATUS_LABELS[t['status']]} | Criada: {t['createdAt'][:10]}")

    print()