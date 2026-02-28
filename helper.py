from urlextract import URLExtract

extract = URLExtract()

def fetch_stats(selected_user, df):

    if selected_user == 'Overall':
        temp = df
    else:
        temp = df[df['user'] == selected_user]

    # Total Messages
    num_messages = temp.shape[0]

    # Total Words
    words = []
    for message in temp['message']:
        words.extend(message.split())

    # Media Messages
    num_media_messages = temp[temp['message'] == '<Media omitted>'].shape[0]

    # Links Shared
    links = []
    for message in temp['message']:
        links.extend(extract.find_urls(message))

    return num_messages, len(words), num_media_messages, len(links)
