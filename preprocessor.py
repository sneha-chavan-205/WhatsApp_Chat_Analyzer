import re
import pandas as pd

def preprocess(data):

    pattern = r"(\d{2}/\d{2}/\d{2}),\s(\d{1,2}:\d{2}\s(?:am|pm))\s-\s([^:]+):\s(.*)"
    matches = re.findall(pattern, data)

    dates = []
    users = []
    messages = []

    for match in matches:
        dates.append(match[0] + ", " + match[1])
        users.append(match[2])
        messages.append(match[3])

    df = pd.DataFrame({
        'date': pd.to_datetime(dates, format='%d/%m/%y, %I:%M %p'),
        'user': users,
        'message': messages
    })

    # Feature Extraction
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    return df
