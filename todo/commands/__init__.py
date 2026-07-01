from __future__ import absolute_import

from todo.commands.init import InitCommand
from todo.commands.list import ListCommand
from todo.commands.add import AddCommand
from todo.commands.remove import RemoveCommand
from todo.commands.toggle import ToggleCommand
from todo.commands.check import CheckCommand
from todo.commands.uncheck import UncheckCommand
from todo.commands.search import SearchCommand
from todo.commands.delete import DeleteCommand
from todo.commands.rename import RenameCommand


commands_dict = {
    'init': InitCommand,
    'list': ListCommand,
    'ls': ListCommand,
    'add': AddCommand,
    'remove': RemoveCommand,
    'rm': RemoveCommand,
    'toggle': ToggleCommand,
    'tg': ToggleCommand,
    'check': CheckCommand,
    'uncheck': UncheckCommand,
    'search': SearchCommand,
    'delete': DeleteCommand,
    'del': DeleteCommand,
    'rename': RenameCommand,
}
