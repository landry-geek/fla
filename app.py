#!/usr/bin/env python3
from flask import Flask

app = Flask(__name__)

@app.route('/')
@app.route('/hello/')
def hello_world():
    return 'Hello World!\n'

@app.route('/hello/<username>')
def hello_user(username):
    return 'Hello %s!\n' % username

@app.route('/feature/<username>')
def feature_user(username):
    return 'Feature %s!\n' % username

@app.route('/new-feature/')
def new_feature():
    return 'New Feature!\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0')
