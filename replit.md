# Overview

This is a pipe cutting optimization web application built with Flask. The application helps users find the most efficient ways to cut stock pipes into predefined sizes (2000mm, 2500mm, 3000mm, 1440mm, 1140mm, 940mm) while minimizing waste. Users input their stock pipe length and receive optimized cutting combinations ranked by least waste and maximum piece utilization.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Web Framework
- **Flask-based web application** with a simple two-route structure
- **Template-based rendering** using Jinja2 templates for HTML generation
- **Bootstrap dark theme** for consistent, responsive UI styling

## Core Optimization Logic
- **Brute-force algorithm** implemented in `pipe_optimizer.py` using itertools.product
- **Combinatorial search** that examines all possible combinations of cuts within stock length constraints
- **Multi-criteria sorting** prioritizing minimal waste first, then maximum piece count

## Application Structure
- **Main application** (`app.py`) handles web routes and form processing
- **Optimization engine** (`pipe_optimizer.py`) contains the core cutting algorithm
- **Entry point** (`main.py`) serves as the application launcher
- **Template system** with separate pages for input form and results display

## Data Flow
- **Form-based input** collection for stock length and result count preferences
- **Server-side validation** with flash message feedback for invalid inputs
- **Predefined size constraints** hardcoded as [2000, 2500, 3000, 1440, 1140, 940] mm
- **Structured result formatting** for web display with waste calculations

## UI/UX Design
- **Dark theme interface** using Bootstrap agent theme
- **Font Awesome icons** for visual enhancement
- **Responsive design** with mobile-friendly layouts
- **Alert system** for user feedback and error handling

# External Dependencies

## Frontend Dependencies
- **Bootstrap Agent Dark Theme** - CSS framework for responsive design and dark theme styling
- **Font Awesome 6.4.0** - Icon library for UI enhancement
- **CDN-hosted resources** for external CSS and JavaScript libraries

## Backend Dependencies
- **Flask** - Python web framework for routing and template rendering
- **Python itertools** - Built-in module for combinatorial operations in optimization algorithm

## Environment Configuration
- **Environment-based secret key** with fallback to development key for session management
- **No database dependencies** - application operates entirely with in-memory calculations