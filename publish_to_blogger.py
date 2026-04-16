import os
import requests
import google.generativeai as genai
import random

# --- 1. إعداد المتغيرات من GitHub Secrets ---
GEMINI_KEY = os.environ.get('GEMINI_API_KEY')
BLOG_ID = os.environ.get('BLOG_ID')
CLIENT_ID = os.environ.get('BLOGGER_CLIENT_ID')
CLIENT_SECRET = os.environ.get('BLOGGER_CLIENT_SECRET')
REFRESH_TOKEN = os.environ.get('BLOGGER_REFRESH_TOKEN')

# رابط الأفيليت الخاص بك لمنتج Dentitox Pro
AFFILIATE_LINK = "https://www.checkout-ds24.com/redir/533733/snow002023/"

# --- 2. إعداد الذكاء الاصطناعي (Gemini) ---
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')

def get_access_token():
    """توليد Access Token جديد باستخدام الـ Refresh Token"""
    url = "https://oauth2.googleapis.com/token"
    data = {
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'refresh_token': REFRESH_TOKEN,
        'grant_type': 'refresh_token'
    }
    try:
        response = requests.post(url, data=data)
        return response.json().get('access_token')
    except Exception as e:
        print(f"❌ Error getting access token: {e}")
        return None

def generate_seo_article():
    """توليد مقال احترافي، فريد، وصديق لمحركات البحث"""
    # قائمة مواضيع متنوعة لضمان عدم التكرار لمدة سنة
    topics = [
        "The Ultimate Guide to Rebuilding Healthy Gums Naturally",
        "How Natural Ingredients Can Transform Your Oral Hygiene",
        "5 Surprising Ways to Strengthen Your Teeth at Home",
        "The Connection Between Gut Health and a Bright Smile",
        "Why Traditional Toothpastes Might Not Be Enough for Your Gums",
        "Natural Liquid Formulas: The New Era of Dental Care"
    ]
    selected_topic = random.choice(topics)
    
    prompt = f"""
    Write a comprehensive, professional blog post about: {selected_topic}.
    - Language: English.
    - Style: Engaging, informative, and SEO-optimized.
    - Format: Use HTML tags (<h2>, <h3>, <p>, <ul>).
    - Content: Minimum 600 words. Focus on natural solutions for teeth and gums.
    - Product Integration: Introduce 'Dentitox Pro' as the best natural liquid supplement for oral health. Explain how its natural oils and vitamins help rebuild gums.
    - Call to Action: Naturally invite the reader to try Dentitox Pro via this link: {AFFILIATE_LINK}. Make it sound like an expert recommendation.
    - AdSense: Ensure the content is original and high-quality to be accepted by Google AdSense.
    - IMPORTANT: The first line must be the Title ONLY (no symbols or hashtags).
    """
    
    try:
        response = model.generate_content(prompt)
        content_html = response.text
        
        # تقسيم المحتوى: السطر الأول هو العنوان، والباقي هو المقال
        lines = content_html.split('\n')
        title = lines[0].replace('#', '').strip()
        body = "\n".join(lines[1:])
        
        # إضافة صورة احترافية متغيرة من Unsplash (بدون مفتاح API)
        # نستخدم كلمات بحث دقيقة لضمان صور نظيفة ومناسبة للأسنان
        image_keywords = ["dentist", "healthy-smile", "dental-care", "teeth-whitening"]
        keyword = random.choice(image_keywords)
        rand_sig = random.randint(1, 5000)
        
        header_image = f'''
        <div style="text-align:center; margin-bottom:30px;">
            <img src="https://source.unsplash.com/1200x800/?{keyword}&sig={rand_sig}" 
                 alt="Dental Health" 
                 style="max-width:100%; border-radius:15px; box-shadow: 0 10px 20px rgba(0,0,0,0.1);">
        </div>
        '''
        
        final_post_content = header_image + body
        return title, final_post_content
    except Exception as e:
        print(f"❌ Error generating content: {e}")
        return None, None

def post_to_blogger():
    """إرسال المقال إلى بلوجر"""
    token = get_access_token()
    if not token:
        print("❌ Could not retrieve access token.")
        return

    title, final_content = generate_seo_article()
    if not title or not final_content:
        print("❌ Content generation failed.")
        return
    
    url = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/posts/"
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    payload = {
        'kind': 'blogger#post',
        'title': title,
        'content': final_content
    }
    
    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code == 200:
        print(f"✅ SUCCESS! Published Article: {title}")
    else:
        print(f"❌ FAILED to Publish: {response.text}")

if __name__ == "__main__":
    post_to_blogger()
