from app.models import TaskStatusResponse
import json
print(json.dumps(TaskStatusResponse.model_json_schema(), indent=2))
