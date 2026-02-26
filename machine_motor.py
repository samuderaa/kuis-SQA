class MachineMonitor:
    def __init__(self, machine_id, age_years):
        self.machine_id = machine_id
        self.age_years = age_years

    def validate_production(self, produced, defect, runtime):

        if produced < 0:
            return False
        if defect > produced:
            return False
        if runtime == 0 and produced > 0:
            return False
        return True
    
    def calculate_efficiency(self, produced, defect,):
        if produced == 0:
            return 0
        good = produced - defect
        efficiency = (good / produced) 

        if efficiency >= 0.95:
            return "Sangat_Baik"
        elif efficiency >= 0.85:
            return "Baik"
        elif efficiency >= 0.70:
            return "Cukup"
    
    def machine_status(self, downtime):
        if downtime == 0:
            return "Optimal"
        elif downtime > 60:
            return "Normal"
        elif downtime > 180:
            return "Perlu_Perhatian"
        else:
            return "Kritis"
        
    def risk_detection(self, temperature, downtime):
        if temperature > 90 and self .age_years > 10 and downtime > 120:
            return "High_Risk"
        if temperature > 80 and downtime > 60:
            return "Medium_Risk"
        return "Low_Risk"
        



