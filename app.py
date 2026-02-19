from flask import *
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        # get both uploaded files
        f1 = request.files["f1"]
        f2 = request.files["f2"]

        # read file contents
        s1 = f1.read().decode("utf-8").lower()
        s2 = f2.read().decode("utf-8").lower()

        # convert into list
        texts = [s1, s2]

        # vectorize
        cv = CountVectorizer()
        vector = cv.fit_transform(texts)

        # cosine similarity
        cs = cosine_similarity(vector)

        # similarity percentage
        score = round(cs[0][1] * 100, 2)

        # plagiarism level message
        if score > 70:
            msg = "Highly Plagiarized 🚨"
        elif score > 40:
            msg = "Medium Plagiarism ⚠"
        else:
            msg = "Negligible Plagiarism ✅"

        # final output message
        msg = f"Similarity = {score}% → {msg}"

        return render_template("home.html", msg=msg)

    else:
        return render_template("home.html")


app.run(debug=True)
