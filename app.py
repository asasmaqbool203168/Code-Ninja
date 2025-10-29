from CodeZen import catch

@catch
def import_something():
    import not_a_real_module  
    return True

print(import_something())
