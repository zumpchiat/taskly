#!/usr/bin/env python3
import argparse
import sys
from task import storage, tasks


def main():
    parser = argparse.ArgumentParser(
        prog="taskly",
        description="📋 Taskly — gerencie suas tarefas pela linha de comando",
    )
    sub = parser.add_subparsers(dest="command", metavar="comando")

    # add
    p_add = sub.add_parser("add", help="Adiciona uma nova tarefa")
    p_add.add_argument("description", help="Descrição da tarefa")

    # update
    p_update = sub.add_parser("update", help="Atualiza a descrição de uma tarefa")
    p_update.add_argument("id", type=int, help="ID da tarefa")
    p_update.add_argument("description", help="Nova descrição")

    # delete
    p_delete = sub.add_parser("delete", help="Remove uma tarefa")
    p_delete.add_argument("id", type=int, help="ID da tarefa")

    # mark-in-progress
    p_wip = sub.add_parser("mark-in-progress", help="Marca tarefa como em andamento")
    p_wip.add_argument("id", type=int, help="ID da tarefa")

    # mark-done
    p_done = sub.add_parser("mark-done", help="Marca tarefa como concluída")
    p_done.add_argument("id", type=int, help="ID da tarefa")

    # list
    p_list = sub.add_parser("list", help="Lista tarefas")
    p_list.add_argument(
        "filter",
        nargs="?",
        choices=["done", "todo", "in-progress"],
        help="Filtro opcional: done | todo | in-progress",
    )

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()
    data = storage.load()

    if args.command == "add":
        task = tasks.add(data, args.description)
        storage.save(data)
        print(f"✅ Tarefa adicionada (ID: {task['id']}): {task['description']}")

    elif args.command == "update":
        try:
            task = tasks.update(data, args.id, args.description)
            storage.save(data)
            print(f"✏️  Tarefa {task['id']} atualizada: {task['description']}")
        except ValueError as e:
            print(f"❌ {e}")
            sys.exit(1)

    elif args.command == "delete":
        try:
            tasks.delete(data, args.id)
            storage.save(data)
            print(f"🗑️  Tarefa {args.id} removida.")
        except ValueError as e:
            print(f"❌ {e}")
            sys.exit(1)

    elif args.command == "mark-in-progress":
        try:
            task = tasks.mark(data, args.id, "in-progress")
            storage.save(data)
            print(f"🔄 Tarefa {task['id']} marcada como em andamento.")
        except ValueError as e:
            print(f"❌ {e}")
            sys.exit(1)

    elif args.command == "mark-done":
        try:
            task = tasks.mark(data, args.id, "done")
            storage.save(data)
            print(f"🏁 Tarefa {task['id']} marcada como concluída.")
        except ValueError as e:
            print(f"❌ {e}")
            sys.exit(1)

    elif args.command == "list":
        tasks.list_tasks(data, args.filter)