from flask import Flask, jsonify, request, render_template
import json
app = Flask(__name__)

#f = open("db.json","r")
# print (db.json, read)
#f close()  # to close the file

def getAllTodos():
    with open("db.json") as file:
        return json.load(file)
        #return file.read()

def addTodo(data):
    with open("db.json", "w")as file:
        # data = getAllTodos()
        # data.append(singleTodo)
         json.dump(data, file, indent=4) # when we have to write file in json

@app.route("/")
def home():
    return render_template("index.html")
    #return "welcome to Flask ToDo App"

@app.route("/create", methods=["POST"])
def createTodo():
    body = request.json
    data = getAllTodos()
    test = {
        "id": len(data) + 1,  #len (length)  to check the length of data
        "task":body["task"]
    }
    data.append(test)
    #print(body)
    addTodo(data)
    return "todo create success"

@app.route("/read", methods=["GET"])
def readTodo():
    data = getAllTodos()
    return jsonify(data)
    #return data
    #return "todo read success"

@app.route("/update/<int:tid>", methods=["PUT"])
def updateTodo(tid):
    data = request.json
    allTodos = getAllTodos()
    todos = []
    for item in allTodos:
        if item["id"] == tid:
            item["task"] = data["task"]
        todos.append(item)
    addTodo(todos)
    # print(tid)
    # print(data)
    return "todo update success"

@app.route("/delete/<int:tid>", methods=["DELETE"])  #(dynamic id "<int:>")
def deleteTodo(tid):
    data = getAllTodos()
    todos = []
    for item in data:
        if item["id"] != tid:
            todos.append(item)

    addTodo(todos)
    return "todo delete success"


if __name__ == "__main__":
    app.run(debug=True)