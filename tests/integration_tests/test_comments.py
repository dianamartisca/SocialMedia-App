import unittest
from routes import create_app
from models import db, Comment

app = create_app()

class CommentDatabaseIntegrationTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_comment_in_db(self):
        post_response = self.client.post('/posts', json={"content": "This is a test post"})
        self.assertEqual(post_response.status_code, 201)
        post_data = post_response.get_json()
        response = self.client.post('/comments', json={"content": "This is a test comment", "post_id": post_data['id']})
        self.assertEqual(response.status_code, 201)
        data = response.get_json()
        self.assertIn('id', data)
        self.assertEqual(data['content'], 'This is a test comment')
        self.assertEqual(data['post_id'], post_data['id'])

        with self.app.app_context():
            comment = db.session.get(Comment, data['id'])
            self.assertIsNotNone(comment)
            self.assertEqual(comment.content, 'This is a test comment')
            self.assertEqual(comment.post_id, post_data['id'])

    def test_get_comment_by_id_from_db(self):
        post_response = self.client.post('/posts', json={"content": "This is a test post"})
        self.assertEqual(post_response.status_code, 201)
        post_data = post_response.get_json()
        response = self.client.post('/comments', json={"content": "Test comment for DB GET", "post_id": post_data['id']})
        comment_id = response.get_json()['id']

        response = self.client.get(f'/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['id'], comment_id)
        self.assertEqual(data['content'], "Test comment for DB GET")

        with self.app.app_context():
            comment = db.session.get(Comment, comment_id)
            self.assertEqual(comment.content, "Test comment for DB GET")

    def test_update_comment_in_db(self):
        post_response = self.client.post('/posts', json={"content": "This is a test post"})
        self.assertEqual(post_response.status_code, 201)
        post_data = post_response.get_json()
        response = self.client.post('/comments', json={"content": "Old content", "post_id": post_data['id']})
        comment_id = response.get_json()['id']

        response = self.client.put(f'/comments/{comment_id}', json={"content": "Updated content"})
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['content'], "Updated content")

        with self.app.app_context():
            comment = db.session.get(Comment, comment_id)
            self.assertEqual(comment.content, "Updated content")

    def test_delete_comment_from_db(self):
        post_response = self.client.post('/posts', json={"content": "This is a test post"})
        self.assertEqual(post_response.status_code, 201)
        post_data = post_response.get_json()
        response = self.client.post('/comments', json={"content": "Test comment for DELETE", "post_id": post_data['id']})
        comment_id = response.get_json()['id']

        response = self.client.delete(f'/comments/{comment_id}')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['message'], "Comment deleted successfully")

        with self.app.app_context():
            comment = db.session.get(Comment, comment_id)
            self.assertIsNone(comment)

if __name__ == '__main__':
    unittest.main()
