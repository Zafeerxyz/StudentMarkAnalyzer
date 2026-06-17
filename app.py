from flask import Flask, render_template, request

app = Flask(__name__)

def grade(average):
    if average >= 90 :
        
        return "A+"
    elif average >= 80 :
        return "A"
    elif average >=70 :
        return "B"
    elif average >=60 :
        return "C"
    else: 
        return "F GRADE"
    
def remark(grade):
    if grade == "A+":
        return "Outstanding"

    elif grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Good"
    elif grade == "C":
        return "Average"
    else:
        return "Needs Improvement"
    
def badge(grade):
    if grade == "A+":
        return "success"
    elif grade == "A":
        return "primary"
    elif grade == "B":
        return "info"
    elif grade == "C":
        return "warning"
    else:
        return "danger"
    
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/result", methods=["POST","GET"])
def result():
    
    if request.method == "POST":
        name = request.form["text"]

        maths = int(request.form["number"])
        science = int(request.form["number2"])
        english = int(request.form["number3"])
        if name == "":
            return "Student name required"
        if maths<0 or science<0 or english < 0 :
            return "Marks cannot be negative"
        if maths>100 or science>100 or english > 100 : 
            return "Marks should be between 0 and 100" 
        
        total = maths + science + english
    
        average = round((total / 3),2)
        Grade = grade(average)
        remarks = remark(Grade)
        badge_color = badge(Grade)
        
        if average >= 60:
            status = "PASS"
        else:
            status = "FAIL"
                
        
        
        
        return render_template(
        "result.html",name=name,total=total,
        average=average,Grade = Grade,
        maths =maths,science = science,english = english,
        remarks = remarks,badge_color=badge_color,status=status
        )
    else:
        return render_template("index.html")
    

if __name__ == "__main__":
    app.run(debug=True)