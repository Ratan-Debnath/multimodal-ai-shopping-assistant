
import os
import json
import base64
import sqlite3

from pydantic import BaseModel, Field
from typing import Optional

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq

from reviews_api import get_product_rating


# ============================================================
# 1. CONFIGURATION
# ============================================================

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "store.db")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")


# Main language model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=API_KEY,
)

# Vision model
vision_llm = ChatGroq(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    temperature=0,
    api_key=API_KEY,
)


# ============================================================
# 2. DATABASE CONNECTION
# ============================================================

def get_db_connection():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(
            "store.db not found. Run python setup_db.py first."
        )

    return sqlite3.connect(DB_PATH)


# ============================================================
# 3. TOOL: SEARCH PRODUCTS
# ============================================================


class ProductSearchInput(BaseModel):
    query: str = Field(
        description="Product name or keyword to search for, such as honey"
    )

    max_price: Optional[float] = Field(
        default=None,
        description="Maximum product price. Use a number, or null if not specified."
    )

    is_organic: Optional[bool] = Field(
        default=None,
        description="True for organic products, false for non-organic products, or null if unspecified."
    )


@tool("search_product", args_schema=ProductSearchInput)
def search_product(
    query: str,
    max_price: Optional[float] = None,
    is_organic: Optional[bool] = None
) -> str:
    """Search the product database using a keyword, maximum price, and organic filter."""

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        sql = """
            SELECT id, name, category, price, description, is_organic
            FROM products
            WHERE (name LIKE ? OR category LIKE ? OR description LIKE ?)
        """

        params = [
            f"%{query}%",
            f"%{query}%",
            f"%{query}%"
        ]

        if max_price is not None:
            sql += " AND price <= ?"
            params.append(max_price)

        if is_organic is not None:
            sql += " AND is_organic = ?"
            params.append(1 if is_organic else 0)

        rows = conn.execute(sql, params).fetchall()

        return json.dumps(
            [dict(row) for row in rows],
            indent=2
        )

    finally:
        conn.close()


# ============================================================
# 4. TOOL: GET PRODUCT RATINGS
# ============================================================

@tool("get_rating")
def get_rating(product_id: int) -> str:
    """
    Get average customer rating and review count
    for a product using its database ID.
    """

    try:
        rating = get_product_rating(product_id)

        return json.dumps(rating)

    except Exception as error:
        return json.dumps({
            "product_id": product_id,
            "error": str(error),
        })


# ============================================================
# 5. TOOL: CHECKOUT
# ============================================================

@tool("checkout")
def checkout(product_id: int) -> str:
    """
    Place an order for a product by its exact product ID.

    Only use this tool after explicit customer confirmation.
    """

    try:
        with get_db_connection() as conn:

            cursor = conn.execute(
                """
                SELECT name, price
                FROM products
                WHERE id = ?
                """,
                (product_id,),
            )

            product = cursor.fetchone()

            if not product:
                return f"Product ID {product_id} was not found."

            name, price = product

            cursor = conn.execute(
                """
                INSERT INTO orders (
                    product_id,
                    product_name,
                    price
                )
                VALUES (?, ?, ?)
                """,
                (product_id, name, price),
            )

            order_id = cursor.lastrowid

        return (
            f"Order confirmed!\n"
            f"Order ID: {order_id}\n"
            f"Product: {name}\n"
            f"Product ID: {product_id}\n"
            f"Price: ${price:.2f}"
        )

    except Exception as error:
        return f"Checkout failed: {error}"


# ============================================================
# 6. TOOL: PRODUCT IMAGE ANALYSIS
# ============================================================



import os
import base64
from io import BytesIO

from dotenv import load_dotenv
from groq import Groq
from PIL import Image

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from your .env file")

vision_client = Groq(api_key=GROQ_API_KEY)


def describe_product_image(image_path: str) -> str:
    """
    Analyze a product image using Groq's vision model.
    Returns a text description for catalog searching.
    """

    try:
        # Load and normalize the image
        with Image.open(image_path) as img:
            img = img.convert("RGB")
            img.thumbnail((1600, 1600))

            buffer = BytesIO()
            img.save(buffer, format="JPEG", quality=85)
            image_bytes = buffer.getvalue()

        # Encode normalized JPEG
        base64_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        image_url = (
            f"data:image/jpeg;base64,{base64_image}"
        )

        # Call Groq vision model directly
        completion = vision_client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": """
                            Analyze this product photograph for an
                            e-commerce shopping assistant.

                            Identify:
                            1. Product type
                            2. Product name, if readable
                            3. Brand, if visible
                            4. Category
                            5. Label text that can be read
                            6. Organic status, only if explicitly
                               indicated on the packaging
                            7. Packaging type, color and appearance
                            8. Search keywords for finding similar
                               products in a store catalog.

                            Do not invent brand names or label details.
                            Clearly mark information that is uncertain.

                            Return a concise, structured description.
                            """
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image_url
                            }
                        }
                    ]
                }
            ],
            temperature=0.2,
            max_completion_tokens=1024
        )

        description = completion.choices[0].message.content

        if not description or not description.strip():
            raise RuntimeError(
                "Vision model returned an empty response."
            )

        return description

    except Exception as e:
        # Preserve the original error for debugging
        raise RuntimeError(
            f"Product image analysis failed: {type(e).__name__}: {e}"
        ) from e



# ============================================================
# 7. AGENT SYSTEM PROMPT
# ============================================================

SYSTEM_PROMPT = """
You are an intelligent AI Shopping Assistant.

You help customers discover products, compare ratings,
analyze product images and place orders.

AVAILABLE TOOLS:

- search_product
- get_rating
- checkout
- describe_product_image

Always use the exact tool names.

========================================
PRODUCT SEARCH
========================================

1. Identify the product keyword.
2. Extract maximum price if provided.
3. Extract organic preference if provided.
4. Call search_product.
5. Call get_rating for each returned candidate.
6. Apply the minimum rating filter.
7. Show qualifying products.

Format:

1. Organic Raw Honey (ID: 1)
   Price: $14.99
   Rating: 4.63/5 (4 reviews)
   Organic: Yes

Always use actual database values.

Do not invent product information.

If no products qualify, explain that clearly.

========================================
IMAGE SEARCH
========================================

When an image path is provided:

1. Call describe_product_image.
2. Extract search_query and is_organic.
3. Call search_product.
4. Retrieve product ratings.
5. Present matching products.

Do not assume an image is organic unless certification
is visibly established.

========================================
ORDERING
========================================

Never order without explicit customer confirmation.

1. Identify the selected product from conversation history.
2. Obtain its exact product ID.
3. If ambiguous, ask the customer.
4. Call checkout only after explicit confirmation.
5. Display the actual checkout response.

Never guess product IDs.

========================================
GENERAL RULES
========================================

Be helpful and concise.

Always use real database information.

Never fabricate ratings, prices or orders.

Do not call checkout during product browsing.
"""


# ============================================================
# 8. CREATE LANGCHAIN AGENT
# ============================================================

tools = [
    search_product,
    get_rating,
    checkout,
    #describe_product_image,
]

print("\nRegistered tools:")

for item in tools:
    print(f"- {item.name}")


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
)


# ============================================================
# 9. LOCAL TEST
# ============================================================

if __name__ == "__main__":

    print("\nTesting Shopping Agent...\n")

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": (
                    "Find organic honey under $20 "
                    "with a rating of at least 4.5."
                ),
            }
        ]
    })

    print("\nASSISTANT RESPONSE:\n")

    print(result["messages"][-1].content)
