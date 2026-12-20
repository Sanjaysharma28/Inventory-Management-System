# 📦 Smart Inventory Management System
<!-- 3D Wave & Animated Header Banner -->
<div align="center">
  <img src="https://vercel.app" width="100%" />
</div>

<!-- Animated Typing Subtitle -->
<div align="center">
  <a href="https://git.io">
    <img src="https://demolab.com" alt="Typing SVG" />
  </a>
</div>

<br/>

<!-- 3D Beveled Tech Stack Badges -->
<div align="center">
  <img src="https://shields.io" />
  <img src="https://shields.io" />
  <img src="https://shields.io" />
  <img src="https://shields.io" />
  <img src="https://shields.io" />
</div>

<br/>

---

## 🌟 Overview

> **Smart Inventory Management System** is a full-stack web application engineered with **Python, Django, and Bootstrap 5**. Featuring a sleek dark-mode command center, it enables administrators and warehouse managers to track live stock valuation (`₹`), filter SKUs instantaneously, and monitor customer orders through a clean, modular Django architecture.

---

## ✨ Core Features

<table>
  <tr>
    <td width="50%">
      <h3>📊 Real-Time KPI Engine</h3>
      <p>Automatically computes <b>Total Products</b>, <b>Total Stock Value (₹)</b>, <b>Low Stock Alerts</b>, and <b>Out-of-Stock Items</b> dynamically.</p>
    </td>
    <td width="50%">
      <h3>🔍 Instant Multi-Filter Search</h3>
      <p>Zero-latency filtering by <b>SKU</b>, <b>Product Name</b>, <b>Category</b>, and <b>Stock Status</b> powered by vanilla JavaScript.</p>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>⚡ Interactive Stock Control</h3>
      <p>Add new inventory items via a Bootstrap modal dialog and perform instant <code>+1</code> / <code>-1</code> stock adjustments.</p>
    </td>
    <td width="50%">
      <h3>🔐 Role-Based UI Rendering</h3>
      <p>Dynamic Django template logic tailored for <b>Admin</b> and <b>Manager</b> access levels.</p>
    </td>
  </tr>
</table>

---

## 🏗️ Modular Django Architecture

```text
📦 DjangoProject_1
 ┣ 📂 DjangoProject_1      # Core settings, root URL dispatcher, WSGI/ASGI
 ┣ 📂 Inventory            # Product views, stock calculation logic, app URLs
 ┣ 📂 OrderManagement      # Customer order tracking & dispatch management
 ┣ 📂 Frontend             # Dark-theme Bootstrap 5 templates (index.html)
 ┣ 📜 manage.py            # Django CLI administrative utility
 ┗ 📜 requirements.txt     # Python environment dependencies
```

---

## 🚀 Quick Start Guide

### 1️⃣ Clone the Repository
```bash
git clone https://github.com
cd Inventory-Management-System
```

### 2️⃣ Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Activate (macOS / Linux)
source .venv/bin/activate
```

### 3️⃣ Install Packages & Run Server
```bash
pip install django django-bootstrap5
python manage.py migrate
python manage.py runserver
```

### 4️⃣ Open in Browser
- 🌐 **Inventory Dashboard:** `http://127.0.0`
- 🛠️ **Django Admin Portal:** `http://127.0.0`

---

## 🔮 Roadmap & Future Enhancements

- [x] Responsive Dark-Theme Dashboard & KPI Cards
- [x] Interactive Add/Delete Product Modal & Live Stock Controls
- [ ] Full Django ORM Persistence (`Product` & `Order` Models)
- [ ] REST API Integration with Django REST Framework (DRF)
- [ ] Exportable CSV / PDF Inventory Reports

---

<div align="center">
  <h3>👨‍💻 Developed by Sanjay Sharma R</h3>
  <a href="https://github.com">
    <img src="https://shields.io" />
  </a>
</div>

<!-- 3D Wave Footer -->
<img src="https://vercel.app" width="100%" />

