import os
import requests
import google.generativeai as genai
import random

# جلب البيانات من Secrets
GEMINI_KEY = os.environ.get('GEMINI_API_KEY')
BLOG_ID = os.environ.get('BLOG_ID')
CLIENT_ID = os.environ.get('BLOGGER_CLIENT_ID')
CLIENT_SECRET = os.environ.get('BLOGGER_CLIENT_SECRET')
REFRESH_TOKEN = os.environ.get('BLOGGER_REFRESH_TOKEN')

# رابط الأفيليت
AFFILIATE_LINK = "https://www.checkout-ds24.com/redir/533733/snow002023/"

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')

def get_access_token():
    url = "https://oauth2.googleapis.com/token"
    data = {
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'refresh_token': REFRESH_TOKEN,
        'grant_type': 'refresh_token'
    }
    response = requests.post(url, data=data)
    result = response.json()
    
    if 'access_token' in result:
        return result['access_token']
    else:
        # هذه الرسالة ستظهر في صفحة الأكشنز لتخبرنا بالسبب الحقيقي
        print("--- DEBUG INFO ---")
        print(f"❌ Google Response Error: {result}")
        print("------------------")
        return None

def post_to_blogger():
    token = get_access_token()
    if not token:
        print("❌ لم يتم الحصول على صلاحية الدخول (Access Token).")
        return

    # تجربة نشر مقال بسيط جداً للتأكد من الاتصال
    url = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/posts/"
    headers = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}
    payload = {
        'kind': 'blogger#post',
        'title': 'Test Post From Automation',
        'content': 'This is a test post to verify connection.'
    }
    
    r = requests.post(url, headers=headers, json=payload)
    if r.status_code == 200:
        print("✅ SUCCESS! المقال نُشر بنجاح.")
    else:
        print(f"❌ FAILED! Error: {r.text}")

if __name__ == "__main__":
    post_to_blogger()
