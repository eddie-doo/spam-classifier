from flask import *
import json
from csv import writer

app = Flask(__name__)

def store_text(text):
    list_data = [0, text]

    try:
        with open('dataset2.csv', 'a', newline='') as dataset:
            writer_object = writer(dataset)
            writer_object.writerow(list_data)
            dataset.close()
        return 1
    except:
        return 0

@app.route('/text/', methods=['GET'])
def scramble_page():
    user_query = str(request.args.get('q')) #/unscramble/?word=elloh
    data_set = {'answer': store_text(user_query)}
    json_dump = json.dumps(data_set)
    resp = Response(json_dump, mimetype='application/json')
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp


app.run(port=7777)
