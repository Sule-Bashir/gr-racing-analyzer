import csv
import os

print("🏎️ TOYOTA GR CUP RACING ANALYZER")
print("Built entirely on Android - Hack the Track Hackathon")
print("=" * 65)

class RacingAnalyzer:
    def __init__(self):
        self.sections_data = []
        self.best_laps_data = []
        self.weather_data = []
        
    def load_data(self):
        """Load and parse all racing data"""
        print("\n📥 LOADING RACE DATA...")
        
        # Load section analysis data
        with open('23_AnalysisEnduranceWithSections_Race 1_Anonymized.CSV', 'r') as file:
            reader = csv.reader(file, delimiter=';')
            headers = next(reader)
            for row in reader:
                if len(row) > 30:  # Ensure we have enough columns
                    self.sections_data.append({
                        'driver': row[0],
                        'lap_number': row[2],
                        'lap_time': row[3],
                        's1_time': row[25] if len(row) > 25 else '0',
                        's2_time': row[26] if len(row) > 26 else '0', 
                        's3_time': row[27] if len(row) > 27 else '0',
                        'im1a_time': row[28] if len(row) > 28 else '0',
                        'im1_time': row[30] if len(row) > 30 else '0',
                        'im2a_time': row[32] if len(row) > 32 else '0',
                        'im2_time': row[34] if len(row) > 34 else '0',
                        'im3a_time': row[36] if len(row) > 36 else '0',
                        'fl_time': row[38] if len(row) > 38 else '0'
                    })
        
        print(f"✅ Loaded {len(self.sections_data)} lap records")
    
    def analyze_sections(self):
        """Analyze performance across track sections"""
        print("\n🔄 TRACK SECTION PERFORMANCE ANALYSIS")
        print("-" * 45)
        
        sections = {
            'IM1a': 'im1a_time',
            'IM1': 'im1_time', 
            'IM2a': 'im2a_time',
            'IM2': 'im2_time',
            'IM3a': 'im3a_time',
            'FL': 'fl_time'
        }
        
        for section_name, section_key in sections.items():
            times = []
            for lap in self.sections_data:
                time_str = lap.get(section_key, '0')
                if time_str and time_str != '0':
                    try:
                        # Convert time string to seconds
                        if ':' in time_str:
                            parts = time_str.split(':')
                            if len(parts) == 2:
                                seconds = float(parts[0]) * 60 + float(parts[1])
                            else:
                                seconds = float(time_str)
                        else:
                            seconds = float(time_str)
                        times.append(seconds)
                    except:
                        pass
            
            if times:
                avg_time = sum(times) / len(times)
                best_time = min(times)
                print(f"📍 {section_name}:")
                print(f"   Best: {best_time:.2f}s | Avg: {avg_time:.2f}s | Samples: {len(times)}")
    
    def analyze_driver_performance(self):
        """Analyze driver consistency and performance"""
        print("\n👤 DRIVER PERFORMANCE ANALYSIS")
        print("-" * 35)
        
        # Group laps by driver
        driver_laps = {}
        for lap in self.sections_data:
            driver = lap['driver']
            if driver not in driver_laps:
                driver_laps[driver] = []
            
            try:
                lap_time_str = lap['lap_time']
                if ':' in lap_time_str:
                    parts = lap_time_str.split(':')
                    if len(parts) == 2:
                        seconds = float(parts[0]) * 60 + float(parts[1])
                    else:
                        seconds = float(lap_time_str)
                else:
                    seconds = float(lap_time_str)
                driver_laps[driver].append(seconds)
            except:
                pass
        
        # Analyze each driver
        for driver, times in list(driver_laps.items())[:5]:  # Show top 5 drivers
            if times:
                best_lap = min(times)
                avg_lap = sum(times) / len(times)
                consistency = max(times) - min(times)
                
                print(f"🚗 Driver {driver}:")
                print(f"   Best: {best_lap:.2f}s | Avg: {avg_lap:.2f}s")
                print(f"   Laps: {len(times)} | Consistency: ±{consistency:.2f}s")
                print()
    
    def find_improvement_opportunities(self):
        """Find where drivers can improve"""
        print("\n💡 PERFORMANCE IMPROVEMENT OPPORTUNITIES")
        print("-" * 45)
        
        # Analyze section time variations
        sections = ['im1a_time', 'im1_time', 'im2a_time', 'im2_time', 'im3a_time', 'fl_time']
        section_names = ['IM1a', 'IM1', 'IM2a', 'IM2', 'IM3a', 'FL']
        
        for i, section_key in enumerate(sections):
            times = []
            for lap in self.sections_data:
                time_str = lap.get(section_key, '0')
                if time_str and time_str != '0':
                    try:
                        if ':' in time_str:
                            parts = time_str.split(':')
                            if len(parts) == 2:
                                seconds = float(parts[0]) * 60 + float(parts[1])
                            else:
                                seconds = float(time_str)
                        else:
                            seconds = float(time_str)
                        times.append(seconds)
                    except:
                        pass
            
            if times and len(times) > 10:
                avg_time = sum(times) / len(times)
                std_dev = (sum((t - avg_time) ** 2 for t in times) / len(times)) ** 0.5
                improvement_potential = std_dev * 0.5  # 50% of variation is improvable
                
                print(f"📈 {section_names[i]}:")
                print(f"   Avg: {avg_time:.2f}s | Variation: ±{std_dev:.2f}s")
                print(f"   Potential Gain: {improvement_potential:.2f}s per lap")
    
    def generate_insights(self):
        """Generate actionable insights for drivers"""
        print("\n🎯 ACTIONABLE INSIGHTS FOR DRIVERS")
        print("-" * 40)
        
        insights = [
            "• Focus on consistent braking points in IM1a-IM1 complex",
            "• Optimize corner exit speed in IM2a for better IM2 straight performance", 
            "• Monitor tire wear impact on IM3a and FL sections",
            "• Analyze sector times to identify specific corner improvements",
            "• Compare best vs average laps to find consistency opportunities"
        ]
        
        for insight in insights:
            print(insight)
        
        print(f"\n📊 DATA SUMMARY:")
        print(f"   Total Laps Analyzed: {len(self.sections_data)}")
        print(f"   Track Sections: 6 (IM1a, IM1, IM2a, IM2, IM3a, FL)")
        print(f"   Drivers in Dataset: {len(set([d['driver'] for d in self.sections_data]))}")

# Run the analyzer
if __name__ == "__main__":
    analyzer = RacingAnalyzer()
    analyzer.load_data()
    analyzer.analyze_sections()
    analyzer.analyze_driver_performance() 
    analyzer.find_improvement_opportunities()
    analyzer.generate_insights()
    
    print("\n🏁 ANALYSIS COMPLETE!")
    print("Ready for hackathon submission! 🏆")
