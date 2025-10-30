# ToDoアプリ — プレゼン資料

ToDoアプリでは、**FastAPI** と **SQLite** を使って、  
シンプルな **ToDo管理アプリ** を作りました。  
APIとUIの両方でタスクを操作できる構成にしています。

---

## 1. 概要

- フレームワーク：FastAPI  
- データベース：SQLite  
- ORM：SQLAlchemy  
- テンプレート：Jinja2  
- 静的ファイル：CSS / JS  
- 目的：ToDoを登録・更新・削除・一覧表示できるようにすること  

API部分ではJSONを返し、UI部分ではHTMLを返します。  
`/v1/todo` がAPI、`/ui/todos` がブラウザ用ページです。

---

## 2. main.py（アプリの起動と設定）

アプリのベース設定をまとめています。  
CORS、ログ、静的ファイル、キャッシュ制御、ルーター登録などを管理します。

```py
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
app = FastAPI(title=settings.PROJECT_NAME)
```  

### ポイント
- `.env`からプロジェクト名などを読み込み  
- CORSを設定して、外部フロントエンドからもアクセス可能に  
- `/static` をマウントしてCSSやJSを配信  
- HTMLだけキャッシュを無効化  

```py
@app.get("/")
def read_root():
    return {"status": "ok", "message": "アプリは起動中です"}
```  

また、  
- `/` はステータス確認用  
- `/v1/health` はヘルスチェック用  
にしています。

---

## 3. CRUD処理（crud/todo.py）

データベース操作をまとめた部分です。  
全てのAPIがここを通って処理されます。

### 一覧取得
```py
def list_todos(db, skip=0, limit=100, completed=None):
    stmt = select(Todo).offset(skip).limit(limit)
    if completed is not None:
        stmt = stmt.where(Todo.completed == completed)
    return db.execute(stmt).scalars().all()
```  
→ `completed=true/false` でフィルタが可能です。

### 作成
```py
def create_todo(db, content, deadline=None):
    obj = Todo(content=content, deadline=deadline, completed=False)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj
```  
→ 新規登録時は自動で `completed=False` にしています。

### 更新と削除
```py
def update_todo(db, todo_id, content=None, completed=None, deadline=None):
    obj = get_todo(db, todo_id)
    if not obj: return None
    if content is not None: obj.content = content
    if completed is not None: obj.completed = completed
    if deadline is not None: obj.deadline = deadline
    db.commit()
    db.refresh(obj)
    return obj
```  

```py
def delete_todo(db, todo_id):
    obj = get_todo(db, todo_id)
    if not obj: return False
    db.delete(obj)
    db.commit()
    return True
```  

---

## 4. UIルーター（ui_router.py）

HTMLページを返す部分です。  
テンプレートエンジンに **Jinja2** を使っています。

```py
@router.get("/todos", response_class=HTMLResponse)
async def show_todos(request: Request, db: Session = Depends(get_db)):
    todos = list_todos(db)
    return templates.TemplateResponse(
        "todos.html", {"request": request, "todos": todos}
    )
```  

> `/ui/todos` にアクセスすると、  
> DBの内容をJinja2テンプレートで表示します。  

`templates/todos.html` の中では  
`{{ todo.content }}` や `{{ todo.deadline|fmt_date }}` のように値を埋め込んでいます。
