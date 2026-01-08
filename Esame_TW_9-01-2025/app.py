from flask import Flask, render_template, jsonify, request
import csv
import os

app = Flask(__name__)


@app.route('/index')
def index():
    pass

if __name__ == '__main__':
    app.run(debug=True)
