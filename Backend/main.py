import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, g
from supabase import create_client, Client

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Initialize Supabase client
supabase_url: str = os.environ.get("SUPABASE_URL")
supabase_key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(supabase_url, supabase_key)

@app.route('/')
def hello_world():
    return 'Hello, Supabase Backend!'

#SIGN UP
@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    try:
        # Supabase will handle email confirmation if enabled in your project settings
        user_response = supabase.auth.sign_up({
            "email": email,
            "password": password
        })
        # Check if user_response.user is not None to confirm successful sign-up
        if user_response.user:
            return jsonify({"message": "User registered successfully! Check your email for a confirmation link."}), 201
        else:
            # Handle potential errors returned by Supabase even if not an exception
            return jsonify({"error": user_response.error.message}), 400
    except Exception as e:
        # Catch any other exceptions during the process
        return jsonify({"error": str(e)}), 500
    
# # SIGN IN
# @app.route('/signin', methods=['POST'])
# def signin():
#     data = request.get_json()
#     email = data.get('email')
#     password = data.get('password')

#     if not email or not password:
#         return jsonify({"error": "Email and password are required"}), 400

#     try:
#         user_response = supabase.auth.sign_in_with_password({
#             "email": email,
#             "password": password
#         })
#         if user_response.user:
#             # Successfully signed in. user_response.session contains session details
#             # You might want to return the access token to the frontend
#             return jsonify({
#                 "message": "User signed in successfully!",
#                 "access_token": user_response.session.access_token,
#                 "user": user_response.user.model_dump() # Convert user object to dict for JSON
#             }), 200
#         else:
#             return jsonify({"error": user_response.error.message}), 401 # Unauthorized
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
    
# ###
# def login_required(f):
#     @functools.wraps(f)
#     def decorated_function(*args, **kwargs):
#         auth_header = request.headers.get('Authorization')
#         if not auth_header:
#             return jsonify({"error": "Authorization header missing"}), 401

#         # Expected format: "Bearer YOUR_ACCESS_TOKEN"
#         token = auth_header.split(" ")[1] if len(auth_header.split(" ")) > 1 else None

#         if not token:
#             return jsonify({"error": "Bearer token missing"}), 401

#         try:
#             # Verify the token with Supabase
#             user_response = supabase.auth.get_user(token)
#             if user_response.user:
#                 g.user = user_response.user # Store user information in Flask's global context
#                 return f(*args, **kwargs)
#             else:
#                 return jsonify({"error": user_response.error.message}), 401
#         except Exception as e:
#             return jsonify({"error": "Invalid or expired token"}), 401
#     return decorated_function

# import functools # Needed for @functools.wraps

# @app.route('/protected_data')
# @login_required # Use the decorator to protect this route
# def protected_data():
#     # If we reach here, the user is authenticated, and their info is in g.user
#     return jsonify({"message": f"Welcome, {g.user.email}! This is protected data.", "user_id": g.user.id}), 200

if __name__ == '__main__':
    app.run(debug=True) # debug = True in development, set to False in production