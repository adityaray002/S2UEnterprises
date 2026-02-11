# S2U Enterprises Website - Product Requirements Document

## Original Problem Statement
Create a professional website for S2U Enterprises based on their company profile PDF. The company specializes in medical infrastructure, electrical services, turnkey projects, HVAC systems, and civil works.

## User Choices & Requirements
- **Website Type**: Multi-page website
- **Design Style**: Professional & Corporate
- **Color Scheme**: Professional Blues & Grays
- **Pages**: Home, About, Services, Projects, Contact
- **Features**: 
  - Project gallery/portfolio section
  - Service details with icons
  - Contact form for quote requests
  - Google Maps integration
  - Client testimonials section

## Architecture & Tech Stack
- **Frontend**: React.js with React Router
- **UI Components**: Shadcn UI components
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Toast Notifications**: Sonner
- **Current Phase**: Frontend with mock data

## What's Been Implemented ✅
**Date**: February 11, 2026

### 1. Core Pages (All Complete)
- ✅ **Home Page**
  - Hero section with medical infrastructure imagery
  - Stats section (10+ years, 150+ projects, 100+ clients, 24/7 service)
  - About preview section
  - Services overview with 6 service cards
  - Why Choose Us section (6 key points)
  - Featured projects showcase
  - Client testimonials
  - CTA section with gradient background

- ✅ **About Page**
  - Mission & Vision cards
  - Company overview with stats
  - Core values (6 values with descriptions)
  - Why Choose Us detailed section
  - Team leadership section (3 members)
  - Commitment section with gradient background

- ✅ **Services Page**
  - Hero section
  - 6 detailed service sections with alternating layouts:
    1. Medical Infrastructure
    2. Electrical Services
    3. HVAC Systems
    4. Turnkey Projects
    5. Interior Design
    6. Civil Works
  - Additional capabilities (Goods Supply, Maintenance, Manpower)
  - Service features highlights
  - CTA section

- ✅ **Projects Page**
  - Hero section
  - Filter functionality (All, Medical Infrastructure, Turnkey Projects)
  - 6 project cards with:
    - Project images
    - Client information
    - Project scope tags
    - Completion year
  - Project statistics section
  - Notable clients showcase (8 institutions)
  - CTA section

- ✅ **Contact Page**
  - Hero section
  - Quick contact cards (Phone, Email, Response Time, Location)
  - Contact form with fields:
    - Full Name
    - Email Address
    - Phone Number
    - Service Required (dropdown)
    - Project Details (textarea)
  - Office information card
  - Google Maps integration
  - Why Choose Us highlights

### 2. Shared Components
- ✅ **Navbar**
  - Top bar with contact info
  - Logo with company branding
  - Navigation links with active states
  - Mobile responsive menu
  - Sticky header with scroll effect
  - "Get Quote" CTA button

- ✅ **Footer**
  - Company info with logo
  - Quick links section
  - Services list
  - Contact information
  - Social media links (placeholders)
  - GSTIN display
  - Copyright notice

### 3. Design Implementation
- ✅ Professional Blues & Grays color scheme
- ✅ Shadcn UI components integration
- ✅ Lucide React icons throughout
- ✅ Hover effects and transitions
- ✅ Responsive grid layouts
- ✅ Professional imagery from Unsplash/Pexels
- ✅ Smooth scroll behavior
- ✅ Custom scrollbar styling
- ✅ Toast notifications setup (Sonner)

### 4. Mock Data Structure
- ✅ Company information (contact, GSTIN, etc.)
- ✅ 6 services with detailed descriptions
- ✅ 6 completed projects with full details
- ✅ 3 client testimonials
- ✅ Stats data
- ✅ Why Choose Us content
- ✅ Team members
- ✅ About content (mission, vision, values)

## Current Status
**Phase**: Frontend MVP Complete ✅
- All pages designed and functional
- Navigation working across all pages
- Contact form with mock submission
- Professional design matching requirements
- All images loaded and optimized
- Responsive design implemented

## Next Action Items

### P0 - Backend Development
1. **Database Schema**
   - Contact form submissions
   - Project portfolio management
   - Service inquiries tracking

2. **API Endpoints**
   - `POST /api/contact` - Handle contact form submissions
   - `GET /api/projects` - Fetch project portfolio
   - `GET /api/services` - Fetch services data
   - `POST /api/quote-request` - Handle quote requests

3. **Email Integration**
   - Setup email service (SendGrid/Nodemailer)
   - Send confirmation emails to users
   - Send notification emails to admin

### P1 - Enhancements
1. **CMS Integration**
   - Admin panel for project management
   - Dynamic content updates
   - Image upload functionality

2. **SEO Optimization**
   - Meta tags for all pages
   - Structured data (Schema.org)
   - Sitemap generation
   - Open Graph tags

3. **Analytics**
   - Google Analytics integration
   - Contact form conversion tracking
   - User behavior tracking

### P2 - Advanced Features
1. **Blog Section**
   - Industry insights
   - Project case studies
   - Company updates

2. **Gallery Enhancement**
   - Lightbox for project images
   - Before/After comparison sliders
   - Video testimonials

3. **Live Chat**
   - WhatsApp integration
   - Chatbot for basic queries

## API Contracts (For Future Backend)

### Contact Form Submission
```
POST /api/contact
Body: {
  name: string,
  email: string,
  phone: string,
  service: string,
  message: string
}
Response: {
  success: boolean,
  message: string,
  id: string
}
```

### Get Projects
```
GET /api/projects?category=Medical%20Infrastructure
Response: {
  projects: [
    {
      id: string,
      title: string,
      client: string,
      category: string,
      description: string,
      image: string,
      year: string,
      scope: string[]
    }
  ]
}
```

## Company Information
- **Name**: S2U ENTERPRISES
- **Location**: Uttam Nagar, New Delhi-110059
- **Phone**: 95600 43484
- **Email**: s2uenterprises@gmail.com
- **GSTIN**: 07BJOPR0219Q1ZK
- **Service Area**: Pan India with focus on Delhi & NCR
- **Response Time**: 3 hours in Delhi & NCR
- **Availability**: 24x7

## Target Audience
- Medical institutions (hospitals, diagnostic centers)
- Healthcare facility managers
- Hospital administrators
- Government medical institutions
- Private healthcare providers
- Construction project managers

## Success Metrics
- Contact form submissions
- Quote request conversions
- Page views and engagement
- Average session duration
- Mobile vs desktop traffic
- Geographic distribution of visitors
