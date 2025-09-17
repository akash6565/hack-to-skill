# credibility_scorer.py
from google.cloud import language_v2
import numpy as np

class CredibilityScorer:
    def __init__(self):
        self.client = language_v2.LanguageServiceClient()
    
    def analyze_sentiment(self, text: str):
        """Analyze emotional manipulation patterns"""
        document = language_v2.Document(
            content=text,
            type_=language_v2.Document.Type.PLAIN_TEXT,
            language_code="en"
        )
        response = self.client.analyze_sentiment(request={'document': document})
        return {
            "sentiment": response.document_sentiment.score,
            "emotional_charge": abs(response.document_sentiment.score),
            "emotional_magnitude": response.document_sentiment.magnitude
        }
    
    def calculate_credibility_score(self, detector_output: dict):
        """Composite credibility scoring algorithm"""
        base_score = 100
        
        # Penalty factors
        penalties = {
            "false_verdict": -40,
            "misleading_verdict": -20,
            "high_emotional_charge": -15,
            "source_issues": -25,
            "image_manipulation": -30
        }
        
        # Apply verdict penalty
        if detector_output.get("verdict") == "false":
            base_score += penalties["false_verdict"]
        elif detector_output.get("verdict") == "misleading":
            base_score += penalties["misleading_verdict"]
        
        # Apply emotional penalty
        sentiment = self.analyze_sentiment(detector_output.get("content", ""))
        if sentiment["emotional_charge"] > 0.7:
            base_score += penalties["high_emotional_charge"]
        
        # Apply source penalty
        if "source_issues" in detector_output.get("key_issues", []):
            base_score += penalties["source_issues"]
        
        # Apply image penalty
        if detector_output.get("is_edited", False):
            base_score += penalties["image_manipulation"]
        
        # Ensure score within bounds
        return max(0, min(100, base_score))
    
    def generate_score_explanation(self, score: int, issues: list):
        """Create vernacular explanation of score"""
        ranges = {
            (80, 100): "Highly credible",
            (60, 79): "Moderately credible",
            (40, 59): "Questionable",
            (20, 39): "Likely misleading",
            (0, 19): "Highly suspicious"
        }
        
        for (low, high), label in ranges.items():
            if low <= score <= high:
                credibility_label = label
                break
        
        return f"""
        ## Credibility Assessment: {score}/100 ({credibility_label})
        
        **Key concerns:**
        {''.join(f'- {issue}\n' for issue in issues)}
        
        **Recommendation:** {'Verify with trusted sources' if score < 60 else 'Content appears reliable'}
        """
