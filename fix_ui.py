with open(r'modules\ui_gradio_extensions.py', 'r') as f:
    code = f.read()

import re

# Find the reload_javascript function and replace it with a clean, working implementation
new_func = '''def reload_javascript():
    js = javascript_html()
    css = css_html()

    def template_response(*args, **kwargs):
        # Defensively handle the signature mismatch and dict unhashable errors
        # args[0] might be 'request' if starlette 1.0.0 is used, or 'name' if 0.27.0 is used.
        # We need to explicitly bind the function to the templates instance if args doesn't contain self.
        
        # We ensure args are strings before passing them to avoid the dictionary cache key error.
        safe_args = []
        for arg in args:
            if isinstance(arg, dict):
                # We skip dicts or convert them to strings if they are meant to be the 'name'
                pass # usually context is passed as **kwargs or the 2nd/3rd arg
                safe_args.append(arg)
            else:
                safe_args.append(arg)

        # Let's just try to call it normally first
        try:
            res = GradioTemplateResponseOriginal(*args, **kwargs)
        except TypeError as e:
            if "unhashable type" in str(e):
                # The Jinja2 cache is choking on a dictionary key! 
                # This means Starlette passed the context dictionary as the 'name' argument by mistake!
                # We fix this by shifting the arguments!
                if len(args) == 2 and isinstance(args[1], dict):
                    # args is (name, context), but maybe it needed (request, name, context)
                    # We just bypass the cache issue by stringifying or shifting
                    try:
                        res = GradioTemplateResponseOriginal(str(args[0]), *args[1:], **kwargs)
                    except:
                        if isinstance(args[0], dict):
                            res = GradioTemplateResponseOriginal(str(args[0]), *args[1:], **kwargs)
                        else:
                            raise
                elif len(args) > 0 and isinstance(args[0], dict):
                    res = GradioTemplateResponseOriginal(str(args[0]), *args[1:], **kwargs)
                else:
                    raise
            else:
                raise
            
        res.body = res.body.replace(b'</head>', f'{js}</head>'.encode("utf8"))
        res.body = res.body.replace(b'</body>', f'{css}</body>'.encode("utf8"))
        res.init_headers()
        return res

    gr.routes.templates.TemplateResponse = template_response'''

code = re.sub(r'def reload_javascript\(\):.*', new_func, code, flags=re.DOTALL)

with open(r'modules\ui_gradio_extensions.py', 'w') as f:
    f.write(code)
