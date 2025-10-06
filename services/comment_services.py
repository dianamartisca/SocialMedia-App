from models import Comment, db
from .sentiment_services import analize_content


def create_comment(data):
    content = data.get("content")
    post_id = data.get("post_id")

    if not post_id:
        raise ValueError("Post_id cannot be empty")
    if not content:
        raise ValueError("Content cannot be empty")

    sentiment = analize_content(content)
    comment = Comment(content=data["content"], sentiment=sentiment, post_id=data["post_id"])
    db.session.add(comment)

    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise e

    return {
        "id": comment.id,
        "content": comment.content,
        "sentiment": sentiment,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
        "post_id": comment.post_id
    }

def get_comment(comment_id):
    comment = db.session.get(Comment, comment_id)
    if not comment:
        return None

    return {
        "id": comment.id,
        "content": comment.content,
        "sentiment": comment.sentiment,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
        "post_id": comment.post_id
    }


def get_all_comments():
    comments = Comment.query.all()
    if not comments:
        return []

    return [{
        "id": comment.id,
        "content": comment.content,
        "sentiment": comment.sentiment,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
        "post_id": comment.post_id
    } for comment in comments]


def update_comment(comment_id, data):
    comment = db.session.get(Comment, comment_id)

    if not comment:
        raise ValueError("Comment not found")

    if not len(data):
        raise ValueError("Payload cannot be empty")

    content = data.get("content")
    if not content:
        raise ValueError("Content cannot be empty")
    comment.content = content

    sentiment = analize_content(content)
    comment.sentiment = sentiment

    comment.updated_at = db.func.now()

    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        raise e

    return {
        "id": comment.id,
        "content": comment.content,
        "sentiment": comment.sentiment,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
        "post_id": comment.post_id
    }


def delete_comment(comment_id):
    comment = db.session.get(Comment, comment_id)

    if not comment:
        return {"message": "Comment not found"}

    db.session.delete(comment)

    try:
        db.session.commit()
        return {"message": "Comment deleted successfully"}
    except Exception as e:
        db.session.rollback()
        raise e

