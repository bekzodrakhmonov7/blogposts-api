# Blogposts API

A simple FastAPI-based REST API for managing blog posts with MySQL database.

**Note:** Only this README was vibecoded with [opencode](https://opencode.ai). The rest of the code was written by nads, mainly with FastAPI docs.

## Features

- Create, read, update, and delete blog posts
- Search posts by title, content, or category
- Support for tags (stored as JSON)
- Automatic timestamps (created_at, updated_at)
- MySQL database with SQLModel ORM

## Tech Stack

- FastAPI
- SQLModel
- MySQL (via PyMySQL)
- Pydantic Settings

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure environment variables in `.env`:

```
mysql_host=localhost
mysql_port=3306
mysql_user=root
mysql_pass=your_password
mysql_db=blogposts
```

3. Run the server:

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/posts` | Create a new post |
| GET | `/posts/` | List all posts (supports search) |
| GET | `/posts/{post_id}` | Get a single post |
| PUT | `/posts/{post_id}` | Update a post |
| DELETE | `/posts/{post_id}` | Delete a post |

## Example

Create a post:

```bash
curl -X POST "http://localhost:8000/posts" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Post",
    "content": "Hello world!",
    "category": "tech",
    "tags": ["python", "fastapi"]
  }'
```

Search posts:

```bash
curl "http://localhost:8000/posts/?term=python"
```

The project was done according to <https://roadmap.sh/projects/blogging-platform-api> guidelines
