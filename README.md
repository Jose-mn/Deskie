# Study Buddy AI 🤖

A complete AI-powered study companion web application built with Flask and modern web technologies.

## Features

- **User Authentication**: Secure signup/login with JWT tokens
- **AI Chat Interface**: Interactive chat with OpenAI's GPT-4o-mini model
- **Payment Integration**: IntaSend payment processing for premium features
- **Responsive Design**: Modern, mobile-friendly UI
- **Secure Database**: MySQL database with password hashing
- **Admin Panel**: View registered users and transactions

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Flask (Python)
- **Authentication**: JWT (JSON Web Tokens)
- **Database**: MySQL
- **AI**: OpenAI API (GPT-4o-mini)
- **Payments**: IntaSend integration

## Project Structure

```
study_buddy_ai/
├── backend/
│   ├── app.py          # Main Flask application
│   ├── auth.py         # Authentication routes
│   ├── ai.py           # AI chat functionality
│   ├── payments.py     # Payment processing
│   └── database.py     # Database operations
├── frontend/
│   ├── index.html      # Landing page
│   ├── login.html      # Login page
│   ├── signup.html     # Registration page
│   ├── chat.html       # AI chat interface
│   ├── payments.html   # Payment page
│   ├── styles.css      # Styling
│   └── script.js       # JavaScript functionality
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd study_buddy_ai
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. MySQL Database Setup

#### Option A: Using MySQL Workbench (Recommended)
1. Open MySQL Workbench
2. Create a new database called `study_buddy_ai`:
   ```sql
   CREATE DATABASE study_buddy_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
3. Note your MySQL connection details (host, username, password)

#### Option B: Using Command Line
```bash
# Connect to MySQL
mysql -u root -p

# Create database
CREATE DATABASE study_buddy_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Exit MySQL
EXIT;
```

### 4. Environment Variables (Optional)

Create a `.env` file in the project root with the following variables:

```env
# MySQL Database Configuration
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DATABASE=study_buddy_ai

# OpenAI API Key (optional - app works without it)
OPENAI_API_KEY=your_openai_api_key_here

# JWT Secret Key (change in production)
JWT_SECRET_KEY=your-secret-key-change-in-production

# IntaSend API Keys (optional - for real payments)
INTASEND_PUBLIC_KEY=your_intasend_public_key
INTASEND_SECRET_KEY=your_intasend_secret_key
```

**Note**: The application will work with default MySQL settings:
- **MySQL**: Uses `localhost`, `root` user, no password, `study_buddy_ai` database by default
- **OpenAI**: Without `OPENAI_API_KEY`, AI responses will be mock responses
- **IntaSend**: Without IntaSend keys, payment links will be demo links

### 5. Run the Application

```bash
python backend/app.py
```

The server will start on `http://localhost:5000`

### 6. Access the Application

Open your browser and navigate to:
- **Main App**: http://localhost:5000
- **API Health Check**: http://localhost:5000/api/health

## Usage

### 1. Create an Account
- Visit the signup page
- Enter username, email, and password
- Click "Create Account"

### 2. Login
- Use your credentials to login
- You'll be redirected to the chat interface

### 3. Chat with AI
- Type your study questions in the chat interface
- Get instant AI-powered responses
- Continue the conversation naturally

### 4. Upgrade (Optional)
- Visit the payments page
- Choose a subscription plan
- Complete payment through IntaSend

## Admin Panel

### View Registered Users
- **URL**: http://localhost:5000/api/admin/users
- **Description**: View all registered users with their details
- **Response**: JSON with user list and total count

### View Transactions
- **URL**: http://localhost:5000/api/admin/transactions
- **Description**: View all payment transactions
- **Response**: JSON with transaction list and total count

## API Endpoints

### Authentication
- `POST /api/auth/signup` - Create new user account
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile (requires JWT)

### AI Chat
- `POST /api/ai/chat` - Send message to AI (requires JWT)
- `GET /api/ai/health` - Check AI service status

### Payments
- `POST /api/payments/pay` - Create payment link (requires JWT)
- `POST /api/payments/payment_callback` - Handle payment webhook
- `GET /api/payments/payment_status/<id>` - Get payment status (requires JWT)

### Admin
- `GET /api/admin/users` - View all users
- `GET /api/admin/transactions` - View all transactions

## Database Schema

### Users Table
- `id` - Primary key
- `username` - Unique username
- `email` - Unique email address
- `password_hash` - Hashed password
- `created_at` - Account creation timestamp

### Transactions Table
- `id` - Primary key
- `user_id` - Foreign key to users table
- `transaction_id` - Unique transaction identifier
- `amount` - Payment amount
- `currency` - Payment currency
- `status` - Payment status (pending/completed/failed)
- `created_at` - Transaction timestamp

## Security Features

- **Password Hashing**: Uses Werkzeug's secure password hashing
- **JWT Authentication**: Secure token-based authentication
- **CORS Protection**: Configured for secure cross-origin requests
- **Input Validation**: Server-side validation for all inputs
- **SQL Injection Protection**: Uses parameterized queries

## Development Notes

### Mock Responses
When no OpenAI API key is provided, the AI will return mock responses like:
```
"This is a sample AI answer for: '[your question]'. To get real AI responses, please set the OPENAI_API_KEY environment variable."
```

### Payment Integration
The payment system is set up for IntaSend integration. In production:
1. Replace mock checkout URLs with real IntaSend API calls
2. Implement proper webhook handling
3. Add payment status tracking

### Database
The MySQL database tables will be created automatically when you first run the application. Make sure:
1. MySQL server is running
2. Database `study_buddy_ai` exists
3. MySQL credentials are correct (or use defaults)

## Troubleshooting

### Common Issues

1. **Port 5000 already in use**
   - Change the port in `backend/app.py`
   - Update the API_BASE_URL in `frontend/script.js`

2. **CORS errors**
   - Ensure the Flask-CORS configuration matches your frontend URL
   - Check that you're accessing the app from the correct URL

3. **Database errors**
   - Ensure MySQL server is running
   - Check MySQL credentials in environment variables
   - Verify database `study_buddy_ai` exists
   - Check MySQL connection from MySQL Workbench

4. **AI not responding**
   - Check if OPENAI_API_KEY is set correctly
   - Verify your OpenAI API key has sufficient credits
   - Check the console for error messages

## Production Deployment

For production deployment:

1. **Change JWT Secret**: Use a strong, random secret key
2. **Use Production Database**: Configure MySQL with proper credentials and security
3. **Enable HTTPS**: Use SSL certificates
4. **Environment Variables**: Set all required environment variables
5. **Error Handling**: Implement proper logging and error handling
6. **Rate Limiting**: Add rate limiting for API endpoints

## License

This project is for educational and demonstration purposes.

## Support

For issues or questions, please check the troubleshooting section or create an issue in the repository.
