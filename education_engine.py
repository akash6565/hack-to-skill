from vertexai.generative_models import GenerativeModel
import random

class EducationEngine:
    def __init__(self):
        # Use Gemini models instead of Gemma which may not be available
        self.gemini = GenerativeModel("gemini-2.0-flash-001")
    
    def generate_interactive_lesson(self, issue: str):
        """Create vernacular educational content using Gemini"""
        prompt = f"""
        Create 3-minute interactive lesson about '{issue}' misinformation technique:
        - Explain in Hinglish (Hindi+English)
        - Use Indian cultural references
        - Include one real example from Indian social media
        - Add 2 critical thinking questions
        - Format: Markdown with emojis
        """
        response = self.gemini.generate_content(prompt)
        return response.text
    
    def generate_case_study(self, topic: str):
        """Create regional case study"""
        prompt = f"""
        Create Indian misinformation case study about: {topic}
        Include:
        1. Actual event summary with location and date
        2. How misinformation spread (platforms used)
        3. Real consequences in Indian context
        4. How it was debunked
        5. Cultural insights
        
        Format: Detailed story with data points
        """
        response = self.gemini.generate_content(prompt)
        return response.text
    
    def generate_quiz(self, difficulty="medium"):
        """Generate gamified quiz"""
        topics = [
            "Deepfakes", "WhatsApp forwards", 
            "Political propaganda", "Health scams",
            "Financial frauds"
        ]
        prompt = f"""
        Create 5-question quiz about {random.choice(topics)}:
        - Difficulty: {difficulty}
        - Focus on Indian context
        - Multiple choice with explanations
        - Include one image analysis question
        
        Format: JSON {{"questions": [{{"question": text, "options": [str], "answer": index, "explanation": text}}]}}
        """
        response = self.gemini.generate_content(prompt)
        return self._parse_json(response.text)
    
    def _parse_json(self, text: str):
        """Extract JSON from text response"""
        try:
            start = text.find('{')
            end = text.rfind('}') + 1
            return eval(text[start:end])
        except:
            return {"questions": []}  # Fallback empty quiz