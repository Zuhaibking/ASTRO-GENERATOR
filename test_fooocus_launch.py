import sys
sys.path.insert(0, '.')
try:
    import webui
    print('WebUI loaded successfully!')
except Exception as e:
    import traceback
    print('Failed to load webui:')
    traceback.print_exc()
