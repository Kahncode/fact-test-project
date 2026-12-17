"""Route: which workflow a task's run takes. Every task, of any type and complexity, takes `standard`."""

from fact.sdk import TaskInfo, Workflow, route

from ..workflows.standard import Standard


@route
def route_task(task: TaskInfo) -> type[Workflow]:
    return Standard
