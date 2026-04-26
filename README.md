# Recipe Management System

A Django-based web application for managing recipes with image uploads and display functionality.

**Developer:** AJ

---

## 📋 Project Overview

This is a Django 6.x application that allows users to:
- ✅ Add recipes with images
- ✅ View recipes in a table format
- ✅ Search recipes by name
- ✅ Edit existing recipes
- ✅ Delete recipes

---

## 🛠️ Tech Stack

- **Backend:** Django 6.x
- **Database:** SQLite
- **Image Processing:** Pillow
- **Frontend:** HTML, CSS (Bootstrap)
- **Python Version:** 3.14+

---

## 📁 Project Structure

```
core/
├── manage.py                 # Django management script
├── db.sqlite3               # SQLite database
├── core/                    # Main project folder
│   ├── settings.py          # Project settings (MEDIA_URL, MEDIA_ROOT configured)
│   ├── urls.py              # URL routing (includes static/media file serving)
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── recipe/                  # Main app folder
│   ├── models.py            # Recipe model with ImageField
│   ├── views.py             # View functions with validation
│   ├── urls.py              # App URL routing
│   ├── admin.py             # Django admin configuration
│   ├── tests.py             # Test cases
│   ├── apps.py              # App configuration
│   ├── migrations/          # Database migrations
│   │   └── 0001_initial.py
│   └── templates/           # HTML templates
│       ├── base.html        # Base template
│       ├── recipes.html     # Main recipes page
│       └── update_recipe.html # Edit recipe page
└── media/                   # Media files storage (images uploaded here)
    └── recipes/             # Recipe images subdirectory
```

---

## 🚀 Installation & Setup

### 1. **Clone/Navigate to Project**
```bash
cd /Users/aj/Documents/AJ/B.tech\ Semesters/B.Tech\ SEM_4/CWH\ \(Django\)/core
```

### 2. **Install Dependencies**
```bash
pip install Django==6.0.4 Pillow --break-system-packages
```

### 3. **Apply Migrations**
```bash
python manage.py migrate
```

### 4. **Create Superuser (Optional - for Admin Access)**
```bash
python manage.py createsuperuser
```

### 5. **Run Development Server**
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

---

## 📝 Model Structure

### Recipe Model

```python
class Recipe(models.Model):
    user = ForeignKey(User, on_delete=SET_NULL, null=True, blank=True)
    recipe_name = CharField(max_length=100)
    recipe_description = TextField()
    recipe_image = ImageField(upload_to="recipes/")
    recipe_view_count = PositiveIntegerField(default=1)
```

---

## 🔧 Key Configuration

### settings.py
```python
DEBUG = True
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### urls.py
```python
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## 💡 Features Explained

### 1. **Image Upload**
- Images uploaded via POST request
- Automatically saved to `media/recipes/` directory
- Pillow library handles image processing

### 2. **Image Display**
- Template uses: `{{ recipe.recipe_image.url }}`
- Django automatically generates correct URL path
- Images served from `/media/` endpoint

### 3. **Validation**
- Checks if image is provided
- Validates all required fields
- Error messages displayed via Django messages framework

### 4. **Search Functionality**
- Search recipes by name (case-insensitive)
- Uses `icontains` filter on `recipe_name`

---

## 🖼️ How Image Upload Works (Technical Details)

1. **User uploads image** → Form submitted with `enctype="multipart/form-data"`
2. **Django receives** → `request.FILES.get('recipe_image')`
3. **Model saves** → ImageField stores in `media/recipes/[filename]`
4. **Template retrieves** → `recipe.recipe_image.url` returns `/media/recipes/[filename]`
5. **Browser displays** → URL routing serves static files in DEBUG mode

---

## 📸 Template Usage

### Adding Recipe (Form)
```html
<form method="POST" enctype="multipart/form-data">
    {% csrf_token %}
    <input type="file" name="recipe_image" class="form-control">
    <input type="text" name="recipe_name" placeholder="Recipe Name" required>
    <input type="text" name="recipe_description" placeholder="Description" required>
    <button type="submit">Add</button>
</form>
```

### Displaying Recipe Image
```html
<img src="{{ recipe.recipe_image.url }}" class="recipe-img">
```

---

## ✅ Verification Checklist

After setup, verify everything works:

```bash
# 1. Check Pillow is installed
python -m pip list | grep Pillow

# 2. Check media directory exists
ls -la media/

# 3. Run migrations
python manage.py migrate

# 4. Start server
python manage.py runserver

# 5. Upload test image
# - Navigate to http://127.0.0.1:8000/
# - Fill form and upload image
# - Check media/recipes/ folder

# 6. Verify image displays in browser
```

---

## 🐛 Debugging

### Images not showing?
1. **Check media directory:**
   ```bash
   ls -la media/recipes/
   ```

2. **Verify settings.py has:**
   ```python
   MEDIA_URL = '/media/'
   MEDIA_ROOT = BASE_DIR / 'media'
   ```

3. **Check urls.py includes:**
   ```python
   if settings.DEBUG:
       urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   ```

4. **Check template uses correct syntax:**
   ```html
   <!-- ✅ Correct -->
   <img src="{{ recipe.recipe_image.url }}">
   
   <!-- ❌ Wrong -->
   <img src="/media/{{ recipe.recipe_image }}">
   ```

5. **Check Pillow is installed:**
   ```bash
   python -c "import PIL; print(PIL.__version__)"
   ```

---

## 🔒 Important Notes

- **DEBUG = True** is only for development. For production, set to `False` and use proper static file serving
- **Images stored locally** in `media/` directory - for production, use cloud storage (AWS S3, etc.)
- **No user authentication required** currently - anyone can add/edit recipes
- **Database is SQLite** - suitable for development only

---

## 📚 View Functions

### `recipes(request)`
- GET: Display all recipes (with search filter)
- POST: Create new recipe with image
- Validation: Checks image and required fields

### `delete_recipe(request, id)`
- DELETE: Remove recipe by ID
- Returns: Redirect to home

### `update_recipe(request, id)`
- GET: Show edit form
- POST: Update recipe (including image)
- Validation: Ensures name and description exist

---

## 🎯 URLs

| URL | View | Method |
|-----|------|--------|
| `/` | recipes | GET, POST |
| `/update_recipe/<id>/` | update_recipe | GET, POST |
| `/delete_recipe/<id>/` | delete_recipe | POST |

---

## 📦 Dependencies

```
Django==6.0.4
Pillow==12.2.0
```

Install with:
```bash
pip install -r requirements.txt --break-system-packages
```

---

## 🤝 Support

For issues or questions:
1. Check the **Debugging** section above
2. Verify all setup steps completed
3. Ensure `media/` directory exists with proper permissions
4. Check Django logs for detailed error messages

---

## 📝 License

Educational Project - B.Tech Semester 4

**Last Updated:** April 26, 2026
**Developer:** AJ
