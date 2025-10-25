#This code is to Demo FLASK
from flask import Flask, jsonify
app = Flask(__name__)
#This is our rest endpoint: GET /api/status
#The Resource is status and verb or Method is GET
@app.route('/api/status',methods=['GET'])
def get_status():
    #we returna python dictionary that jsonify will turn into json response
    return jsonify({
        "status": "up",
        "message": "The Flask API Tutorial is running on my computer"
    })
#optionally run this file only if this file executed directly

if __name__ == '__main__':
    app.run(debug=True)


