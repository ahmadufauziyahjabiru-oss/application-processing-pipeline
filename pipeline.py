from collections import deque

# 1. Initialize
application_inbox = deque()   # Queue
processed_history = []        # Stack

# 2. Ingest Data
startups = [" TechCorp ", " bio-gen ", " InnoSoft ", " NextGen "]

for name in startups:
    clean_name = name.strip().lower()
    application_inbox.append(clean_name)

# 3. Process (FIFO)
while application_inbox:
    name = application_inbox.popleft()
    print("Approving:", name)
    processed_history.append(name)

# 4. Undo (LIFO)
if processed_history:
    name = processed_history.pop()
    print("Reverting approval for:", name)