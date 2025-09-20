from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import random
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Simulated IBM Watson AI service integration
class FinanceChatbot:
    def __init__(self):
        self.user_profiles = {}
        
    def generate_response(self, user_message, user_type="student"):
        # This would integrate with IBM Watson in a real implementation
        # For now, we'll use a simple rule-based approach with some variability
        
        user_message = user_message.lower()
        
        # Responses tailored to user type
        if "save" in user_message or "saving" in user_message:
            if user_type == "student":
                return "As a student, consider opening a high-yield savings account. Many banks offer student accounts with no fees. Also, try using budgeting apps to track your spending."
            else:
                return "As a professional, you should aim to save at least 20% of your income. Consider automating your savings and exploring certificates of deposit for better interest rates."
                
        elif "tax" in user_message or "taxes" in user_message:
            if user_type == "student":
                return "Students may qualify for education tax credits. Keep track of your tuition expenses and student loan interest payments."
            else:
                return "As a professional, consider maximizing your 401(k) contributions, which can reduce your taxable income. Also, look into itemizing deductions if applicable."
                
        elif "invest" in user_message or "investment" in user_message:
            if user_type == "student":
                return "For students, I recommend starting with low-risk investments like index funds. You can begin with as little as $50 per month using micro-investing apps."
            else:
                return "As a professional, consider a diversified portfolio with a mix of stocks, bonds, and real estate. Your higher income allows for more aggressive investment strategies."
                
        elif "budget" in user_message or "spending" in user_message:
            return "Based on your profile, I can generate a personalized budget. Would you like me to create a monthly budget plan for you?"
            
        else:
            return "I can help you with savings, taxes, investments, and budgeting. What would you like to know more about?"

# Initialize the chatbot
chatbot = FinanceChatbot()

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    user_type = data.get('user_type', 'student')
    
    # Generate response based on user type
    bot_response = chatbot.generate_response(user_message, user_type)
    
    # Return the response
    return jsonify({
        'response': bot_response,
        'timestamp': datetime.now().strftime("%H:%M")
    })

@app.route('/budget-summary', methods=['GET'])
def budget_summary():
    # This would generate a budget summary based on user data
    # For demonstration, we return a static example
    summary = {
        "income": 3500,
        "expenses": 2800,
        "savings": 700,
        "categories": [
            {"name": "Housing", "amount": 1200, "percentage": 43},
            {"name": "Food", "amount": 500, "percentage": 18},
            {"name": "Transportation", "amount": 300, "percentage": 11},
            {"name": "Entertainment", "amount": 200, "percentage": 7},
            {"name": "Other", "amount": 600, "percentage": 21}
        ]
    }
    return jsonify(summary)

@app.route('/spending-insights', methods=['GET'])
def spending_insights():
    # This would analyze spending patterns and provide insights
    # For demonstration, we return a static example
    insights = {
        "overspending_categories": ["Dining out", "Subscription services"],
        "savings_opportunity": 350,
        "comparison": "You're spending 15% more on dining out than similar users",
        "recommendations": [
            "Consider meal prepping to reduce dining out costs",
            "Review your subscriptions and cancel unused services",
            "Set up automatic transfers to savings on payday"
        ]
    }
    return jsonify(insights)

if __name__ == '__main__':
    app.run(debug=True, port=5000)