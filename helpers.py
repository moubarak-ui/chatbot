def preprocess_input(user_input):
    # Function to preprocess user input
    # This can include lowercasing, removing punctuation, etc.
    return user_input.strip().lower()

def format_response(response):
    # Function to format the chatbot's response
    # This can include adding punctuation, capitalizing, etc.
    return response.capitalize() + '.'