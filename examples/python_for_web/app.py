import os
from collections import Counter
from flask import Flask, render_template, request

app = Flask(__name__)
# جلوگیری از کش شدن فایل‌های استاتیک هنگام توسعه
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0


@app.route('/')
def home():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = '۳۰ روز یادگیری پایتون'
    return render_template('home.html', techs=techs, name=name, title='خانه')


@app.route('/about')
def about():
    name = '۳۰ روز یادگیری پایتون'
    return render_template('about.html', name=name, title='درباره دوره')


@app.route('/result')
def result():
    return render_template('result.html', text='', char_count=0, word_count=0, top_words=[], title='نتیجه تحلیل')


@app.route('/post', methods=['GET', 'POST'])
def post():
    name = 'تحلیلگر متن'
    if request.method == 'GET':
        return render_template('post.html', name=name, title=name)
    content = request.form.get('content', '').strip()
    words = content.split()
    top_words = Counter(words).most_common(5)
    return render_template(
        'result.html',
        text=content,
        char_count=len(content),
        word_count=len(words),
        top_words=top_words,
        title='نتیجه تحلیل',
    )


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', '0') == '1'
    app.run(debug=debug, host='127.0.0.1', port=port)
