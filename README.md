# BlogFlare - Django Blog Application

## Project Name
**BlogFlare - Django Blog Application**

## Project Overview
BlogFlare is a Django-based blog platform developed as an individual project. It allows visitors to browse blog posts, search for posts by keyword, filter content by category, and view full post details. The application also includes an admin section for managing blog posts through login-protected create, read, update, and delete operations.

The project uses a SQLite database with sample blog posts and categories already added, along with uploaded post images to demonstrate the application flow.

## Tech Stack
- **Frontend:** HTML, CSS, Bootstrap 5
- **Backend:** Python, Django
- **Database:** SQLite3
- **Media Handling:** Django `ImageField` for post cover images
- **Other Tools/Libraries:** Django messages framework, pagination, authentication system

## Features in the Project
- Public home page to display blog posts in card format
- Keyword search for posts by title or content
- Category-based filtering of posts
- Pagination for better browsing across multiple posts
- Detailed blog post page with:
  - cover image
  - author
  - category
  - created date
  - view count
  - full content
- Admin login and logout functionality
- Admin dashboard to manage all blog posts
- Create new blog posts with image upload
- Edit existing posts
- Delete posts with confirmation screen
- Auto-generated slug support for clean post URLs
- Responsive layout using Bootstrap
- Success and error messages for user actions

## Role in This Project
I developed this project completely on my own.  
My responsibilities included:
- designing the blog application structure
- building the Django models, views, forms, and URL routing
- creating the templates and styling
- setting up admin authentication and dashboard features
- implementing post search, filtering, pagination, and CRUD operations
- managing the SQLite database and sample content

## Screenshots of Different Web Pages in the Project

## BlogFlare Home Page
![BlogFlare Home Page](screenshots/homepage.png)

## Admin Login Page
![Admin Login Page](screenshots/admin_login_page.png)

## Admin Dashboard Page
![Admin Dashboard Page](screenshots/admin_dashboard.png)

## Details Page of a Post
![Details Page of a Post](screenshots/post_details.png)