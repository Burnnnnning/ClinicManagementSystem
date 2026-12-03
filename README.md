# ClinicManagementSystem · 门诊管理系统

门诊管理课程项目，涵盖医生与患者资料、挂号、诊疗项目、药品与处方、收费结算和工作人员账号管理。

| 目录 | 技术与职责 |
| --- | --- |
| [`backend/`](backend/) | Flask、SQLAlchemy，提供业务接口并访问数据库 |
| [`frontend/`](frontend/) | Vue 3、Element Plus，提供管理界面 |

## 本地运行

需要 Python 3.9 或更新版本，以及 Node.js 22 和 npm。以下命令适用于 macOS 和 Linux。

### 1. 获取代码

用有仓库访问权限的 GitHub 账号克隆项目。

```bash
git clone https://github.com/Burnnnnning/ClinicManagementSystem.git
cd ClinicManagementSystem
```

### 2. 初始化并启动后端

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app run init-db
python -m flask --app run create-user demo
python run.py
```

`create-user` 会提示输入并确认本地演示密码。首次启动时数据库为空，账号由你创建。默认 SQLite 文件位于 `backend/instance/clinic.sqlite3`。`init-db` 只创建缺失的表，可以重复运行。后端监听 `127.0.0.1:5001`。

### 3. 启动前端

另开一个终端，从仓库根目录启动前端。

```bash
cd frontend
npm ci
npm run serve -- --host 127.0.0.1
```

打开 `http://127.0.0.1:8080`，使用刚创建的账号登录。Vue 开发服务器会把 `/api/*` 转发给 Flask，并去掉 `/api` 前缀。

两端启动后，可用以下命令检查代理和数据库。空库会返回包含 `"code": 200` 和 `"data": []` 的 JSON。

```bash
curl -fsS http://127.0.0.1:8080/api/doctor/get_all_doctors
```

在 `frontend/` 执行 `npm run build` 会生成 `frontend/dist/`。Vue 开发服务器的 API 转发只在开发模式生效。

## 连接 SQL Server

如需沿用 SQL Server，先安装 Microsoft ODBC Driver 18 for SQL Server。在后端虚拟环境中执行 `python -m pip install pyodbc`，然后在启动后端的终端设置连接地址。

```bash
export DATABASE_URL='mssql+pyodbc://USER:PASSWORD@HOST:1433/DATABASE?driver=ODBC+Driver+18+for+SQL+Server'
```

将占位符替换为自己的配置，连接地址中的用户名或密码如含特殊字符，需进行 URL 编码。先创建目标数据库，再对空库执行 `init-db`。已有表通过原有数据迁移流程管理。`init-db` 不会修改旧表结构或导入数据。

本项目保留了课程演示的账号处理方式，密码以明文存储。请仅在本地使用测试账号与虚构数据。

## 提交历史与许可证

前后端代码和迁移后的提交历史都在本仓库中。可在仓库根目录按目录查看历史。

```bash
git log -- backend/
git log -- frontend/
```

迁移时从历史清除了硬编码连接配置、含患者与登录样例的 SQL、编辑器快照和 Python 缓存，因此原提交的 ID 已变更。项目未附许可证。
