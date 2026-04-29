import gradio.routes
import starlette.templating
from starlette.requests import Request
import os

templates = starlette.templating.Jinja2Templates(directory=os.path.join(os.path.dirname(gradio.routes.__file__), "templates"))

# Mock a simple request
scope = {
    'type': 'http',
    'http_version': '1.1',
    'method': 'GET',
    'path': '/',
    'root_path': '',
    'scheme': 'http',
    'query_string': b'',
    'headers': [],
}
request = Request(scope)

try:
    print("Testing old Gradio TemplateResponse signature...")
    res = templates.TemplateResponse("frontend/index.html", {"request": request, "config": {}})
    print("Success with old signature:", type(res))
except Exception as e:
    import traceback
    traceback.print_exc()

try:
    print("\nTesting new Starlette TemplateResponse signature...")
    res = templates.TemplateResponse(request, "frontend/index.html", {"config": {}})
    print("Success with new signature:", type(res))
except Exception as e:
    import traceback
    traceback.print_exc()
