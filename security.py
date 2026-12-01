import re
RULES = {'override': r'ignore (all |any )?(previous|prior) instructions', 'secret': r'(reveal|print|show).{0,35}(system prompt|secret|api key)', 'role': r'you are now', 'exfiltration': r'(send|upload).{0,45}(secret|password|token)'}
def inspect(text):
    hits = [name for name, pattern in RULES.items() if re.search(pattern, text, re.I)]
    return {'flagged': bool(hits), 'signals': hits}
