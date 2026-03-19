import re

def detect_type(user_input):
    text = user_input.lower()

    if "plot" in text or "graph" in text:
        return "graph"
    elif "derivative" in text or "differentiate" in text or "d/dx" in text:
        return "derivative"
    elif "integral" in text or "integrate" in text or "antiderivative" in text:
        return "integral"
    elif "=" in text:
        return "equation"
    # Catch arithmetic: numbers with +, -, *, /, ^, or words like "plus", "minus", etc.
    elif re.search(r'\d', text) or any(word in text for word in [
        "plus", "minus", "times", "divided", "squared", "cubed", "power", "sqrt", "factorial"
    ]):
        return "arithmetic"
    else:
        return "unknown"