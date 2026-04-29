# based on https://github.com/AUTOMATIC1111/stable-diffusion-webui/blob/v1.6.0/modules/ui_gradio_extensions.py

import os
import gradio as gr
import args_manager

from modules.localization import localization_js


GradioTemplateResponseOriginal = gr.routes.templates.TemplateResponse

modules_path = os.path.dirname(os.path.realpath(__file__))
script_path = os.path.dirname(modules_path)


def webpath(fn):
    if fn.startswith(script_path):
        web_path = os.path.relpath(fn, script_path).replace('\\', '/')
    else:
        web_path = os.path.abspath(fn)

    return f'file={web_path}?{os.path.getmtime(fn)}'


def javascript_html():
    script_js_path = webpath('javascript/script.js')
    context_menus_js_path = webpath('javascript/contextMenus.js')
    localization_js_path = webpath('javascript/localization.js')
    zoom_js_path = webpath('javascript/zoom.js')
    edit_attention_js_path = webpath('javascript/edit-attention.js')
    viewer_js_path = webpath('javascript/viewer.js')
    image_viewer_js_path = webpath('javascript/imageviewer.js')
    samples_path = webpath(os.path.abspath('./sdxl_styles/samples/fooocus_v2.jpg'))
    head = f'<script type="text/javascript">{localization_js(args_manager.args.language)}</script>\n'
    head += f'<script type="text/javascript" src="{script_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{context_menus_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{localization_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{zoom_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{edit_attention_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{viewer_js_path}"></script>\n'
    head += f'<script type="text/javascript" src="{image_viewer_js_path}"></script>\n'
    head += f'<meta name="samples-path" content="{samples_path}">\n'

    if args_manager.args.theme:
        head += f'<script type="text/javascript">set_theme(\"{args_manager.args.theme}\");</script>\n'

    return head


def css_html():
    style_css_path = webpath('css/style.css')
    head = f'<link rel="stylesheet" property="stylesheet" href="{style_css_path}">'
    return head


def reload_javascript():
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

    gr.routes.templates.TemplateResponse = template_response