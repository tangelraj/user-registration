from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for WTForms and flash messages

class RegistrationForm(FlaskForm):
    fullname = StringField("Full Name", validators=[DataRequired(message="Full name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Enter a valid email address")])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6, message="Password must be at least 6 characters")])
    confirm_password = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo("password", message="Passwords must match")])
    submit = SubmitField("Register")

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f"Welcome, {form.fullname.data}! Your account has been created.", "success")
        return redirect(url_for("register"))
    return render_template("register.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
