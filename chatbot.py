import json
import random
import re
from typing import Dict, List, Any

class EcoChatbot:
    def __init__(self):
        self.load_products()
        self.load_intents()
        
    def load_products(self):
        with open('data/products.json', 'r') as f:
            self.products = json.load(f)['products']
    
    def load_intents(self):
        self.intents = {
            "greeting": {
                "patterns": ["hello", "hi", "hey", "good morning", "good afternoon"],
                "responses": [
                    "Hello! I'm your EcoHome Assistant 🌱 How can I help you find sustainable products today?",
                    "Hi there! Welcome to EcoHome. Ready to explore eco-friendly living?",
                    "Hey! Great to see you interested in sustainable home goods. What can I help you with?"
                ]
            },
            "product_search": {
                "patterns": ["show me", "looking for", "want to buy", "need", "search for", "find"],
                "responses": ["I'll help you find the perfect eco-friendly product!"]
            },
            "kitchen": {
                "patterns": ["kitchen", "cooking", "utensils", "food storage"],
                "responses": ["I have some great sustainable kitchen products!"]
            },
            "bathroom": {
                "patterns": ["bathroom", "toothbrush", "personal care"],
                "responses": ["Check out these eco-friendly bathroom essentials!"]
            },
            "cleaning": {
                "patterns": ["cleaning", "cloths", "wipes", "detergent"],
                "responses": ["Here are some sustainable cleaning solutions!"]
            },
            "storage": {
                "patterns": ["storage", "jars", "containers", "organization"],
                "responses": ["Here are some eco-friendly storage solutions!"]
            },
            "lighting": {
                "patterns": ["lighting", "lights", "lamp", "solar", "led"],
                "responses": ["Check out these energy-efficient lighting options!"]
            },
            "drinkware": {
                "patterns": ["water bottle", "drinkware", "bottle", "cup", "mug"],
                "responses": ["Here are sustainable drinkware options!"]
            },
            "sustainability": {
                "patterns": ["eco-friendly", "sustainable", "green", "environmental", "biodegradable"],
                "responses": ["Great choice! Sustainability is at the heart of everything we offer."]
            },
            "price": {
                "patterns": ["price", "cost", "cheap", "expensive", "budget"],
                "responses": ["Let me find products that fit your budget while maintaining our eco standards!"]
            },
            "thank_you": {
                "patterns": ["thank you", "thanks", "appreciate"],
                "responses": ["You're welcome! Every eco-friendly choice makes a difference 🌱"]
            },
            "goodbye": {
                "patterns": ["bye", "goodbye", "see you", "exit"],
                "responses": ["Thanks for choosing sustainable living! See you soon 🌿"]
            }
        }
    
    def classify_intent(self, message: str) -> str:
        """Classify user intent based on keywords"""
        message = message.lower()
        
        for intent, data in self.intents.items():
            for pattern in data['patterns']:
                if pattern in message:
                    return intent
        return "general"
    
    def search_products(self, query: str) -> List[Dict[str, Any]]:
        """Search products based on query"""
        query = query.lower()
        results = []
        
        for product in self.products:
            # Search in name, description, and category
            if (query in product['name'].lower() or 
                query in product['description'].lower() or 
                query in product['category'].lower() or
                any(query in feature.lower() for feature in product['eco_features'])):
                results.append(product)
        
        return results
    
    def get_product_recommendations(self, category: str = None, budget: float = None) -> List[Dict[str, Any]]:
        """Get product recommendations"""
        recommendations = self.products
        
        if category:
            recommendations = [p for p in recommendations if p['category'] == category]
        
        if budget:
            recommendations = [p for p in recommendations if p['price'] <= budget]
        
        # Sort by sustainability score
        recommendations.sort(key=lambda x: x['sustainability_score'], reverse=True)
        
        return recommendations[:5]  # Return top 5
    
    def format_product_info(self, product: Dict[str, Any]) -> str:
        """Format product information for display"""
        info = f"🌱 **{product['name']}** - ${product['price']}\n"
        info += f"📊 Sustainability Score: {product['sustainability_score']}/100\n"
        info += f"📝 {product['description']}\n"
        info += f"✅ Eco Features: {', '.join(product['eco_features'][:3])}\n"
        info += f"🏆 Certifications: {', '.join(product['certifications'])}"
        return info
    
    def get_response(self, message: str) -> str:
        """Generate response based on user message"""
        intent = self.classify_intent(message)
        
        # Handle specific intents
        if intent == "greeting":
            return random.choice(self.intents["greeting"]["responses"])
        
        elif intent == "kitchen":
            products = self.get_product_recommendations(category="kitchen")
            response = "Here are some sustainable kitchen products:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif intent == "bathroom":
            products = self.get_product_recommendations(category="bathroom")
            response = "Check out these eco-friendly bathroom essentials:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif intent == "cleaning":
            products = self.get_product_recommendations(category="cleaning")
            response = "Here are sustainable cleaning solutions:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif intent == "storage":
            products = self.get_product_recommendations(category="storage")
            response = "Here are eco-friendly storage solutions:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif intent == "lighting":
            products = self.get_product_recommendations(category="lighting")
            response = "Check out these energy-efficient lighting options:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif intent == "drinkware":
            products = self.get_product_recommendations(category="drinkware")
            response = "Here are sustainable drinkware options:\n\n"
            for product in products[:3]:
                response += self.format_product_info(product) + "\n\n"
            return response
        
        elif any(word in message.lower() for word in ["price", "cost", "cheap", "expensive"]):
            # Extract budget from message
            numbers = re.findall(r'\d+\.?\d*', message)
            if numbers:
                budget = float(numbers[0])
                products = self.get_product_recommendations(budget=budget)
                response = f"Here are eco-friendly products under ${budget}:\n\n"
                for product in products:
                    response += self.format_product_info(product) + "\n\n"
                return response
        
        elif any(word in message.lower() for word in ["show", "search", "find"]):
            # Search products
            search_results = self.search_products(message)
            if search_results:
                response = f"Found {len(search_results)} eco-friendly products:\n\n"
                for product in search_results[:3]:
                    response += self.format_product_info(product) + "\n\n"
                return response
            else:
                return "I couldn't find any products matching your search. Let me suggest some popular eco-friendly items:\n\n" + \
                       self.format_product_info(self.products[0]) + "\n\n" + \
                       self.format_product_info(self.products[1])
        
        elif intent in ["thank_you", "goodbye"]:
            return random.choice(self.intents[intent]["responses"])
        
        else:
            # General response with popular products
            response = "I'm here to help you find sustainable home goods! Here are some popular eco-friendly products:\n\n"
            for product in self.products[:3]:
                response += self.format_product_info(product) + "\n\n"
            response += "\nWhat type of eco-friendly products are you looking for? You can ask about kitchen items, bathroom essentials, cleaning supplies, storage solutions, lighting, drinkware, or search for specific items!"
            return response
