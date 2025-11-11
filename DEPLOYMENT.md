# 🚀 俄罗斯方块网络版部署指南

## 📋 项目结构

```
tetris-online/
├── backend/           # 后端API服务
│   ├── app.py        # Flask应用
│   └── requirements.txt
├── frontend/          # 前端文件
│   └── index.html    # 游戏页面
└── DEPLOYMENT.md     # 本文件
```

## 🔧 本地测试

### 1. 启动后端

```bash
cd /Users/admin/tetris-online/backend
python3 -m pip install -r requirements.txt
python3 app.py
```

后端将在 `http://localhost:5000` 启动

### 2. 测试前端

直接在浏览器中打开:
```bash
open /Users/admin/tetris-online/frontend/index.html
```

或使用Python启动简单服务器:
```bash
cd /Users/admin/tetris-online/frontend
python3 -m http.server 8000
```

然后访问 `http://localhost:8000`

## 🌐 部署到网络

### 方法一：使用Render + Vercel（推荐）

#### 步骤1：部署后端到Render

1. 访问 https://render.com 并登录
2. 点击 "New +" → "Web Service"
3. 连接你的GitHub仓库
4. 配置:
   - **Name**: `tetris-backend`
   - **Region**: `Singapore` 或 `Oregon (US West)`
   - **Branch**: `main`
   - **Root Directory**: `tetris-online/backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - **Instance Type**: `Free`

5. 点击 "Create Web Service"
6. 等待部署完成（约5分钟）
7. **复制你的后端URL**，例如：`https://tetris-backend-xxxx.onrender.com`

#### 步骤2：更新前端配置

打开 `/Users/admin/tetris-online/frontend/index.html`，找到这一行：

```javascript
const API_URL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:5000/api'
    : 'https://your-backend-url.onrender.com/api'; // 部署后需要替换
```

将 `your-backend-url.onrender.com` 替换为你的实际后端URL。

#### 步骤3：部署前端到Vercel

1. 访问 https://vercel.com 并登录
2. 点击 "Add New..." → "Project"
3. 连接你的GitHub仓库
4. 配置:
   - **Project Name**: `tetris-online`
   - **Framework Preset**: `Other`
   - **Root Directory**: 选择 `tetris-online/frontend`

5. 点击 "Deploy"
6. 等待部署完成（约2分钟）
7. 获取你的网站URL，例如：`https://tetris-online-xxxx.vercel.app`

### 方法二：使用Railway（一站式部署）

1. 访问 https://railway.app 并登录
2. 点击 "New Project" → "Deploy from GitHub repo"
3. 选择你的仓库
4. Railway会自动检测并部署前后端

### 方法三：使用Netlify + Render

与方法一类似，只是用Netlify替代Vercel部署前端。

## 📝 部署前准备

### 1. 初始化Git仓库（如果还没有）

```bash
cd /Users/admin/tetris-online
git init
git add .
git commit -m "Initial commit: Online Tetris Game"
```

### 2. 推送到GitHub

1. 在GitHub上创建新仓库 `tetris-online`
2. 推送代码:

```bash
git remote add origin https://github.com/你的用户名/tetris-online.git
git branch -M main
git push -u origin main
```

## 🔒 环境变量（可选）

如果需要更多安全性，可以在Render中设置环境变量：

- `DATABASE_URL`: 外部数据库URL（如PostgreSQL）
- `SECRET_KEY`: API密钥

## 🧪 测试部署

部署完成后测试：

1. **测试后端API**:
   ```bash
   curl https://your-backend-url.onrender.com/api/health
   ```
   应该返回: `{"status":"ok","message":"服务运行正常"}`

2. **测试前端**:
   - 访问你的前端URL
   - 尝试注册账号
   - 尝试玩游戏
   - 检查排行榜是否正常

## 🐛 常见问题

### Q: 前端无法连接后端？

A: 检查以下几点：
1. 后端URL是否正确配置
2. 后端是否已成功部署并运行
3. 检查浏览器控制台的网络错误

### Q: Render后端休眠？

A: Render免费套餐会在15分钟无活动后休眠。首次访问需要30-60秒唤醒。

### Q: 数据库文件在哪？

A: SQLite数据库文件 `tetris.db` 会在后端首次运行时自动创建。

### Q: 如何备份数据？

A:
1. 连接到Render shell
2. 下载 `tetris.db` 文件
3. 或者使用PostgreSQL等持久化数据库

## 📊 性能优化

1. **使用CDN**: 将前端部署到CDN
2. **数据库升级**: 从SQLite升级到PostgreSQL
3. **缓存**: 添加Redis缓存排行榜数据
4. **压缩**: 启用Gzip压缩

## 🔄 更新部署

当你修改代码后：

```bash
git add .
git commit -m "Update: 描述你的修改"
git push
```

Render和Vercel会自动检测并重新部署。

## 💡 下一步优化建议

1. 添加用户头像
2. 添加好友系统
3. 添加实时对战模式
4. 添加聊天功能
5. 添加成就系统

## 🎉 部署成功！

部署完成后，你将得到：

- 🌐 一个公网可访问的网址
- 👥 支持多用户注册登录
- 🏆 全球排行榜
- 💾 云端数据存储

分享你的游戏网址给朋友们一起玩吧！
