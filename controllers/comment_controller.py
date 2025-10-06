from flask import jsonify, request
from services import (
    create_comment, get_comment, get_all_comments,
    update_comment, delete_comment)


def add_comment():
    try:
        data = request.get_json()
        new_comment = create_comment(data)
        return jsonify(new_comment), 201
    except ValueError as ve:
        return jsonify({"message": str(ve)}), 400
    except Exception as e:
        return jsonify({"message": str(e)}), 500


def get_comment_by_id(comment_id):
    comment = get_comment(comment_id)
    if comment:
        return jsonify(comment), 200
    return jsonify({"message": "Comment not found"}), 404


def get_comments():
    comments = get_all_comments()
    if not comments:
        return jsonify([]), 200
    return jsonify(comments), 200


def put_comment_by_id(comment_id):
    try:
        data = request.get_json()
        updated_comment = update_comment(comment_id, data)
        return jsonify(updated_comment), 200
    except ValueError as ve:
        return jsonify({"message": str(ve)}), 400
    except Exception as e:
        return jsonify({"message": str(e)}), 500


def delete_comment_by_id(comment_id):
    try:
        result = delete_comment(comment_id)
        if result.get("message") == "Comment not found":
            return jsonify(result), 404
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"message": str(e)}), 500
