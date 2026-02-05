from flask import Blueprint, request, jsonify

from src.agent import initialize_agent


chatbot_bp = Blueprint('chatbot', __name__)


@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('query', '')

    # Here you would integrate your chatbot logic to generate a response
    # For demonstration, we'll just echo the user's message

    agent = initialize_agent()

    response = agent.invoke(
            {"messages": [{"role": "user", "content": user_message}]}, 
        )

    return jsonify({"response": response['messages'][-1].content})