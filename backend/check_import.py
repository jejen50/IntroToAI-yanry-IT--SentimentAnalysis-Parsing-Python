import importlib, sys, traceback
importlib.invalidate_caches()
try:
    m = __import__('main')
    print('module file:', getattr(m, '__file__', None))
    print('HAS_APP:', 'app' in dir(m))
    print('module dir sample:', sorted(x for x in dir(m) if not x.startswith('__'))[:40])
    print('module dict keys:', list(m.__dict__.keys()))
    print('module spec:', getattr(m, '__spec__', None))
    if getattr(m, '__spec__', None) is not None:
        spec = m.__spec__
        print('spec.name:', getattr(spec, 'name', None))
        print('spec.loader:', getattr(spec, 'loader', None))
        print('spec.origin:', getattr(spec, 'origin', None))
    if 'app' in dir(m):
        print('app repr:', repr(getattr(m, 'app')))
except Exception:
    traceback.print_exc()
    sys.exit(1)
