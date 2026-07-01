from __future__ import absolute_import

import sys

from todo.commands.base import Command
from todo.utils.styles import Fore, Style


class RenameCommand(Command):
    def rename_project(self, data):
        """Returns the project with the new name"""
        data_copy = data.copy()
        new_name = self.get_command_attributes()

        if new_name:
            data_copy['name'] = self.get_command_attributes()
            return data_copy
        else:
            print(
                '{info}No name specified.{reset}'
                .format(
                    info=Fore.INFO,
                    reset=Style.RESET_ALL,
                )
            )
            sys.exit()


    def run(self):
        data = self.load_project()
        if data is None:
            self.project_not_found()

        self.update_project(self.rename_project(data))
