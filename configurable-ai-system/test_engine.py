from ai_engine import analyze_customer_message

company_config = {
    "company_name": "DigitalPro Academy",
    "industry": "Online Courses",
    "business_goal": "Sell AI and data analysis courses",
    "products": "AI Basics, Data Analysis, Architecture Design"
}

customer_message = "Hi, I am a beginner and I want to learn AI. Do you have a suitable course?"

result = analyze_customer_message(company_config, customer_message)

print(result)