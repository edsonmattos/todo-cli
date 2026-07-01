# -*- coding: UTF-8 -*-

from __future__ import absolute_import

from todo.commands.list import ListCommand
from todo.utils.styles import Fore, Back, Style


class SearchCommand(ListCommand):
    def get_matches(self, search, todos):
        """Returns items that match the query"""
        if not search:
            return None
        search_lower = search.lower()
        return [ todo for todo in todos if search_lower in todo['title'].lower() ]


    def print_results(self, todos=None):
        """Prints the result of the query"""
        if todos is None:
            todos = []
        if not todos:
            print(
                '{info}No item found for "{query}"{reset}'
                .format(
                    query=self.get_command_attributes(),
                    info=Fore.INFO,
                    reset=Style.RESET_ALL,
                )
            )
        else:
            self.print_todos(todos)

            no_items = len(todos)
            print(
                '{info}{no_items:>2} {items} found{reset}'
                .format(
                    no_items=no_items,
                    items=('items' if no_items > 1 else 'item'),
                    info=Fore.INFO,
                    reset=Style.RESET_ALL,
                )
            )


    def run(self):
        data = self.load_project()
        if data is None:
            self.project_not_found()

        _, todos = self.get_project_data(data)

        todos_found = self.get_matches(self.get_command_attributes(), todos)

        self.print_results(todos_found)
