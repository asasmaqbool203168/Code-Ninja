from code_ninja import catch

@catch
def cause_type_error():
    result = str(5) + 'hello'
    return result

cause_type_error()

