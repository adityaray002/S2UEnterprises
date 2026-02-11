from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List
import uuid
from datetime import datetime, timezone
from email_service import send_contact_form_email, send_confirmation_email


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

class ContactFormSubmission(BaseModel):
    name: str
    email: EmailStr
    phone: str
    service: str
    message: str

class ContactFormResponse(BaseModel):
    success: bool
    message: str
    id: str

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "Hello World"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

@api_router.post("/contact", response_model=ContactFormResponse)
async def submit_contact_form(form_data: ContactFormSubmission):
    """
    Handle contact form submission
    - Save to database
    - Send email to s2uenterprises@gmail.com
    - Send confirmation email to customer
    """
    try:
        # Create submission record
        submission_id = str(uuid.uuid4())
        submission_record = {
            "id": submission_id,
            "name": form_data.name,
            "email": form_data.email,
            "phone": form_data.phone,
            "service": form_data.service,
            "message": form_data.message,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "new"
        }
        
        # Save to database
        await db.contact_submissions.insert_one(submission_record)
        logger.info(f"Contact form submission saved: {submission_id}")
        
        # Send email to company
        email_sent = send_contact_form_email(
            name=form_data.name,
            email=form_data.email,
            phone=form_data.phone,
            service=form_data.service,
            message=form_data.message
        )
        
        if email_sent:
            logger.info(f"Email notification logged for submission: {submission_id}")
            # Send confirmation email to customer
            send_confirmation_email(form_data.email, form_data.name)
        else:
            logger.warning(f"Failed to send email for submission: {submission_id}")
        
        return ContactFormResponse(
            success=True,
            message="Thank you for your inquiry. We will contact you within 24 hours.",
            id=submission_id
        )
        
    except Exception as e:
        logger.error(f"Error processing contact form: {e}")
        raise HTTPException(status_code=500, detail="Failed to process contact form submission")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()