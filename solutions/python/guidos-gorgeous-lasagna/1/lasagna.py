EXPECTED_BAKE_TIME = 40


def bake_time_remaining(current_time): 
    '''Calculates the remaining time'''
    remaining_time = EXPECTED_BAKE_TIME - current_time
    return remaining_time    

def preparation_time_in_minutes(number_of_layers):
    '''Calculates the remaining preparation time'''
    preparation_time = number_of_layers*2
    return preparation_time

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    '''Calculates the elapsed time'''
    elapsed_time = preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
    return elapsed_time
