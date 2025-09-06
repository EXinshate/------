from flask import Flask, render_template

app = Flask(__name__)

posts = [
    {
        'id': 1,
        'title': '我的第一篇博客',
        'content': '这是我用 Flask 快速搭建的个人博客，今天天气真好！',
    },
    {
        'id': 2,
        'title': 'Python 后端学习',
        'content': 'Python 是一个非常棒的后端语言，上手快，社区资源丰富。',
    }
]

@app.route('/')
def home():
    return render_template('index.html', posts=posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    post_item = next((p for p in posts if p['id'] == post_id), None)
    if post_item:
        return render_template('post.html', post=post_item)
    return '文章未找到', 404

if __name__ == '__main__':
    app.run(debug=True)