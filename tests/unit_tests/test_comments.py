import unittest
from models import Comment, db
from config import Config
from flask import Flask
from services import (
    create_post, create_comment, get_comment, get_all_comments,
    update_comment, delete_comment
)

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)


class TestCommentService(unittest.TestCase):

    def setUp(self):
        self.app = app
        self.app_context = self.app.app_context()
        self.app_context.push()

        self.session = db.session

        Comment.metadata.create_all(db.engine)

    def tearDown(self):
        self.session.query(Comment).delete()
        self.session.commit()

        Comment.metadata.drop_all(db.engine)

        self.app_context.pop()

    def test_create_comment(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        data = {"content": "This is a valid comment with content", "post_id": post_data["id"]}
        comment_data = create_comment(data)

        comment = self.session.query(Comment).filter_by(id=comment_data["id"]).first()
        self.assertIsNotNone(comment)
        self.assertEqual(comment.content, "This is a valid comment with content")
        self.assertEqual(comment.post_id, post_data["id"])

    def test_create_comment_empty_content(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        data = {"content": "", "post_id": post_data["id"]}
        with self.assertRaises(ValueError):
            create_comment(data)

    def test_get_comment(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        comment = Comment(content="Test comment", post_id=post_data["id"])
        self.session.add(comment)
        self.session.commit()

        comment_data = get_comment(comment.id)
        self.assertIsNotNone(comment_data)
        self.assertEqual(comment_data["content"], "Test comment")
        self.assertEqual(comment_data["post_id"], post_data["id"])

    def test_get_comment_not_found(self):
        comment_data = get_comment(9999)  # Assuming this ID doesn't exist
        self.assertIsNone(comment_data)

    def test_get_all_comments(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        comment1 = Comment(content="First comment", post_id=post_data["id"])
        comment2 = Comment(content="Second comment", post_id=post_data["id"])
        self.session.add(comment1)
        self.session.add(comment2)
        self.session.commit()

        comments_data = get_all_comments()
        self.assertEqual(len(comments_data), 2)

    def test_update_comment(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        comment = Comment(content="Initial content", post_id=post_data["id"])
        self.session.add(comment)
        self.session.commit()

        data = {"content": "Liked this very much"}
        updated_comment = update_comment(comment.id, data)

        self.assertEqual(updated_comment["content"], "Liked this very much")
        self.assertEqual(updated_comment["sentiment"], "positive")

    def test_update_comment_not_found(self):
        data = {"content": "Updated content"}
        with self.assertRaises(ValueError):
            update_comment(9999, data)  # Assuming this ID doesn't exist

    def test_delete_comment(self):
        data = {"content": "This is a valid post with more than 10 characters"}
        post_data = create_post(data)
        comment = Comment(content="Comment to delete", post_id=post_data["id"])
        self.session.add(comment)
        self.session.commit()

        response = delete_comment(comment.id)
        self.assertEqual(response["message"], "Comment deleted successfully")

        deleted_comment = self.session.query(Comment).filter_by(id=comment.id).first()
        self.assertIsNone(deleted_comment)

    def test_delete_comment_not_found(self):
        response = delete_comment(9999)  # Assuming this ID doesn't exist
        self.assertEqual(response["message"], "Comment not found")


if __name__ == '__main__':
    unittest.main()
