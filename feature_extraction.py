import pandas as pd
import numpy as np
import re
from urllib.parse import urlparse

def normalize_url(url):
    """Strip scheme (http/https) and leading www. so these formatting artifacts
    (which are dataset-collection biases, not real malicious signals) don't leak into features."""
    url = str(url).strip()
    url = re.sub(r'^https?://', '', url, flags=re.IGNORECASE)
    url = re.sub(r'^www\.', '', url, flags=re.IGNORECASE)
    return url

def extract_features(raw_url):
    features = {}
    # Normalize first — remove scheme so it can't act as a shortcut signal
    url = normalize_url(raw_url)

    # Add scheme back only for urlparse's benefit (consistent for all rows now)
    parsed_url = 'http://' + url
    try:
        parsed = urlparse(parsed_url)
    except:
        parsed = None

    domain = parsed.netloc if parsed else ''

    # Basic length features
    features['url_length'] = len(url)
    features['domain_length'] = len(domain)

    # Character counts
    features['count_dots'] = url.count('.')
    features['count_hyphens'] = url.count('-')
    features['count_at'] = url.count('@')
    features['count_question'] = url.count('?')
    features['count_equal'] = url.count('=')
    features['count_underscore'] = url.count('_')
    features['count_percent'] = url.count('%')
    features['count_ampersand'] = url.count('&')
    features['count_slash'] = url.count('/')
    features['count_digits'] = sum(c.isdigit() for c in url)
    features['count_letters'] = sum(c.isalpha() for c in url)

    # Ratios
    features['digit_ratio'] = features['count_digits'] / len(url) if len(url) > 0 else 0
    features['letter_ratio'] = features['count_letters'] / len(url) if len(url) > 0 else 0

    # IP address in URL
    ip_pattern = re.compile(
        r'(([01]?\d\d?|2[0-4]\d|25[0-5])\.){3}([01]?\d\d?|2[0-4]\d|25[0-5])'
    )
    features['has_ip'] = 1 if ip_pattern.search(url) else 0

    # Subdomain count (number of dots in domain)
    features['subdomain_count'] = domain.count('.')

    # Suspicious keywords
    suspicious_words = ['login', 'secure', 'account', 'verify', 'update',
                         'bank', 'confirm', 'signin', 'password', 'ebayisapi',
                         'webscr', 'paypal', 'free', 'click']
    features['suspicious_word_count'] = sum(1 for w in suspicious_words if w in url.lower())

    # URL shortener check
    shorteners = ['bit.ly', 'goo.gl', 'tinyurl', 't.co', 'ow.ly', 'is.gd', 'buff.ly']
    features['is_shortened'] = 1 if any(s in url.lower() for s in shorteners) else 0

    # Presence of '//' anywhere in the (scheme-stripped) URL — redirect trick
    features['double_slash_redirect'] = 1 if '//' in url else 0

    # Number of directories in path
    features['path_depth'] = url.count('/') 

    # Presence of port number
    features['has_port'] = 1 if re.search(r':\d{2,5}', domain) else 0

    return features


if __name__ == "__main__":
    df = pd.read_csv('/home/claude/phishing_project/data_binary.csv')

    print(f"Extracting features for {len(df)} URLs...")
    feature_list = df['url'].apply(extract_features)
    feature_df = pd.DataFrame(list(feature_list))

    final_df = pd.concat([df[['url', 'label']].reset_index(drop=True), feature_df], axis=1)
    final_df.to_csv('/home/claude/phishing_project/data_features.csv', index=False)

    print("Feature extraction done. Shape:", final_df.shape)
    print(final_df.head())
