from __future__ import absolute_import

from todo.commands.base import Command


class AddCommand(Command):
    def update_todos(self, todos=None):
        """Creates a copy of the todo list with the new item"""
        if todos is None:
            todos = []
        new_todos = todos.copy()

        for item in self.get_titles_input():
            new_item = { "done": False, "title": item }
            new_todos.append(new_item)

        return new_todos


    def run(self):
        data = self.load_project()
        if data is None:
            self.ask_create_project()
            self.run()
            return

        name, todos = self.get_project_data(data)

        new_data = {
            'name': name,
            'todos': self.update_todos(todos)
        }

        self.update_project(new_data)
