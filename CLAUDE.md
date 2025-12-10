# CLAUDE.md - AI Assistant Guide for Social Project

**Last Updated**: 2025-11-24
**Repository**: Travisfromyoutube/Social-project
**Project Type**: Django Web Application (Social Media Platform)
**Current State**: Early Development Phase

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Technology Stack](#technology-stack)
4. [Claude Configuration](#claude-configuration)
5. [Development Workflow](#development-workflow)
6. [Key Conventions](#key-conventions)
7. [Testing Guidelines](#testing-guidelines)
8. [CI/CD Pipeline](#cicd-pipeline)
9. [Django Best Practices](#django-best-practices)
10. [Common Tasks](#common-tasks)
11. [Security Considerations](#security-considerations)

---

## Project Overview

This repository is intended to be a Django-based social media web application. As of November 2025, the project is in its **initial setup phase** with only CI/CD infrastructure configured.

### Current Status
- ✅ GitHub repository created
- ✅ CI/CD workflow configured (.github/workflows/django.yml)
- ✅ Claude configuration setup (SETUP_GUIDE.md)
- ✅ Project-specific configurations (.claude/config.json)
- ⏳ Django project structure needs initialization
- ⏳ Core application code pending

### Project Goals
Based on the repository name "Social-project", this application likely aims to provide:
- User authentication and profiles
- Social networking features (connections, followers, etc.)
- Content creation and sharing
- User interactions (likes, comments, shares)
- Timeline/feed functionality

---

## Repository Structure

### Current Structure
```
Social-project/
├── .git/                    # Git version control
├── .github/
│   └── workflows/
│       └── django.yml       # CI/CD configuration
├── .claude/
│   └── config.json          # Project-specific Claude settings
├── .gitignore              # Git ignore patterns
├── CLAUDE.md               # This file - AI assistant guide
├── SETUP_GUIDE.md          # Claude Desktop & MCP setup guide
└── claude_desktop_config.example.json  # Example Claude Desktop config
```

### Expected Django Structure
When the Django project is initialized, the structure should follow this pattern:

```
Social-project/
├── .git/
├── .github/
│   └── workflows/
│       └── django.yml
├── .claude/               # Claude configuration
│   └── config.json
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore patterns
├── README.md              # Project documentation
├── CLAUDE.md              # This file
├── SETUP_GUIDE.md         # Claude setup instructions
├── claude_desktop_config.example.json
├── social_project/        # Main project directory
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── apps/                  # Django applications
│   ├── accounts/          # User authentication & profiles
│   ├── posts/             # Content creation & sharing
│   ├── social/            # Social features (follow, etc.)
│   └── feed/              # Timeline and feed logic
├── static/                # Static files (CSS, JS, images)
├── media/                 # User-uploaded files
├── templates/             # HTML templates
└── tests/                 # Test suite
```

---

## Technology Stack

### Core Technologies
- **Framework**: Django (Python web framework)
- **Language**: Python 3.7+ (tested on 3.7, 3.8, 3.9)
- **Database**: SQLite (development), PostgreSQL (production recommended)
- **CI/CD**: GitHub Actions

### Expected Dependencies
When creating `requirements.txt`, include:
```
Django>=3.2,<4.0
psycopg2-binary>=2.9      # PostgreSQL adapter
pillow>=8.0               # Image processing
django-crispy-forms>=1.13 # Form styling
python-decouple>=3.5      # Environment variables
```

### Development Tools
- **Version Control**: Git
- **Package Manager**: pip
- **Testing**: Django TestCase, pytest (optional)
- **Code Quality**: flake8, black (recommended)

---

## Claude Configuration

### Overview

This project includes comprehensive configuration for Claude Desktop and Claude Code to enhance AI-assisted development workflows.

### Configuration Files

1. **`.claude/config.json`** - Project-specific settings
   - Project metadata (name, type, Python version)
   - Development preferences
   - Code conventions
   - Workflow rules

2. **`claude_desktop_config.example.json`** - Claude Desktop MCP server configuration template
   - Filesystem access
   - GitHub integration
   - PostgreSQL database access
   - Git operations
   - Task management (TickTick)
   - Web search capabilities

3. **`SETUP_GUIDE.md`** - Complete setup instructions
   - Step-by-step Claude Desktop configuration
   - MCP server installation and setup
   - Troubleshooting guide
   - Recommended servers for Django development

### Quick Start

**For AI Assistants:**
- Project settings are in `.claude/config.json`
- Follow conventions defined in this file
- Refer to `SETUP_GUIDE.md` for MCP capabilities

**For Developers:**
1. Read `SETUP_GUIDE.md` for complete setup instructions
2. Copy `claude_desktop_config.example.json` to your Claude Desktop config location
3. Replace placeholder credentials with your actual API keys/tokens
4. Restart Claude Desktop

### Recommended MCP Servers

For Django development, these MCP servers are highly recommended:

- **filesystem** - Essential for file access
- **github** - Repository and issue management
- **postgres** - Database inspection and queries
- **git** - Advanced version control operations
- **brave-search** - Documentation and error resolution
- **sequential-thinking** - Complex architecture decisions

See `SETUP_GUIDE.md` for detailed setup instructions.

---

## Development Workflow

### Branch Strategy
- **Main Branch**: `main` - Production-ready code only
- **Feature Branches**: `claude/claude-md-*` - Active development branches
- **Naming Convention**: Feature branches should start with `claude/` for AI-assisted development

### Git Workflow for AI Assistants

1. **Always work on designated feature branches**
   - Never commit directly to `main`
   - Use the branch specified at the start of the session

2. **Commit Messages**
   - Use clear, descriptive commit messages
   - Format: `<type>: <description>`
   - Types: feat, fix, docs, style, refactor, test, chore
   - Example: `feat: add user authentication system`

3. **Push Protocol**
   ```bash
   git add .
   git commit -m "feat: descriptive message"
   git push -u origin <branch-name>
   ```

4. **Retry Logic for Network Issues**
   - Retry up to 4 times with exponential backoff (2s, 4s, 8s, 16s)
   - Apply to both push and fetch/pull operations

### Development Cycle

1. **Read Before Writing**
   - Always read existing files before modifying
   - Understand context and patterns
   - Maintain consistency with existing code

2. **Incremental Development**
   - Make small, focused changes
   - Test after each significant change
   - Commit frequently with clear messages

3. **Testing First**
   - Write tests for new features
   - Ensure all tests pass before pushing
   - Follow TDD (Test-Driven Development) when appropriate

---

## Key Conventions

### Code Style

1. **Python/Django Conventions**
   - Follow PEP 8 style guide
   - Use 4 spaces for indentation (no tabs)
   - Maximum line length: 100 characters
   - Use descriptive variable names

2. **Django-Specific Patterns**
   - Use Class-Based Views (CBVs) for complex logic
   - Use Function-Based Views (FBVs) for simple cases
   - Keep views thin, models fat (business logic in models)
   - Use Django's built-in authentication system

3. **File Naming**
   - Python files: `snake_case.py`
   - Templates: `snake_case.html`
   - Static files: Follow Django conventions

### Project Organization

1. **App Structure**
   - Each app should have a single, focused purpose
   - Apps should be loosely coupled
   - Use meaningful app names that reflect their purpose

2. **URL Patterns**
   - Use descriptive URL names
   - Keep URLs RESTful when possible
   - Group related URLs in app-level `urls.py`

3. **Template Organization**
   - Base templates in `templates/base.html`
   - App-specific templates in `templates/<app_name>/`
   - Reusable components in `templates/components/`

### Security Conventions

1. **Never Commit Secrets**
   - Use environment variables for sensitive data
   - Keep `.env` files out of version control
   - Provide `.env.example` as a template

2. **Django Security**
   - Keep `SECRET_KEY` in environment variables
   - Set `DEBUG = False` in production
   - Use CSRF protection (Django default)
   - Validate and sanitize user input

---

## Testing Guidelines

### Test Structure
```
tests/
├── __init__.py
├── test_models.py
├── test_views.py
├── test_forms.py
└── test_integration.py
```

### Testing Best Practices

1. **Unit Tests**
   - Test each model method
   - Test form validation
   - Test utility functions
   - Aim for high coverage (>80%)

2. **Integration Tests**
   - Test user workflows
   - Test API endpoints
   - Test authentication flows

3. **Running Tests**
   ```bash
   # Run all tests
   python manage.py test

   # Run specific app tests
   python manage.py test apps.accounts

   # Run with verbosity
   python manage.py test --verbosity=2
   ```

4. **Test Data**
   - Use fixtures for complex test data
   - Use factories for simple objects
   - Clean up after tests (Django does this automatically)

---

## CI/CD Pipeline

### GitHub Actions Workflow

**File**: `.github/workflows/django.yml`

**Triggers**:
- Push to `main` branch
- Pull requests to `main` branch

**Test Matrix**:
- Python versions: 3.7, 3.8, 3.9
- Max parallel jobs: 4

**Pipeline Steps**:
1. Checkout code
2. Set up Python environment
3. Install dependencies from `requirements.txt`
4. Run Django test suite

### CI/CD Best Practices

1. **Before Pushing**
   - Ensure all tests pass locally
   - Run linting checks
   - Check for any debug code or print statements

2. **Requirements for PR**
   - All CI checks must pass
   - Code review (if working with a team)
   - No merge conflicts with main

3. **Updating Dependencies**
   - Update `requirements.txt` when adding packages
   - Test compatibility with all Python versions
   - Document breaking changes

---

## Django Best Practices

### Models

1. **Model Design**
   ```python
   from django.db import models
   from django.contrib.auth.models import User

   class Post(models.Model):
       author = models.ForeignKey(User, on_delete=models.CASCADE)
       content = models.TextField()
       created_at = models.DateTimeField(auto_now_add=True)
       updated_at = models.DateTimeField(auto_now=True)

       class Meta:
           ordering = ['-created_at']
           indexes = [
               models.Index(fields=['-created_at']),
           ]

       def __str__(self):
           return f"{self.author.username} - {self.created_at}"
   ```

2. **Model Best Practices**
   - Use `on_delete` for ForeignKey relationships
   - Add `__str__` methods for readability
   - Use `auto_now_add` and `auto_now` for timestamps
   - Add indexes for frequently queried fields
   - Use `related_name` for reverse relations

### Views

1. **Class-Based Views Example**
   ```python
   from django.views.generic import ListView, CreateView
   from django.contrib.auth.mixins import LoginRequiredMixin

   class PostListView(LoginRequiredMixin, ListView):
       model = Post
       template_name = 'posts/post_list.html'
       context_object_name = 'posts'
       paginate_by = 10
   ```

2. **View Best Practices**
   - Use LoginRequiredMixin for authenticated views
   - Implement proper permission checks
   - Keep views focused and simple
   - Use mixins for reusable functionality

### URLs

1. **URL Configuration**
   ```python
   from django.urls import path
   from . import views

   app_name = 'posts'

   urlpatterns = [
       path('', views.PostListView.as_view(), name='list'),
       path('create/', views.PostCreateView.as_view(), name='create'),
       path('<int:pk>/', views.PostDetailView.as_view(), name='detail'),
   ]
   ```

2. **URL Best Practices**
   - Use `app_name` for namespacing
   - Use descriptive URL names
   - Keep URLs hierarchical and logical

### Templates

1. **Template Structure**
   ```django
   {% extends 'base.html' %}
   {% load static %}

   {% block title %}Posts{% endblock %}

   {% block content %}
   <div class="container">
       {% for post in posts %}
           <div class="post">
               <h3>{{ post.author.username }}</h3>
               <p>{{ post.content }}</p>
               <small>{{ post.created_at|date:"F d, Y" }}</small>
           </div>
       {% endfor %}
   </div>
   {% endblock %}
   ```

2. **Template Best Practices**
   - Use template inheritance
   - Keep logic minimal in templates
   - Use template tags and filters
   - Avoid hard-coding URLs (use `{% url %}` tag)

---

## Common Tasks

### Initializing the Django Project

```bash
# Install Django
pip install django

# Create project
django-admin startproject social_project .

# Create apps
python manage.py startapp accounts
python manage.py startapp posts
python manage.py startapp social
python manage.py startapp feed

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### Creating a New App

```bash
# Create app
python manage.py startapp <app_name>

# Add to INSTALLED_APPS in settings.py
INSTALLED_APPS = [
    ...
    'apps.<app_name>',
]
```

### Database Operations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Show migrations
python manage.py showmigrations

# Reset database (SQLite)
rm db.sqlite3
python manage.py migrate
```

### Working with Static Files

```bash
# Collect static files
python manage.py collectstatic

# During development, Django serves static files automatically
# In production, use a web server (nginx) or CDN
```

---

## Security Considerations

### Essential Security Practices

1. **Environment Variables**
   - Store secrets in environment variables
   - Use `python-decouple` or similar
   - Never commit `.env` files

2. **Django Settings**
   ```python
   # settings.py
   from decouple import config

   SECRET_KEY = config('SECRET_KEY')
   DEBUG = config('DEBUG', default=False, cast=bool)
   ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=lambda v: [s.strip() for s in v.split(',')])
   ```

3. **Password Security**
   - Use Django's built-in password validation
   - Enforce strong password requirements
   - Use PBKDF2 (Django default)

4. **CSRF Protection**
   - Always use `{% csrf_token %}` in forms
   - Keep CSRF middleware enabled
   - Use `@csrf_exempt` sparingly and cautiously

5. **SQL Injection Prevention**
   - Use Django ORM (never raw SQL)
   - If raw SQL is needed, use parameterized queries
   - Validate and sanitize all user input

6. **XSS Protection**
   - Django auto-escapes template variables
   - Be careful with `|safe` filter
   - Use `mark_safe()` only for trusted content

7. **Authentication**
   - Use Django's authentication system
   - Implement proper session management
   - Use HTTPS in production

### Input Validation

```python
# Always validate user input
from django import forms

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['content']

    def clean_content(self):
        content = self.cleaned_data['content']
        if len(content) < 10:
            raise forms.ValidationError("Content too short")
        return content
```

---

## AI Assistant Guidance

### When Working on This Project

1. **Read First, Code Second**
   - Always read existing code before suggesting changes
   - Understand the project structure and patterns
   - Maintain consistency with existing conventions

2. **Test-Driven Approach**
   - Write tests for new features
   - Ensure CI pipeline passes
   - Run tests locally before pushing

3. **Minimal Changes**
   - Avoid over-engineering
   - Make focused, incremental changes
   - Don't add unnecessary features or abstractions

4. **Security Awareness**
   - Never commit secrets or credentials
   - Follow Django security best practices
   - Validate all user inputs

5. **Documentation**
   - Update this CLAUDE.md when structure changes
   - Add docstrings to complex functions
   - Keep comments focused and valuable

### Common Pitfalls to Avoid

- ❌ Don't commit directly to `main`
- ❌ Don't skip tests
- ❌ Don't hard-code secrets or credentials
- ❌ Don't ignore CI failures
- ❌ Don't make unnecessary refactoring changes
- ❌ Don't add features that weren't requested
- ❌ Don't use deprecated Django features

### Quick Reference Commands

```bash
# Start development
python manage.py runserver

# Database
python manage.py makemigrations
python manage.py migrate

# Tests
python manage.py test

# Shell
python manage.py shell

# Create admin user
python manage.py createsuperuser

# Git workflow
git add .
git commit -m "feat: description"
git push -u origin <branch-name>
```

---

## Project Roadmap

### Phase 1: Foundation (Current)
- [ ] Initialize Django project
- [ ] Set up basic user authentication
- [ ] Create project structure
- [ ] Add requirements.txt
- [ ] Write initial tests

### Phase 2: Core Features
- [ ] User profiles
- [ ] Post creation and display
- [ ] Follow/unfollow system
- [ ] Timeline/feed
- [ ] Likes and comments

### Phase 3: Enhancement
- [ ] Search functionality
- [ ] Notifications
- [ ] Direct messaging
- [ ] Media uploads
- [ ] API endpoints

### Phase 4: Polish
- [ ] UI/UX improvements
- [ ] Performance optimization
- [ ] Security audit
- [ ] Deployment setup
- [ ] Documentation completion

---

## Resources

### Django Documentation
- [Official Django Documentation](https://docs.djangoproject.com/)
- [Django Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)
- [Django Best Practices](https://django-best-practices.readthedocs.io/)

### Python Resources
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Python Documentation](https://docs.python.org/3/)

### Tools
- [Django Debug Toolbar](https://django-debug-toolbar.readthedocs.io/)
- [Django Extensions](https://django-extensions.readthedocs.io/)

---

## Notes

- This project is in early development phase
- CI/CD is configured but requires Django project initialization
- Focus on building a solid foundation before adding complex features
- Prioritize security and testing from the start

---

**For AI Assistants**: This document should be your primary reference when working on this repository. Always maintain these conventions and update this file when significant changes are made to the project structure or workflow.
