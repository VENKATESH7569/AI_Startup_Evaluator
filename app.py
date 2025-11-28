from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
import os
from datetime import datetime
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

app = Flask(__name__, static_folder='static')
CORS(app)

class StartupPredictor:
    """Simplified ML-based Startup Success Predictor"""
    
    def __init__(self):
        self.model = None
        self.scaler = StandardScaler()
        self.is_trained = False
        self._train()
    
    def _train(self):
        """Train model from dataset"""
        try:
            if not os.path.exists('startup_success_dataset.csv'):
                print("⚠️ Dataset not found. Using basic prediction.")
                return
            
            df = pd.read_csv(r"C:\Users\venka\Downloads\Mini_Project\startup-success-predictor\startup_success_dataset.csv")
            print(f"✅ Dataset loaded: {len(df)} samples")
            
            df['age_months'] = (datetime.now().year - df['year']) * 12 + (datetime.now().month - df['month'])
            
            features = ['funding_rounds', 'funding_total_usd', 'number_of_members', 
                       'number_of_founders', 'number_of_invested_VCs', 'age_months']
            
            X = df[features]
            y = df['success']
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            self.model = RandomForestClassifier(n_estimators=100, random_state=42)
            self.model.fit(X_train_scaled, y_train)
            
            accuracy = self.model.score(X_test_scaled, y_test)
            print(f"✅ Model trained! Accuracy: {accuracy * 100:.1f}%")
            self.is_trained = True
            
        except Exception as e:
            print(f"⚠️ Training failed: {e}")
            self.is_trained = False
    
    def predict(self, input_string):
        """Make prediction from input string"""
        values = [float(x) for x in input_string.split(',')]
        
        data = {
            'funding_rounds': int(values[1]),
            'total_funding': values[2],
            'team_size': int(values[3]),
            'founders': int(values[4]),
            'vc_count': int(values[31]),
            'year': int(values[33]),
            'month': int(values[34]),
            'day': int(values[35])
        }
        
        data['age_months'] = (datetime.now().year - data['year']) * 12 + (datetime.now().month - data['month'])
        
        if self.is_trained:
            features = [[data['funding_rounds'], data['total_funding'], data['team_size'],
                        data['founders'], data['vc_count'], data['age_months']]]
            features_scaled = self.scaler.transform(features)
            probability = self.model.predict_proba(features_scaled)[0][1] * 100
        else:
            probability = self._simple_score(data)
        
        return self._format_result(data, probability)
    
    def _simple_score(self, data):
        """Simple scoring when ML not available"""
        score = 50
        
        if data['team_size'] >= 10: score += 10
        if 2 <= data['founders'] <= 4: score += 10
        if data['funding_rounds'] >= 2: score += 10
        if data['vc_count'] > 0: score += 15
        if data['total_funding'] >= 1000000: score += 10
        
        return min(95, max(5, score))
    
    def _format_result(self, data, probability):
        """Format prediction result"""
        prob = round(probability, 1)
        
        # Classification
        if prob >= 70:
            prediction = "High Success Potential"
            risk = "Low Risk"
            recommendation = "Strong investment opportunity based on ML analysis."
        elif prob >= 50:
            prediction = "Moderate Success Potential"
            risk = "Medium Risk"
            recommendation = "Promising startup with room for improvement."
        elif prob >= 30:
            prediction = "Low Success Potential"
            risk = "High Risk"
            recommendation = "Significant challenges ahead."
        else:
            prediction = "Very Low Success Potential"
            risk = "Very High Risk"
            recommendation = "Not recommended at this stage."
        
        # Key factors
        factors = []
        if data['team_size'] >= 10: factors.append("Strong team size")
        if 2 <= data['founders'] <= 4: factors.append("Optimal founder count")
        if data['funding_rounds'] >= 2: factors.append("Good funding progression")
        if data['vc_count'] > 0: factors.append("VC backing secured")
        if not factors: factors.append("Early stage startup")
        
        # Insights
        insights = []
        if data['team_size'] < 5: insights.append("Consider expanding team")
        if data['vc_count'] == 0: insights.append("Seek VC backing for growth")
        if data['funding_rounds'] == 0: insights.append("Initial funding needed")
        if not insights: insights.append("Continue monitoring metrics")
        
        # Generate report
        report = f"""
═══════════════════════════════════════════════════════════════════
              STARTUP SUCCESS ANALYSIS REPORT
═══════════════════════════════════════════════════════════════════

Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
Model: {'ML-Trained Random Forest' if self.is_trained else 'Rule-Based'}

═══════════════════════════════════════════════════════════════════
                    EXECUTIVE SUMMARY
═══════════════════════════════════════════════════════════════════

SUCCESS PROBABILITY: {prob}%
RISK LEVEL: {risk}
PREDICTION: {prediction}

COMPANY METRICS:
├─ Team Size: {data['team_size']} employees
├─ Founders: {data['founders']}
├─ Funding Rounds: {data['funding_rounds']}
├─ Total Funding: ${data['total_funding']:,.0f}
├─ Company Age: {data['age_months']} months
└─ VC Backing: {'Yes' if data['vc_count'] > 0 else 'No'} ({data['vc_count']} VCs)

═══════════════════════════════════════════════════════════════════
                    KEY FINDINGS
═══════════════════════════════════════════════════════════════════

STRENGTHS:
{chr(10).join(['✓ ' + f for f in factors])}

RECOMMENDATION:
{recommendation}

ACTIONABLE INSIGHTS:
{chr(10).join(['• ' + i for i in insights])}

═══════════════════════════════════════════════════════════════════

Report Generated by StartupAI Success Predictor
For detailed analysis, consult with investment advisors.

═══════════════════════════════════════════════════════════════════
"""
        
        return {
            'success': True,
            'prediction': prediction,
            'success_probability': prob,
            'risk_level': risk,
            'recommendation': recommendation,
            'key_factors': factors,
            'insights': insights,
            'report': report,
            'metrics': {
                'team_size': data['team_size'],
                'founders': data['founders'],
                'funding_rounds': data['funding_rounds'],
                'total_funding': f"${data['total_funding']:,.0f}",
                'company_age_months': data['age_months'],
                'has_vc_backing': data['vc_count'] > 0,
                'series_stage': 'Pre-Seed' if data['funding_rounds'] == 0 else f'Round {data["funding_rounds"]}'
            },
            'model_info': {
                'type': 'Random Forest' if self.is_trained else 'Rule-Based',
                'trained': self.is_trained
            }
        }

predictor = StartupPredictor()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        startup_string = data.get('startup', '')
        
        if not startup_string:
            return jsonify({'error': 'No data provided'}), 400
        
        result = predictor.predict(startup_string)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'healthy',
        'model': 'trained' if predictor.is_trained else 'basic',
        'dataset': os.path.exists('startup_success_dataset.csv')
    })

if __name__ == '__main__':
    os.makedirs('static', exist_ok=True)
    print(f"\n🚀 Starting Startup Success Predictor...")
    print(f"📊 Model: {'ML-Trained' if predictor.is_trained else 'Rule-Based'}")
    app.run(debug=True, host='0.0.0.0', port=5000)