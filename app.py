from flask import Flask, render_template_string, request, send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Frame
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from io import BytesIO
import tempfile

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":

        buffer = BytesIO()
        width, height = A4
        c = canvas.Canvas(buffer, pagesize=A4)

        # -------- LEFT GREY PANEL --------
        c.setFillColorRGB(0.45, 0.45, 0.55)
        c.rect(0, 0, width * 0.35, height, fill=1)

        # -------- PROFILE IMAGE --------
        image_file = request.files.get("photo")
        if image_file and image_file.filename != "":
            temp = tempfile.NamedTemporaryFile(delete=False)
            image_file.save(temp.name)
            c.drawImage(temp.name, 50, height - 200, 120, 120, mask='auto')

        # -------- LEFT TEXT --------
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 20)
        c.drawString(40, height - 230, request.form["name"].upper())

        c.setFont("Helvetica", 12)
        c.drawString(40, height - 250, request.form["job"])

        # Contact
        c.setFont("Helvetica-Bold", 14)
        c.drawString(40, height - 300, "CONTACT")
        c.setFont("Helvetica", 11)
        c.drawString(40, height - 320, request.form["location"])
        c.drawString(40, height - 340, request.form["email"])
        c.drawString(40, height - 360, request.form["phone"])

        # Skills
        c.setFont("Helvetica-Bold", 14)
        c.drawString(40, height - 400, "SKILLS")
        c.setFont("Helvetica", 11)
        c.drawString(40, height - 420, request.form["skills"])

        # Languages
        c.setFont("Helvetica-Bold", 14)
        c.drawString(40, height - 460, "LANGUAGES")
        c.setFont("Helvetica", 11)
        c.drawString(40, height - 480, request.form["languages"])

        # -------- RIGHT SIDE --------
        right_x = width * 0.4
        y = height - 100

        c.setFillColor(colors.black)

        # Summary
        c.setFont("Helvetica-Bold", 16)
        c.drawString(right_x, y, "PROFILE SUMMARY")
        y -= 20
        c.setFont("Helvetica", 11)
        c.drawString(right_x, y, request.form["summary"])
        y -= 40

        # Experience
        c.setFont("Helvetica-Bold", 16)
        c.drawString(right_x, y, "WORK EXPERIENCE")
        y -= 20
        c.setFont("Helvetica", 11)
        c.drawString(right_x, y, request.form["experience"])
        y -= 40

        # Education
        c.setFont("Helvetica-Bold", 16)
        c.drawString(right_x, y, "EDUCATION")
        y -= 20
        c.setFont("Helvetica", 11)
        c.drawString(right_x, y, request.form["education"])

        c.save()
        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name="Professional_Resume.pdf",
            mimetype="application/pdf"
        )

    return render_template_string("""
<!DOCTYPE html>
<html>
<head>
<title>Professional Resume Builder</title>
<style>
body{font-family:Arial;background:#f4f4f4;padding:40px;}
form{background:white;padding:20px;width:450px;margin:auto;}
input,textarea{width:100%;margin-bottom:10px;padding:8px;}
button{padding:10px;width:100%;background:#444;color:white;border:none;}
</style>
</head>
<body>

<form method="POST" enctype="multipart/form-data">
<h3>Professional Resume Builder</h3>

<input name="name" placeholder="Full Name" required>
<input name="job" placeholder="Job Title" required>
<input name="location" placeholder="Location">
<input name="email" placeholder="Email">
<input name="phone" placeholder="Phone">

<textarea name="summary" placeholder="Profile Summary"></textarea>
<textarea name="experience" placeholder="Work Experience"></textarea>
<textarea name="education" placeholder="Education"></textarea>

<input name="skills" placeholder="Skills (comma separated)">
<input name="languages" placeholder="Languages">

<label>Upload Profile Photo</label>
<input type="file" name="photo">

<button type="submit">Download Resume PDF</button>

</form>

</body>
</html>
""")

if __name__ == "__main__":
    app.run(debug=True)