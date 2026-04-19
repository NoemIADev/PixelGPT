import inspect
from action.action_list import list_action

def do_actions(actions):
    for action in actions:
        list_action[action.name](*action.param)

def get_actions():
    list_signature = []
    for key , value in list_action.items():
        signature = {}
        signature["params"] = inspect.signature(value)
        signature["name"] = value.__name__
        signature["doc"] = value.__doc__
        list_signature.append(signature)
    return list_signature