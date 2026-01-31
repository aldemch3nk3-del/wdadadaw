from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "SUPER_STARS_SECRET_KEY"

continue_url = "https://share.google/images/nN32IC20Y2cYIEIkH"
admin_name = "Lyrne"
admin_pass = "sb39#$99haldB"
sub_text_default = "😇 Чтобы забрать приз, выполни простое задание\n\nПодпишись на эти каналы спонсоров 👇️\n@durov\n@telegram"

@app.route("/web")
def index():
    return render_template("index.html")

@app.route("/web/boxes")
def boxes():
    return render_template("boxes.html")

@app.route("/web/subtask")
def subtask():
    try:
        with open("static/subtxt.txt", "r", encoding="utf-8") as f:
            subtext = f.read()
    except:
        subtext = sub_text_default
    return render_template("subtask.html", subtext=subtext)

@app.route("/web/final")
def final():
    return render_template("final.html", continue_url=continue_url)

@app.route("/web/admin", methods=["GET", "POST"])
def admin():
    global continue_url
    msg = ""
    if request.method == "POST":
        login = request.form.get("login", '')
        password = request.form.get("password", '')
        new_url = request.form.get("continue_url", '')
        if login == admin_name and password == admin_pass:
            session["admin"] = True
            if new_url:
                continue_url = new_url
                msg = "Ссылка обновлена!"
        else:
            msg = "Неверный логин или пароль!"
    return render_template("admin.html", msg=msg, continue_url=continue_url)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)