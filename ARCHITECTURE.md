# EcoHome Chatbot - Technical Architecture

## 🏗️ System Architecture Overview

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Web Browser   │────▶│   Flask Server   │────▶│   Chatbot       │
│   (Frontend)    │     │   (Backend)      │     │   Engine        │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                │                           │
                                ▼                           ▼
                        ┌──────────────────┐     ┌─────────────────┐
                        │   Templates      │     │   Product Data  │
                        │   (HTML/CSS/JS)  │     │   (JSON)        │
                        └──────────────────┘     └─────────────────┘
```

## 🔧 Component Architecture

### **1. Frontend Layer**
- **Technology**: HTML5, CSS3, JavaScript (ES6+)
- **Responsibilities**:
  - User interface rendering
  - Real-time chat interface
  - AJAX communication with backend
  - Responsive design for mobile/desktop

### **2. Backend Layer**
- **Technology**: Python Flask
- **Components**:
  - **app.py**: Flask application with REST API endpoints
  - **chatbot.py**: Core chatbot logic and NLP processing
  - **data/products.json**: Product database

### **3. Chatbot Engine**
- **Intent Classifier**: Keyword-based pattern matching
- **Product Recommender**: Category and budget filtering
- **Response Formatter**: Rich text formatting with emojis

## 🧠 Chatbot Logic Flow

```mermaid
graph TD
    A[User Input] --> B[Intent Classification]
    B --> C{Intent Type}
    
    C -->|Greeting| D[Random Welcome Message]
    C -->|Category| E[Filter by Category]
    C -->|Price| F[Filter by Budget]
    C -->|Search| G[Keyword Search]
    C -->|General| H[Popular Products]
    
    D --> I[Format Response]
    E --> I
    F --> I
    G --> I
    H --> I
    
    I --> J[Send to User]
```

## 📊 Data Flow Architecture

### **1. Input Processing**
```python
# Step 1: User sends message
user_message = "I need eco-friendly kitchen utensils"

# Step 2: Intent classification
intent = classify_intent(user_message)  # Returns "kitchen"

# Step 3: Product retrieval
products = get_product_recommendations(category="kitchen")

# Step 4: Response formatting
response = format_product_info(products)
```

### **2. Product Data Pipeline**
```python
# Data source: data/products.json
{
  "products": [
    {
      "id": 1,
      "name": "Bamboo Kitchen Utensil Set",
      "category": "kitchen",
      "price": 24.99,
      "sustainability_score": 95,
      "eco_features": ["100% bamboo", "biodegradable"],
      "certifications": ["FSC Certified"]
    }
  ]
}
```

## 🔍 Intent Classification System

### **Keyword Matching Algorithm**
```python
def classify_intent(message: str) -> str:
    message = message.lower()
    
    # Priority-based keyword matching
    keywords = {
        "kitchen": ["kitchen", "cooking", "utensils", "food storage"],
        "bathroom": ["bathroom", "toothbrush", "personal care"],
        "cleaning": ["cleaning", "cloths", "wipes", "detergent"],
        "price": ["price", "cost", "cheap", "expensive", "budget"],
        "search": ["show", "find", "search", "looking for"]
    }
    
    for intent, patterns in keywords.items():
        if any(pattern in message for pattern in patterns):
            return intent
    
    return "general"
```

## 🎯 Response Generation System

### **1. Template-Based Responses**
- **Greetings**: Random selection from predefined messages
- **Categories**: Product recommendations with formatting
- **Budget**: Price-filtered products
- **Search**: Keyword-matched products

### **2. Dynamic Response Construction**
```python
def format_product_info(product):
    return f"""
    🌱 **{product['name']}** - ${product['price']}
    📊 Sustainability Score: {product['sustainability_score']}/100
    📝 {product['description']}
    ✅ Eco Features: {', '.join(product['eco_features'][:3])}
    🏆 Certifications: {', '.join(product['certifications'])}
    """
```

## 🚀 API Architecture

### **RESTful Endpoints**
```python
# Flask Routes
@app.route('/')                    # Homepage
@app.route('/chat', methods=['POST'])    # Chat endpoint
@app.route('/products', methods=['GET'])  # Product listing
@app.route('/product/<int:product_id>')  # Product details
```

### **Request/Response Cycle**
```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Flask
    participant Chatbot
    participant JSON
    
    User->>Browser: Type message
    Browser->>Flask: POST /chat
    Flask->>Chatbot: process_message()
    Chatbot->>JSON: load_products()
    JSON-->>Chatbot: product_data
    Chatbot-->>Flask: formatted_response
    Flask-->>Browser: JSON response
    Browser-->>User: Display response
```

## 🧪 Testing Architecture

### **1. Unit Testing**
- **Intent Classification**: Test keyword matching accuracy
- **Product Filtering**: Test category and budget filtering
- **Response Formatting**: Test output formatting

### **2. Integration Testing**
- **API Endpoints**: Test all REST endpoints
- **Data Loading**: Test JSON file loading
- **Error Handling**: Test edge cases

### **3. End-to-End Testing**
- **User Flow**: Complete conversation scenarios
- **Performance**: Response time testing
- **Scalability**: Load testing

## 🔧 Development Environment

### **Local Setup**
```bash
# Virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py
```

### **Production Environment**
```bash
# Environment variables
export FLASK_DEBUG=false
export PORT=5000

# Production server
gunicorn app:app -b 0.0.0.0:5000
```

## 📈 Performance Architecture

### **Optimization Strategies**
- **Caching**: Product data caching
- **Lazy Loading**: On-demand data loading
- **Compression**: Response compression
- **CDN**: Static asset serving

### **Monitoring**
- **Response Time**: < 100ms average
- **Error Rate**: < 1%
- **Uptime**: 99.9% availability

## 🔮 Scalability Architecture

### **Horizontal Scaling**
- **Load Balancer**: Distribute requests
- **Multiple Instances**: Run multiple Flask instances
- **Database**: Migrate to PostgreSQL for scale

### **Microservices Architecture**
```
┌─────────────────┐
│   API Gateway   │
├─────────────────┤
│   Chat Service  │
├─────────────────┤
│   Product Service│
├─────────────────┤
│   User Service  │
└─────────────────┘
```

## 🛡️ Security Architecture

### **Security Measures**
- **Input Validation**: Sanitize user input
- **Rate Limiting**: Prevent abuse
- **HTTPS**: Secure communication
- **CORS**: Cross-origin resource sharing

### **Data Protection**
- **No Personal Data**: Anonymous interactions
- **No Session Storage**: Stateless design
- **Read-Only Data**: No user data modification

## 📊 Analytics Architecture

### **User Analytics**
- **Query Patterns**: Most common intents
- **Product Preferences**: Popular categories
- **Engagement Metrics**: Session duration
- **Conversion Tracking**: Product clicks

### **Performance Metrics**
- **Response Time**: API latency
- **Error Rates**: Failed requests
- **Throughput**: Requests per second
- **Resource Usage**: CPU, memory, disk
