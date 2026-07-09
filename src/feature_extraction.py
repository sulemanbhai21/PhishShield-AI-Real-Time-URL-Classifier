import re

def extract_features(url):
    url_str = str(url).lower()
    features = {}
    
    # 5 Core structural features
    features['url_length'] = len(url_str)
    features['num_dots'] = url_str.count('.')
    features['has_at_symbol'] = 1 if '@' in url_str else 0
    features['num_hyphens'] = url_str.count('-')
    
    # IP Address check
    ip_pattern = r'(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])'
    features['has_ip'] = 1 if re.search(ip_pattern, url_str) else 0
    
    # 3 Advanced security additions
    features['num_slashes'] = url_str.count('/')
    features['is_http'] = 1 if url_str.startswith('http://') else 0
    
    keywords = ['login', 'verify', 'update', 'submit', 'bank', 'secure', 'account']
    features['has_suspicious_keyword'] = 1 if any(word in url_str for word in keywords) else 0
    
    return features