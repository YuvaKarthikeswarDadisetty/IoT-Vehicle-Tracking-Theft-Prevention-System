from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import pandas as pd

# Load CSV (export from ThingSpeak OR saved file)
df = pd.read_csv("data.csv")

doc = SimpleDocTemplate("Vehicle_Report.pdf")
styles = getSampleStyleSheet()

content = []

content.append(Paragraph("🚗 Vehicle Tracking Report", styles['Title']))

latest = df.iloc[-1]

content.append(Paragraph(f"Latitude: {latest['field1']}", styles['Normal']))
content.append(Paragraph(f"Longitude: {latest['field2']}", styles['Normal']))
content.append(Paragraph(f"Distance: {latest['field3']}", styles['Normal']))
content.append(Paragraph(f"Status: {latest['field4']}", styles['Normal']))

doc.build(content)

print("✅ PDF Generated Successfully!")