# HabotConnect – Junior

## Features
- List available LSAs
- Filter LSAs by location
- Filter LSAs by skill
- Parent management
- Booking request creation
- Booking status management
- Double-booking prevention
- Automated API tests

## API Endpoints

### List LSAs
GET /api/lsas/

### Filter by location
GET /api/lsas/?location=Dubai

### Filter by skill
GET /api/lsas/?skill=autism

### Filter by location and skill
GET /api/lsas/?location=Dubai&skill=autism

### Create Booking
POST /api/bookings/

## Run the project

```bash
source venv/bin/activate
python manage.py runserver