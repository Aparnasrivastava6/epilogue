import re

def preprocess_descriptions(df):
    df = df.copy()
    def clean_text(text):

        if not isinstance(text, str):
            return ""
        text = text.lower()
        text = re.sub(r'https?://\S+|www\.\S+', '', text)
        text = re.sub(r'[\r\n\t]+', ' ', text)
        text = re.sub(r'\s+', ' ', text)

        return text.strip()

    df['cleaned_description'] = (
        df['description'].apply(clean_text)
    )

    return df