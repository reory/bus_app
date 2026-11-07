# 🤝 Contributing to Bus App

Thank you for your interest in contributing.

Bus App is a full-stack transit platform built with Django REST Framework, Kivy, Faker, and SQLite. Contributions that improve reliability, testing, usability, performance, and transit simulation features are always welcome.

---

## ⚒️ Getting Started

### Clone the Repository

```bash
git clone https://github.com/reory/bus_app.git
cd bus_app
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Database Migrations

```bash
python manage.py migrate
```

---

## 🚀 Initial Data Setup

Before running the application, initialize the sample transit data.

### Import GTFS Data

```bash
python manage.py import_gtfs
```

### Generate Synthetic Routes and Stops

```bash
python manage.py seed_fake_stops --count 10
```

### Sync Data to the API Layer

```bash
python manage.py sync_gtfs_to_api
```

---

## 🚍 Running the Application

### Start the Backend

```bash
python manage.py runserver
```

### Start the Frontend

```bash
cd frontend
python main.py
```

The Django backend must be running before launching the Kivy application.

---

## 🧩 Contribution Guidelines

Please keep contributions:

- Small and focused
- Well documented
- Consistent with the existing architecture
- Backed by tests where practical
- Aligned with the project's transit and mapping goals

### ✅ Good Contributions

- Bug fixes
- New tests
- Documentation improvements
- UI improvements
- Transit simulation enhancements
- Performance improvements
- Roadmap features

### ❌ Please Avoid

- Large unrelated changes in a single pull request
- Unnecessary dependencies
- Breaking existing functionality
- Major architectural refactors without discussion

---

## 👨🏽‍💻 Development Guidelines

### Backend

Keep business logic within the Django application layer.

When modifying:

- Routes
- Stops
- Real-time tracking
- User features

please ensure API behaviour remains stable.

### Frontend

When modifying the Kivy interface:

- Maintain responsive layouts
- Avoid blocking the UI thread
- Test common user workflows
- Preserve compatibility with backend endpoints

### Transit Data

Changes affecting GTFS imports or synthetic route generation should be tested against a fresh database setup.

---

## 🧪 Testing

Before submitting a pull request, please ensure:

```bash
pytest
```

runs successfully.

Contributors are encouraged to add tests for:

- API endpoints
- GTFS imports
- Data synchronization
- Kivy workflows
- User features
- New roadmap features

---

## 📸 UI Changes

If your contribution changes the user interface, please include screenshots in your pull request.

---

## 🛣️ Roadmap Areas

Contributions are especially welcome in:

- Offline Spatial Caching
- Geospatial Proximity & Geofencing
- WebSocket Push Alerts
- Multi-Stop Journey Planning
- Rust-Powered Schedule Generation
- Transit Analytics Enhancements
- Mapping Improvements

---

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.