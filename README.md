# VueDemo Backend

这是一个用于复习后端分层思想的 FastAPI 标准骨架示例。

## 目录结构

```text
backend
├─ app
│  ├─ api          接口层：定义接口、路由
│  ├─ core         配置层：读取 .env 配置
│  ├─ tasks        定时任务
│  ├─ crud         DAO 层：和数据库打交道，负责增删改查
│  ├─ db           数据库连接
│  ├─ models       数据库建模层，数据库有什么表，这里就有什么模型
│  ├─ schemas      前端请求/后端响应的数据格式
│  ├─ services     服务层，路由后的业务逻辑一般放这里
│  └─ main.py      项目入口
├─ .env.example    环境变量示例
├─ requirements.txt
└─ README.md
```

## 分层理解

```text
前端请求
  -> api 路由层
  -> services 服务层
  -> crud/dao 数据访问层
  -> db 数据库连接
  -> models 数据库表模型
```

## 启动方式

创建虚拟环境：

```bash
python -m venv .venv
```

激活虚拟环境：

```powershell
.\.venv\Scripts\Activate.ps1
```

安装依赖：

```bash
pip install -r requirements.txt
```

复制配置：

```bash
copy .env.example .env
```

本项目默认使用 MySQL。你的本地 `.env` 可以这样写：

```env
DATABASE_URL=mysql+pymysql://root:123456@127.0.0.1:3306/vuedemo_db?charset=utf8mb4
```

需要先在 MySQL 或 DBeaver 中创建数据库：

```sql
CREATE DATABASE IF NOT EXISTS vuedemo_db
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

启动：

```bash
uvicorn app.main:app --reload --port 8000
```

接口文档：

```text
http://127.0.0.1:8000/docs
```

健康检查：

```text
http://127.0.0.1:8000/api/health
```

用户接口：

```text
GET    /api/users
POST   /api/users
GET    /api/users/{user_id}
PUT    /api/users/{user_id}
DELETE /api/users/{user_id}
```

## 示例数据流

以新增用户为例：

```text
POST /api/users
  -> app/api/routes/users.py
  -> app/services/user_service.py
  -> app/crud/user_crud.py
  -> app/models/user.py
  -> 数据库
```

## .env 是什么

`.env` 是本地配置文件，用来保存数据库地址、项目环境、密钥等信息。真实密码不要提交到 GitHub，所以项目只提交 `.env.example`。
