# ⚡ 5分钟快速部署指南

## 第一步：准备GitHub仓库

```bash
cd /Users/admin/tetris-online

# 初始化Git（如果还没有）
git init

# 添加所有文件
git add .

# 提交
git commit -m "Add online tetris game with backend"

# 在GitHub创建新仓库，然后推送
git remote add origin https://github.com/你的用户名/tetris-online.git
git branch -M main
git push -u origin main
```

## 第二步：部署后端到Render (2分钟)

1. 访问 https://render.com
2. 点击 **"Sign Up"** 或 **"Log In"** (使用GitHub账号)
3. 点击 **"New +"** → **"Web Service"**
4. 点击 **"Connect"** 连接你的GitHub仓库
5. 选择 `tetris-online` 仓库

**填写配置**:
```
Name: tetris-backend
Region: Singapore
Branch: main
Root Directory: backend
Runtime: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app --bind 0.0.0.0:$PORT
Instance Type: Free
```

6. 点击 **"Create Web Service"**
7. 等待部署（约3-5分钟）
8. **复制你的后端URL**: `https://tetris-backend-xxxx.onrender.com`

## 第三步：更新前端配置 (30秒)

打开 `/Users/admin/tetris-online/frontend/index.html`

找到第538行附近：

```javascript
const API_URL = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1'
    ? 'http://localhost:5000/api'
    : 'https://your-backend-url.onrender.com/api'; // 部署后需要替换
```

把 `your-backend-url.onrender.com` 替换成你刚才复制的URL（不带 `/api`）

保存文件，然后提交：

```bash
git add frontend/index.html
git commit -m "Update backend API URL"
git push
```

## 第四步：部署前端到Vercel (2分钟)

1. 访问 https://vercel.com
2. 点击 **"Sign Up"** 或 **"Login"** (使用GitHub账号)
3. 点击 **"Add New..."** → **"Project"**
4. 选择 `tetris-online` 仓库，点击 **"Import"**

**填写配置**:
```
Project Name: tetris-online
Framework Preset: Other
Root Directory: frontend  (点击Edit选择)
```

5. 点击 **"Deploy"**
6. 等待部署（约1-2分钟）
7. **获取你的网址**: `https://tetris-online-xxxx.vercel.app`

## 🎉 完成！

你现在有了：
- ✅ 后端API: `https://tetris-backend-xxxx.onrender.com`
- ✅ 游戏网址: `https://tetris-online-xxxx.vercel.app`

## 🧪 测试

1. 打开你的游戏网址
2. 点击"立即注册"
3. 创建账号并登录
4. 开始玩游戏！
5. 查看排行榜是否正常

## ⚠️ 重要提示

### Render免费套餐说明
- 15分钟无活动会休眠
- 首次访问需要30-60秒唤醒
- 这是正常现象，不是你的问题

### 如果遇到问题

**前端无法连接后端？**
1. 检查API_URL是否正确配置
2. 检查后端是否在Render上显示"Live"状态
3. 打开浏览器开发者工具查看Network错误

**后端部署失败？**
1. 检查Root Directory是否设置为`backend`
2. 检查Build Command和Start Command是否正确
3. 查看Render的Logs标签查看错误信息

## 🔄 更新代码

修改代码后重新部署：

```bash
git add .
git commit -m "Update: 描述你的修改"
git push
```

Render和Vercel会自动检测并重新部署！

## 📊 记录你的部署信息

```
部署日期: __________
后端URL: https://__________.onrender.com
前端URL: https://__________.vercel.app
GitHub: https://github.com/__________/tetris-online
```

## 💡 下一步

1. 分享你的游戏链接给朋友
2. 一起挑战排行榜第一名
3. 查看完整文档：DEPLOYMENT.md

祝你玩得开心！🎮
