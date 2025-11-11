from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import hashlib
import secrets
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

DATABASE = 'tetris.db'

def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """初始化数据库"""
    conn = get_db()
    cursor = conn.cursor()

    # 创建用户表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id TEXT PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')

    # 创建分数表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            username TEXT NOT NULL,
            score INTEGER NOT NULL,
            level INTEGER NOT NULL,
            lines INTEGER NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    conn.commit()
    conn.close()

def hash_password(password):
    """密码哈希"""
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({'status': 'ok', 'message': '服务运行正常'})

@app.route('/api/register', methods=['POST'])
def register():
    """用户注册"""
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '')

    # 验证输入
    if not username or len(username) < 2 or len(username) > 20:
        return jsonify({'success': False, 'message': '用户名长度必须在2-20个字符之间'}), 400

    if not password or len(password) < 6:
        return jsonify({'success': False, 'message': '密码至少需要6个字符'}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()

        # 检查用户名是否已存在
        cursor.execute('SELECT id FROM users WHERE username = ?', (username,))
        if cursor.fetchone():
            return jsonify({'success': False, 'message': '用户名已被注册'}), 400

        # 创建新用户
        user_id = 'user_' + secrets.token_hex(16)
        hashed_password = hash_password(password)
        created_at = datetime.now().isoformat()

        cursor.execute(
            'INSERT INTO users (id, username, password, created_at) VALUES (?, ?, ?, ?)',
            (user_id, username, hashed_password, created_at)
        )
        conn.commit()
        conn.close()

        return jsonify({
            'success': True,
            'message': '注册成功',
            'user': {
                'id': user_id,
                'username': username
            }
        })

    except Exception as e:
        return jsonify({'success': False, 'message': f'注册失败: {str(e)}'}), 500

@app.route('/api/login', methods=['POST'])
def login():
    """用户登录"""
    data = request.json
    username = data.get('username', '').strip()
    password = data.get('password', '')

    if not username or not password:
        return jsonify({'success': False, 'message': '请输入用户名和密码'}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()

        # 查找用户
        cursor.execute('SELECT id, username, password FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()

        if not user:
            return jsonify({'success': False, 'message': '用户名不存在'}), 401

        # 验证密码
        hashed_password = hash_password(password)
        if user['password'] != hashed_password:
            return jsonify({'success': False, 'message': '密码错误'}), 401

        return jsonify({
            'success': True,
            'message': '登录成功',
            'user': {
                'id': user['id'],
                'username': user['username']
            }
        })

    except Exception as e:
        return jsonify({'success': False, 'message': f'登录失败: {str(e)}'}), 500

@app.route('/api/scores', methods=['GET'])
def get_scores():
    """获取排行榜"""
    tab = request.args.get('tab', 'global')

    try:
        conn = get_db()
        cursor = conn.cursor()

        if tab == 'today':
            # 今日榜
            today = datetime.now().date().isoformat()
            cursor.execute('''
                SELECT user_id, username, MAX(score) as score, level, lines, timestamp
                FROM scores
                WHERE DATE(timestamp) = ?
                GROUP BY user_id
                ORDER BY score DESC
                LIMIT 50
            ''', (today,))
        else:
            # 全球榜 - 每个用户的最高分
            cursor.execute('''
                SELECT user_id, username, MAX(score) as score, level, lines, timestamp
                FROM scores
                GROUP BY user_id
                ORDER BY score DESC
                LIMIT 50
            ''')

        scores = []
        for row in cursor.fetchall():
            scores.append({
                'nickname': row['username'],
                'score': row['score'],
                'level': row['level'],
                'lines': row['lines'],
                'timestamp': row['timestamp']
            })

        # 获取总玩家数
        cursor.execute('SELECT COUNT(DISTINCT user_id) as count FROM scores')
        player_count = cursor.fetchone()['count']

        conn.close()

        return jsonify({
            'success': True,
            'scores': scores,
            'playerCount': player_count
        })

    except Exception as e:
        return jsonify({'success': False, 'message': f'获取排行榜失败: {str(e)}'}), 500

@app.route('/api/scores', methods=['POST'])
def save_score():
    """保存分数"""
    data = request.json
    user_id = data.get('userId')
    username = data.get('username')
    score = data.get('score')
    level = data.get('level')
    lines = data.get('lines')

    if not all([user_id, username, score is not None, level, lines]):
        return jsonify({'success': False, 'message': '缺少必要参数'}), 400

    try:
        conn = get_db()
        cursor = conn.cursor()

        # 检查是否是最高分
        cursor.execute(
            'SELECT MAX(score) as max_score FROM scores WHERE user_id = ?',
            (user_id,)
        )
        result = cursor.fetchone()
        max_score = result['max_score'] if result['max_score'] else 0

        is_new_high_score = score > max_score

        # 保存分数
        timestamp = datetime.now().isoformat()
        cursor.execute(
            'INSERT INTO scores (user_id, username, score, level, lines, timestamp) VALUES (?, ?, ?, ?, ?, ?)',
            (user_id, username, score, level, lines, timestamp)
        )
        conn.commit()

        # 获取排名
        cursor.execute('''
            SELECT COUNT(*) + 1 as rank FROM (
                SELECT user_id, MAX(score) as max_score
                FROM scores
                GROUP BY user_id
                HAVING max_score > ?
            )
        ''', (score,))
        rank = cursor.fetchone()['rank']

        conn.close()

        return jsonify({
            'success': True,
            'isNewHighScore': is_new_high_score,
            'rank': rank,
            'bestScore': max(score, max_score)
        })

    except Exception as e:
        return jsonify({'success': False, 'message': f'保存分数失败: {str(e)}'}), 500

@app.route('/api/scores/user/<user_id>', methods=['DELETE'])
def delete_user_scores(user_id):
    """删除用户的所有分数"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM scores WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()

        return jsonify({'success': True, 'message': '成绩已清除'})

    except Exception as e:
        return jsonify({'success': False, 'message': f'清除失败: {str(e)}'}), 500

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
