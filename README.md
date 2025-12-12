# Social Project

A Django-based social media platform with REST API support.

## Features Implemented

### Core Functionality
- **User Posts**: Create, read, update, and delete posts with optional images
- **Comments**: Add comments to posts
- **Likes**: Like and unlike posts
- **User Profiles**: Extended user profiles with bio, avatar, location, and website

### API Endpoints

#### Posts
- `GET /api/posts/` - List all posts
- `POST /api/posts/` - Create a new post (authenticated)
- `GET /api/posts/{id}/` - Get a specific post
- `PUT/PATCH /api/posts/{id}/` - Update a post (author only)
- `DELETE /api/posts/{id}/` - Delete a post (author only)
- `POST /api/posts/{id}/like/` - Like a post (authenticated)
- `POST /api/posts/{id}/unlike/` - Unlike a post (authenticated)
- `GET /api/posts/feed/` - Get personalized feed (authenticated)

#### Comments
- `GET /api/comments/` - List all comments
- `POST /api/comments/` - Create a new comment (authenticated)
- `GET /api/comments/{id}/` - Get a specific comment
- `PUT/PATCH /api/comments/{id}/` - Update a comment (author only)
- `DELETE /api/comments/{id}/` - Delete a comment (author only)

#### User Profiles
- `GET /api/profiles/` - List all profiles
- `GET /api/profiles/{id}/` - Get a specific profile
- `GET /api/profiles/me/` - Get current user's profile (authenticated)
- `PUT/PATCH /api/profiles/me/` - Update current user's profile (authenticated)

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create a superuser:
```bash
python manage.py createsuperuser
```

4. Run the development server:
```bash
python manage.py runserver
```

5. Access the API at `http://localhost:8000/api/`
6. Access the admin panel at `http://localhost:8000/admin/`

## Running Tests

```bash
python manage.py test
```

## Future Enhancements (TODO)

The following features are marked for future implementation:

- **Following/Followers System**: Add the ability for users to follow each other (see `social_app/models.py:92`)
- **Feed Personalization**: Implement following-based feed instead of showing all posts (see `social_app/views.py:56`)
- **Notifications**: Notify users of likes, comments, and new followers
- **Direct Messaging**: Add private messaging between users
- **Hashtags**: Support for hashtags in posts
- **Search**: Search functionality for posts and users

## Models

### Post
- Author (ForeignKey to User)
- Content (text, max 5000 characters)
- Image (optional)
- Created/Updated timestamps
- Properties: `like_count`, `comment_count`

### Comment
- Post (ForeignKey to Post)
- Author (ForeignKey to User)
- Content (text, max 1000 characters)
- Created/Updated timestamps

### Like
- Post (ForeignKey to Post)
- User (ForeignKey to User)
- Created timestamp
- Constraint: Unique per user-post combination

### UserProfile
- User (OneToOne with User)
- Bio (optional, max 500 characters)
- Avatar (optional image)
- Location (optional)
- Website (optional)
- Property: `post_count`

## Tech Stack

- Django 3.2+
- Django REST Framework
- SQLite (default database)
- Pillow (for image handling)
