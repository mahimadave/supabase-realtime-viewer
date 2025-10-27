from supabase import create_client

SUPABASE_URL = "https://hvqqidkeolwavvdtmebg.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imh2cXFpZGtlb2x3YXZ2ZHRtZWJnIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc2MTI4NDgxMSwiZXhwIjoyMDc2ODYwODExfQ.VGkhLFHTVm3q5UQT62Migpzy1pEhlWagkAZsFhVflYY"

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
response = supabase.table("products").select("*").execute()
print(response)