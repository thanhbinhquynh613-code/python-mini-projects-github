tasks = []


def add_task(title):
    tasks.append({'title': title, 'done': False})


def complete_task(index):
    if 0 <= index < len(tasks):
        tasks[index]['done'] = True
        return True
    return False


def get_tasks():
    return tasks
