from app import create_app

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

app = create_app()

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
