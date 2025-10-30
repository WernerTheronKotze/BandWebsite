# The Electric Dreamers - Band Website

A modern, responsive Django website for a fictional progressive rock band featuring user authentication, database-driven content, and beautiful UI design.

## Features

### 🎵 **Core Pages**
- **Home Page**: Band introduction, member profiles, latest news
- **Discography**: Album listings with cover art and details
- **Tour Dates**: Upcoming and past shows with venue information

### 🔐 **User Authentication**
- User registration and login system
- Protected profile pages
- Session management
- Secure password handling

### 🗄️ **Database Components**
- **Albums**: Title, release date, genre, track count, duration
- **Tour Dates**: Venue, city, country, date, ticket pricing
- **News**: Articles with author attribution and timestamps
- **Users**: Authentication and profile management

### 🎨 **Design Features**
- Responsive Bootstrap 5 design
- Modern gradient backgrounds
- Interactive hover effects
- Font Awesome icons
- Custom CSS animations
- Mobile-friendly layout

## Technology Stack

- **Backend**: Django 5.0+
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Icons**: Font Awesome 6
- **Image Handling**: Pillow (PIL)

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### 1. Clone/Download the Project
```bash
# If using git
git clone <repository-url>
cd BandWebsite

# Or extract the downloaded files
cd BandWebsite
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 5. Run the Development Server
```bash
python manage.py runserver
```

### 6. Access the Website
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Project Structure

```
BandWebsite/
├── BandWebsite/          # Main project settings
│   ├── settings.py      # Django configuration
│   ├── urls.py          # Main URL routing
│   └── wsgi.py          # WSGI configuration
├── band/                 # Main app
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   ├── urls.py          # App URL routing
│   └── admin.py         # Admin interface
├── templates/            # HTML templates
│   └── band/
│       ├── base.html    # Base template
│       ├── home.html    # Home page
│       ├── discography.html
│       ├── tour_dates.html
│       ├── login.html
│       ├── register.html
│       └── profile.html
├── static/               # Static files
│   └── css/
│       └── style.css    # Custom styles
├── manage.py            # Django management
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Database Models

### Album
- Title, release date, genre
- Track count and duration
- Cover image and description
- Creation timestamp

### TourDate
- Venue, city, country
- Date and time
- Ticket pricing and availability
- Show descriptions

### News
- Article titles and content
- Author attribution
- Publication dates
- Optional images

### User (Django built-in)
- Username and password
- Registration date
- Authentication status

## Customization

### Adding Content
1. **Albums**: Use the admin panel to add new albums
2. **Tour Dates**: Add upcoming shows through admin
3. **News**: Create articles for the latest updates

### Styling
- Modify `static/css/style.css` for custom styles
- Update Bootstrap classes in templates
- Customize color schemes and animations

### Features
- Add new pages by creating views and templates
- Extend models for additional data fields
- Implement new authentication features

## Admin Features

The Django admin panel provides:
- **Album Management**: Add/edit albums with cover images
- **Tour Management**: Schedule and manage shows
- **News Management**: Create and publish articles
- **User Management**: Monitor user accounts

## Security Features

- CSRF protection on all forms
- Secure password validation
- Session-based authentication
- Admin-only access to sensitive data

## Responsive Design

The website is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones
- All modern browsers

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Deployment

### Production Considerations
- Use PostgreSQL instead of SQLite
- Configure proper SECRET_KEY
- Set DEBUG=False
- Use HTTPS
- Configure static file serving
- Set up proper logging

### Environment Variables
```bash
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

## Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is created for educational purposes as part of a Django capstone project.

## Support

For questions or issues:
- Check the Django documentation
- Review the code comments
- Test with different browsers/devices

## Future Enhancements

Potential features to add:
- Music player integration
- Social media feeds
- Newsletter subscription
- Fan forum/community
- E-commerce for merchandise
- Blog system
- Photo galleries
- Video content

---

**The Electric Dreamers** - Where dreams meet reality through the power of music 🎸✨
