from todo import add_task, complete_task, get_tasks

add_task('Create GitHub repository')
add_task('Add README file')
add_task('Push first commit')

complete_task(0)

print('To-Do List:')
for index, task in enumerate(get_tasks(), start=1):
    status = 'Done' if task['done'] else 'Pending'
    print(f'{index}. {task["title"]} - {status}')
