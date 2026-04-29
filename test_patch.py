import sys

with open(r'modules\ui_gradio_extensions.py', 'r') as f:
    code = f.read()

replacement = '''    def template_response(*args, **kwargs):
        # We need to explicitly pass the gr.routes.templates instance because Starlette 0.27
        # requires it, but python does not pass it automatically when overriding an instance attribute.
        
        # If args[0] is not the Jinja2Templates instance, inject it!
        if len(args) > 0 and isinstance(args[0], str):
            # args[0] is 'name'
            res = GradioTemplateResponseOriginal.__get__(gr.routes.templates)(*args, **kwargs)
        else:
            # We already have self, or maybe GradioTemplateResponseOriginal is bound
            res = GradioTemplateResponseOriginal(*args, **kwargs)
            
        res.body = res.body.replace(b'</head>', f'{js}</head>'.encode("utf8"))'''

code = code.replace('''    def template_response(*args, **kwargs):
        try:
            res = GradioTemplateResponseOriginal(*args, **kwargs)
        except TypeError as e:
            if "unhashable type" in str(e):
                # Jinja2 dict hashing workaround
                if args and isinstance(args[0], dict):
                    args = (str(args[0]),) + args[1:]
                res = GradioTemplateResponseOriginal(*args, **kwargs)
            else:
                raise
        res.body = res.body.replace(b'</head>', f'{js}</head>'.encode("utf8"))''', replacement)

with open(r'modules\ui_gradio_extensions.py', 'w') as f:
    f.write(code)
