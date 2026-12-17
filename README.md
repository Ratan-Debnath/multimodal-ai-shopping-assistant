# 🛒 Multimodal AI Shopping Assistant

An AI-powered e-commerce shopping assistant that helps users discover, compare, and order products through natural language conversations and product image uploads.

Built with **Python, Streamlit, LangChain, Groq Vision Models, and SQLite**, this project combines conversational AI with multimodal image understanding to create an interactive shopping experience.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-AI-green.svg)](https://www.langchain.com/)
[![Groq](https://img.shields.io/badge/Groq-LLM%20%26%20Vision-orange.svg)](https://groq.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)](https://www.sqlite.org/)

## 🚀 Project Overview

The Multimodal AI Shopping Assistant allows customers to interact with an intelligent shopping agent using either text or product images.

Instead of manually searching through a product catalog, users can describe what they need or upload a product photograph. The AI assistant analyzes the request, searches the product database, retrieves customer ratings, and recommends relevant products.

The system also supports a checkout workflow that requires explicit customer confirmation before placing an order.

## ✨ Key Features

- **🖼️ Image-Based Product Discovery:** Upload a product image and use a Groq vision model to identify product characteristics and generate search keywords.
- **💬 Conversational Shopping:** Ask questions and search for products using natural language.
- **🔎 Intelligent Product Search:** Search the SQLite catalog by product name, category, and description.
- **💰 Price Filtering:** Find products within a specified maximum price.
- **🌱 Organic Product Filtering:** Filter products according to catalog-supported organic status.
- **⭐ Review and Rating Analysis:** Retrieve average product ratings and review counts.
- **🤖 AI Product Recommendations:** Use an LLM-powered agent to interpret requests and recommend relevant catalog products.
- **🛍️ Product Checkout:** Create an order using the selected product ID after explicit customer confirmation.
- **🗃️ SQLite Database:** Store product information, reviews, and order records.

## 🧠 System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Application]
    B --> C{Input Type}
    C -->|Text| D[LangChain Shopping Agent]
    C -->|Product Image| E[Groq Vision Model]
    E --> F[Product Description]
    F --> D
    D --> G[Product Search Tool]
    D --> H[Rating Tool]
    D --> I[Checkout Tool]
    G --> J[(SQLite Database)]
    H --> J
    I --> J
    J --> K[Product Results and Recommendations]
    K --> B
    B --> A
```

### How It Works

1. The user enters a shopping request or uploads a product image.
2. For image input, the vision model analyzes the image and produces a structured product description.
3. The shopping agent interprets the request and selects the appropriate tools.
4. The product search tool retrieves matching catalog records.
5. The rating tool retrieves product ratings and review information.
6. The assistant presents relevant products and recommendations.
7. If the customer explicitly confirms an order, the checkout tool records it in the database.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| LangChain | AI agent orchestration and tool calling |
| Groq API | Language model and vision inference |
| SQLite | Product, review, and order storage |
| Pydantic | Structured tool input validation |
| Pillow | Product image processing |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
multimodal-ai-shopping-assistant/
│
├── app.py                 # Streamlit user interface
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

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

Linux / macOS:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Your Groq API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get an API key from:

https://console.groq.com/keys

**Security:** Never commit your `.env` file or expose your API key publicly.

### 5. Initialize the Database

```bash
python setup_db.py
```

This creates the local SQLite database and initializes the sample product and review data.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to interact with the application.

## 📸 Application Screenshots

The repository includes screenshots in the `output/` directory.

### Application Interface

![Application Screenshot](output/1.png)

### Product Discovery and Results

![Product Discovery](output/2.png)

### Shopping Assistant Interaction

![Shopping Assistant](output/3.png)

### Additional Application Screens

![Application Screenshot](output/4.png)

![Application Screenshot](output/5.png)

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key used for Groq language and vision models |

## 🧪 Testing

The repository includes a vision testing script:

```bash
python test_vision.py
```

The model-checking utility is also included:

```bash
python autocheck_model.py
```

## 🎯 Project Objectives

This project demonstrates practical implementation of:

- Multimodal AI and image understanding
- LLM-powered autonomous tool selection
- Conversational AI application development
- Retrieval and filtering from structured product data
- AI-assisted product recommendation
- Database integration with an AI agent
- Building an interactive application using Streamlit

## 🔮 Future Improvements

- Add vector-based semantic product search.
- Implement personalized recommendations using customer behavior.
- Add product comparison functionality.
- Introduce persistent conversation history.
- Improve product image matching and retrieval.
- Add authentication and customer profiles.
- Integrate a production-ready e-commerce payment workflow.
- Deploy the application to a cloud platform.

## 👨‍💻 Author

**Ratan Debnath**

AI Engineer | Machine Learning | Generative AI | NLP

GitHub: [@Ratan-Debnath](https://github.com/Ratan-Debnath)

---

⭐ If you find this project interesting, consider giving the repository a star!
