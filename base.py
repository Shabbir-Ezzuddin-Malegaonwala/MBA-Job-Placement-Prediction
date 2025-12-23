from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

# Initialize Flask application
app = Flask(__name__)

def predict_placement(input_data):
    """
    Predict job placement probability using trained ML model
    
    Args:
        input_data (DataFrame): Student information for prediction
    
    Returns:
        str: Prediction result message
    """
    try:
        # Load pre-trained models
        model_path = os.path.join(os.path.dirname(__file__), "coltransformer.pkl")
        classifier_path = os.path.join(os.path.dirname(__file__), "logmodel.pkl")
        
        column_transformer = pickle.load(open(model_path, "rb"))
        logistic_model = pickle.load(open(classifier_path, "rb"))

        # Transform input data using column transformer
        transformed_data = column_transformer.fit_transform(input_data)

        # Make prediction
        prediction = logistic_model.predict(transformed_data)[0]

        if prediction == 1:
            return "✅ High probability of placement! Your profile shows strong potential for securing the job. Good luck! 🎯"
        else:
            return "⚠️ Based on current profile, placement chances are moderate. Consider improving your skills and experience. Keep pushing! 💪"
    except Exception as e:
        return f"Error in prediction: {str(e)}"

@app.route("/")
def index():
    """Render the home page with input form"""
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def analyze_placement():
    """Process form data and return placement prediction"""
    try:
        # Extract form data
        gender = request.form.get("GENDER")
        ssc_board = request.form.get("sscboard")
        ssc_marks = float(request.form.get("sscmarks"))
        hsc_board = request.form.get("hscboard")
        hsc_marks = float(request.form.get("hscmarks"))
        hsc_subject = request.form.get("subject")
        degree_marks = float(request.form.get("degreemarks"))
        degree_name = request.form.get("degree")
        work_exp = request.form.get("experience")
        emp_test_marks = float(request.form.get("empmarks"))
        mba_specialization = request.form.get("specialisation")
        mba_percentage = float(request.form.get("mba_percent"))
        
        # Create DataFrame with proper column names
        student_data = pd.DataFrame(
            data=[[gender, ssc_marks, ssc_board, hsc_marks, hsc_board, hsc_subject, 
                   degree_marks, degree_name, work_exp, emp_test_marks, 
                   mba_specialization, mba_percentage]],
            columns=['gender', 'ssc_percentage', 'ssc_board', 'hsc_percentage', 'hsc_board',
                    'hsc_subject', 'degree_percentage', 'undergrad_degree', 'work_experience', 
                    'emp_test_percentage', 'specialisation', 'mba_percent']
        )

        # Get prediction result
        result = predict_placement(student_data)
        return render_template("display.html", data=result)
    
    except Exception as e:
        error_message = f"An error occurred while processing your request: {str(e)}"
        return render_template("display.html", data=error_message)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
#     degreemarks=float(Request.form["degreemarks"])
#     drgreename=Request.form["degree"]
#     Exprience=Request.form["Exprience"]
#     empmarks=float(request.form["empmarks"])
#     specialisation=request.form["specialisation"]
#     input_df=pd.DataFrame(data=[[gender,sscmarks,sscboard,hscmarks,hscboard,subject,degreemarks,drgreename,Exprience,empmarks,specialisation,]],columns=[])

#     ans=predictioninputdat(input_df)
#     return render_template("display.html",data=ans)

# if(__name__=="__main__"):
#     app.run(debug=True)
