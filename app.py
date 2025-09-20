from json import dumps
import uuid
from flask import Flask, Response, abort, flash, request
from werkzeug.utils import secure_filename

import consts
from error_codes import NO_FILE_IN_FILES
from make_error_response import make_error_response
from process_image import create_thumbnail

app = Flask(__name__, static_folder=consts.STORAGE_FOLDER_NAME)
app.config['MAX_CONTENT_LENGTH'] = 4 * 1000 * 1000

def make_file_path(filename):
    return f"{consts.STORAGE_FOLDER_PATH}{consts.SLASH}{filename}"

@app.route("/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        abort(make_error_response(status_code=403,
                                  message="No file named 'file' found in form data!",
                                  error_code=NO_FILE_IN_FILES))

    file = request.files['file']
    filename = secure_filename(file.filename)

    # it can happen when filename was totally erased by secure_filename
    # for example because it can be fully cyrillic
    if "." not in filename: 
        filename = f".{filename}"

    mimetype = file.mimetype
    uuid_filename = f'{uuid.uuid4()}-{filename}'
    filepath = make_file_path(uuid_filename)
    file.save(dst=filepath)
    thumbnail = None
    if mimetype in consts.IMAGE_TYPES:
        # compress image and create thumbnail
        thumbnail = create_thumbnail(filepath, uuid_filename)
    file_url = f'/{uuid_filename}'
    thumbnail_url = f'/{thumbnail}' if thumbnail else None
    result = {
        "url": file_url,
        "thumbnail": thumbnail_url,
        "type": mimetype
    }
    return {
        "status": 200,
        "data": result
    }

@app.route('/<filename>')
def get_file(filename):
    print('secure filename is: ', secure_filename(filename))
    return app.send_static_file(secure_filename(filename))

@app.errorhandler(404)
def page_not_found(error):
    print(error)
    return {
        "status": 404,
        "data": {
            "message": "Not found"
        }
    }
