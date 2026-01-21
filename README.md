# College Chatbot Web Application

A modern, web-based college assistant chatbot with a beautiful sky blue theme and custom background.

## 🌟 Features

- **Interactive Chat Interface** - Real-time messaging with college assistant
- **Modern UI Design** - Dark theme with sky blue accents
- **Custom Background** - Personalized background image support
- **Responsive Design** - Works on all devices
- **Smooth Animations** - Typing indicators and message transitions

## 💬 Available Commands

- "what are the college fees?" - Get fee information
- "when is the admission deadline?" - Check admission dates
- "how do i apply?" - Application instructions
- "hello" - Friendly greeting
- "kya haal hai" - Hindi greeting

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/college-chatbot.git
cd college-chatbot
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://127.0.0.1:8080
```

## 📁 Project Structure

```
college-chatbot/
├── app.py              # Flask web application
├── Rule.py             # Original chatbot logic
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # HTML template with styling
├── static/
│   └── background.png # Custom background image
└── README.md          # This file
```

## 🎨 Customization

### Changing Background Image

1. Place your image in the `static/` folder
2. Update the CSS in `templates/index.html` to reference your image:
```css
background: url('/static/your-image-name.png');
```

### Modifying Chatbot Responses

Edit the `responses` dictionary in `app.py`:
```python
responses = {
    "your question": "Your answer here",
    # Add more responses
}
```

## 🛠️ Technologies Used

- **Flask** - Web framework
- **HTML5/CSS3** - Frontend structure and styling
- **JavaScript** - Interactive functionality
- **Font Awesome** - Icons

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Contact

Created with ❤️ for college students needing quick information.

---

**Note**: Make sure to add your background image to the `static/` folder before running the application.
