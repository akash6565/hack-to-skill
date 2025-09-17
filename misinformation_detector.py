from vertexai.generative_models import GenerativeModel
from google.cloud import vision, language_v2
import re

class MisinformationDetector:
    def __init__(self, project_id="lunar-landing-400004", location="us-central1"):
        # Use currently available models
        self.text_model = GenerativeModel("gemini-2.0-flash-001")  # Updated model
        self.vision_client = vision.ImageAnnotatorClient()
        self.language_client = language_v2.LanguageServiceClient()
        self.project_id = project_id
        self.location = location

    def analyze_text(self, content: str):
        """Analyze text content for misinformation indicators"""
        fact_check_prompt = f"""
        Analyze this content for misinformation indicators specific to Indian context:
        {content}
        
        Consider:
        1. Logical fallacies and emotional manipulation cues
        2. Source credibility and fact-checking
        3. Political/religious bias markers
        4. Common Indian misinformation patterns (WhatsApp forwards, health scams)
        5. Cultural context relevance
        
        Output JSON format: {{
            "verdict": "true/misleading/false", 
            "confidence": 0-100, 
            "key_issues": [list],
            "manipulation_techniques": [list],
            "recommended_sources": [list]
        }}
        """
        response = self.text_model.generate_content(fact_check_prompt)
        return self._parse_gemini_response(response.text)
    
    def analyze_image(self, image_path: str):
        """Analyze image for manipulation indicators"""
        with open(image_path, "rb") as image_file:
            content = image_file.read()
        image = vision.Image(content=content)
        
        # Use Vision API for image analysis
        vision_response = self.vision_client.image_properties(image=image)
        
        # Contextual analysis with Gemini
        gemini_prompt = f"""
        Analyze this image for misinformation indicators in Indian context.
        Check for:
        1. EXIF inconsistencies (location mismatches in India)
        2. Deepfake/edited indicators
        3. Contextual mismatch with common Indian events
        4. Sensationalist elements targeting Indian audiences
        
        Output JSON: {{
            "is_edited": bool, 
            "manipulation_indicators": [list],
            "confidence": 0-100,
            "cultural_context": str
        }}
        """
        response = self.text_model.generate_content(gemini_prompt)
        return self._parse_gemini_response(response.text)
    
    def _parse_gemini_response(self, text: str):
        """Extract JSON from Gemini response"""
        try:
            json_match = re.search(r"\{.*\}", text, re.DOTALL)
            return eval(json_match.group(0)) if json_match else {"error": "Invalid response"}
        except:
            return {"error": f"Could not parse: {text}"}