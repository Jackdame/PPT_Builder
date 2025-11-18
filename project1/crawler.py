import requests
import os
import random
import re
def download_ppt_background():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    }

    api_url = "url"
    keyword = "ppt背景"
    
    params_sets = [
        {"q": keyword, "first": "1", "count": "35", "qft": "+filterui:aspect-wide"},
        {"q": keyword, "first": "1", "count": "35", "qft": "+filterui:photo-photo"},
    ]
    
    try:

        for params in params_sets:
            response = requests.get(api_url, headers=headers, params=params)
            response.raise_for_status()
            pattern = r'murl&quot;:&quot;(https?://[^&]+)'
            image_urls = re.findall(pattern, response.text)
            if image_urls:
                selected_url = random.choice(image_urls)
                img_response = requests.get(selected_url, headers=headers, stream=True)
                img_response.raise_for_status()
                
                content_type = img_response.headers.get('Content-Type', '')
                if 'jpeg' in content_type or 'jpg' in content_type:
                    ext = ".jpg"
                elif 'png' in content_type:
                    ext = ".png"
                else:
                    ext = ".jpg" 
                filename = f"background{ext}"
                with open(filename, "wb") as f:
                    for chunk in img_response.iter_content(chunk_size=8192):
                        f.write(chunk)
                return os.path.abspath(filename)
        return None
    except Exception as e:
        return None

