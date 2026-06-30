# Cloud Computing Portfolio Web Application

## Project Overview
This is a full-stack web application deployed as part of a Cloud Computing project. It serves as a professional portfolio with a working backend that processes contact form submissions.

## Features
- ✅ Professional portfolio with responsive design
- ✅ Working contact form with backend processing
- ✅ Message storage in JSON file (lightweight database)
- ✅ Admin dashboard to view received messages
- ✅ Real-time form validation and user feedback
- ✅ Toast notifications for better UX

## Technology Stack
- **Backend:** Python Flask
- **Frontend:** HTML5, CSS3, JavaScript
- **Deployment:** Render (PaaS) / AWS EC2 (IaaS)
- **Data Storage:** JSON file (simple database)

## Deployment Instructions

### Deploy to Render (Platform-based)
1. Push this repository to GitHub
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Deploy!

### Deploy to AWS EC2 (VM-based)
1. Launch Ubuntu EC2 instance
2. Install Python, pip, and nginx
3. Clone repository
4. Install dependencies: `pip install -r requirements.txt`
5. Run with Gunicorn: `gunicorn -b 0.0.0.0:8000 app:app`
6. Configure nginx as reverse proxy

## Admin Access
- **Login URL:** Admin dashboard (in footer)
- **Default Password:** `admin123` (CHANGE THIS!)
- **Function:** View all submitted messages

## Project Comparison
| Metric | Render (PaaS) | AWS EC2 (IaaS) |
|--------|---------------|----------------|
| Deployment Time | ~3 mins | ~15 mins |
| HTTPS | Auto-enabled | Manual setup |
| Cost | Free | Free tier (12 months) |
| Maintenance | None | OS updates required |

## License
MIT