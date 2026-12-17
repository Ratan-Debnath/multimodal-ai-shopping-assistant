# 🛒 Multimodal AI Shopping Assistant

An AI-powered e-commerce shopping assistant that enables customers to discover products, receive recommendations, check ratings, and place orders through natural language conversations and product image uploads.

Built using **Python, Streamlit, LangChain, Groq AI, and SQLite**, this project combines conversational AI, multimodal image understanding, intelligent product discovery, and customer order processing into an interactive shopping experience.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![LangChain](https://img.shields.io/badge/LangChain-AI%20Agent-green)
![Groq](https://img.shields.io/badge/Groq-AI%20Inference-orange)
![SQLite](https://img.shields.io/badge/SQLite-Database-lightgrey)

---

## 🚀 Project Overview

The Multimodal AI Shopping Assistant provides an intelligent shopping experience where customers can interact with an AI assistant using text or product images.

Customers can describe the products they are looking for, upload product images, explore available products, compare prices, check customer ratings, and request to purchase products through natural language conversations.

The AI shopping agent understands customer requests and uses specialized tools to search the product catalog, retrieve product reviews, and process customer orders.

Once a customer selects a product and explicitly confirms the purchase, the checkout functionality records the order in the SQLite database.

The goal is to make online shopping more conversational, intelligent, and convenient.

## ✨ Key Features

### 1. Multimodal Product Discovery
- Upload product images to identify and describe products.
- Use a Groq vision model to analyze uploaded images.
- Convert image descriptions into product search requests.

### 2. Conversational AI Shopping
- Interact with the shopping assistant using natural language.
- Ask questions about available products.
- Search for products based on names, categories, and descriptions.
- Receive AI-generated product recommendations.

### 3. Intelligent Product Search
- Search products from the SQLite catalog.
- Retrieve product information and descriptions.
- Filter products based on maximum price.
- Identify organic products using available catalog information.

### 4. Product Ratings and Reviews
- Retrieve customer ratings for products.
- Calculate average product ratings.
- Access review counts and customer feedback.
- Use rating information to support product selection.

### 5. Customer Order Placement
- Customers can request to purchase products through natural language conversations.
- The AI assistant helps identify the product the customer wants to order.
- Customers can confirm their selected product before checkout.
- The checkout tool processes the confirmed purchase request.
- Order information is saved in the SQLite database.

### 6. Order Recording
- Store confirmed customer orders.
- Record product ID, product name, price, and order date.
- Maintain order records in the local database.

### 7. Interactive Web Interface
- Built with Streamlit.
- Supports text-based conversations and image uploads.
- Provides an interactive shopping assistant experience.

---

## 🧠 System Architecture

```mermaid
flowchart TD
    A[Customer] --> B[Streamlit Application]
    B --> C{Customer Input}
    C -->|Text Request| D[LangChain Shopping Agent]
    C -->|Product Image| E[Groq Vision Model]
    E --> F[Product Description]
    F --> D

    D --> G[Product Search Tool]
    D --> H[Product Rating Tool]
    D --> I[Checkout Tool]

    G --> J[(SQLite Database)]
    H --> J

    I --> K{Customer Confirmation}
    K -->|Confirmed| L[Create Customer Order]
    K -->|Not Confirmed| M[Continue Conversation]

    L --> N[(Orders Table)]
    N --> O[Order Confirmation]
    O --> B

    G --> P[Product Recommendations]
    H --> P
    P --> B
```

## 🔄 How It Works

The application follows this workflow:

1. **Customer Interaction:** The customer opens the Streamlit application and starts a conversation with the shopping assistant.
2. **Input Processing:** The customer either describes a product using text or uploads a product image.
3. **Image Understanding:** For image-based requests, the Groq vision model analyzes the image and generates a product description.
4. **AI Agent Processing:** The LangChain-powered shopping agent interprets the customer's request and selects the appropriate tools.
5. **Product Search:** The product search tool retrieves matching products from the SQLite database.
6. **Rating Retrieval:** The rating tool retrieves product ratings and review information.
7. **Product Recommendation:** The assistant presents relevant product information and recommendations.
8. **Customer Purchase Request:** The customer tells the assistant which product they want to purchase.
9. **Product Selection:** The assistant identifies the selected product and its available information.
10. **Customer Confirmation:** The customer explicitly confirms the purchase before checkout.
11. **Order Placement:** The checkout tool processes the confirmed order request.
12. **Order Recording:** The order details are stored in the SQLite database.
13. **Order Confirmation:** The assistant informs the customer about the order submission.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| LangChain | AI agent orchestration and tool calling |
| Groq API | Language model and vision inference |
| SQLite | Product, review, and order database |
| Pydantic | Structured input validation |
| Pillow | Image processing |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
multimodal-ai-shopping-assistant/
│
├── app.py                 # Streamlit application
├── shopping_agent.py     # AI shopping agent and vision processing
├── reviews_api.py        # Product rating and review functions
├── setup_db.py           # SQLite database initialization
├── test_vision.py        # Vision model testing
├── autocheck_model.py    # Model checking utility
│
├── resources/
│   ├── elephant.png
│   ├── honey.png
│   └── oats.png
│
├── output/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   └── 5.png
│
├── honey.png
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ratan-Debnath/multimodal-ai-shopping-assistant.git

cd multimodal-ai-shopping-assistant
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:

https://console.groq.com/keys

**Important:** Never upload your actual API key or `.env` file to GitHub.

### 5. Initialize the Database

```bash
python setup_db.py
```

This initializes the SQLite database with sample product and review information.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to start using the shopping assistant.

---

## 📸 Application Screenshots

The following screenshots are included in the repository's `output/` directory.

### Application Interface

![Application Interface](output/1.png)

### Product Discovery

![Product Discovery](output/2.png)

### AI Shopping Conversation

![AI Shopping Conversation](output/3.png)

### Product Recommendations

![Product Recommendations](output/4.png)

### Additional Application View

![Application Screenshot](output/5.png)

---

## 🗄️ Database Structure

The project uses SQLite to manage product information, customer reviews, and order records.

### Products Table

Stores product information, including:
- Product ID
- Product name
- Category
- Price
- Description
- Organic status

### Reviews Table

Stores customer feedback, including:
- Review ID
- Product ID
- Rating
- Reviewer name
- Review text

### Orders Table

Stores customer purchase records, including:
- Order ID
- Product ID
- Product name
- Price
- Order date

---

## 🧪 Testing

The repository includes scripts for testing and checking model functionality.

**Vision model testing:**

```bash
python test_vision.py
```

**Model checking:**

```bash
python autocheck_model.py
```

---

## 🎯 Project Objectives and Learning Outcomes

This project demonstrates practical implementation of:

- Multimodal AI and image understanding.
- Large Language Model (LLM) integration.
- AI agent development with LangChain.
- Tool calling and function orchestration.
- Natural language product search.
- AI-powered product recommendation.
- Customer review and rating retrieval.
- Natural language customer purchase requests.
- Customer-confirmed order placement.
- Automated order recording using SQLite.
- Building interactive AI applications with Streamlit.

## 🔮 Future Improvements

- Semantic product search using vector databases.
- Personalized product recommendations.
- Advanced product comparison.
- Customer authentication and profile management.
- Persistent conversation history.
- Order history and order tracking.
- Shopping cart functionality.
- Payment gateway integration.
- Cloud deployment and production optimization.

---

## 👨‍💻 Author

**Ratan Debnath**

AI Engineer | Machine Learning | Generative AI | NLP

- GitHub: [Ratan-Debnath](https://github.com/Ratan-Debnath)
- Project Repository: [Multimodal AI Shopping Assistant](https://github.com/Ratan-Debnath/multimodal-ai-shopping-assistant)

---

⭐ If you find this project interesting, please consider giving the repository a star!
