from flask import Blueprint
from controllers.comment_controller import *
from services.post_services import get_comments_by_post_id

comments_routes = Blueprint("comments_routes", __name__)


@comments_routes.route('/comments', methods=['POST'])
def create_comment():
    return add_comment()

@comments_routes.route('/comments', methods=['GET'])
def list_comments():
    return get_comments()

@comments_routes.route('/comments/<int:comment_id>', methods=['GET'])
def list_comment_by_id(comment_id):
    return get_comment_by_id(comment_id)

@comments_routes.route('/posts/<int:post_id>/comments', methods=['GET'])
def list_comments_by_post_id(post_id):
    return get_comments_by_post_id(post_id)

@comments_routes.route('/comments/<int:comment_id>', methods=['PUT'])
def update_comment_by_id(comment_id):
    return put_comment_by_id(comment_id)

@comments_routes.route('/comments/<int:comment_id>', methods=['DELETE'])
def remove_comment_by_id(comment_id):
    return delete_comment_by_id(comment_id)

