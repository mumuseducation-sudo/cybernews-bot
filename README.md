# 🛡️ Cybersecurity News Alerts Bot

A Telegram bot that automatically collects the latest cybersecurity news from trusted RSS feeds and publishes them to a Telegram channel.

## ✨ Features

* 📢 Automatic posting of cybersecurity news
* 🔄 Checks for new articles every few minutes
* 🚫 Prevents duplicate posts
* 📰 Aggregates news from multiple trusted sources
* ⚡ Lightweight and easy to deploy
* 🐍 Built with Python

---

## 📚 News Sources

* The Hacker News
* BleepingComputer
* Krebs on Security
* Dark Reading

Additional RSS feeds can be added by editing `feeds.py`.

---

## 📁 Project Structure

```text
cybernews-bot/
│
├── bot.py
├── feeds.py
├── scheduler.py
├── .env
├── .gitignore
├── requirements.txt
├── posted_articles.json
└── README.md
```

---

## ⚙️ Requirements

* Python 3.10 or later
* Telegram Bot Token
* Telegram Channel

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/cybernews-bot.git
cd cybernews-bot
```

### Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Environment Variables

Create a `.env` file in the project root.

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
CHANNEL_ID=@YourChannelName
CHECK_INTERVAL=15
```

### Variables

| Variable       | Description                             |
| -------------- | --------------------------------------- |
| BOT_TOKEN      | Telegram Bot Token from @BotFather      |
| CHANNEL_ID     | Telegram channel username or numeric ID |
| CHECK_INTERVAL | Minutes between RSS checks              |

---

## ▶️ Run the Bot

```bash
python scheduler.py
```

The bot will:

* Read cybersecurity RSS feeds.
* Publish only new articles.
* Skip duplicate articles.
* Continue checking every configured interval.

---

## 📦 Dependencies

* python-telegram-bot
* feedparser
* python-dotenv
* APScheduler
* aiohttp

---

## 🛠 Customization

To add another RSS feed, edit `feeds.py`:

```python
RSS_FEEDS = [
    "https://example.com/feed",
]
```

---

## 🚀 Deployment

The bot can be deployed on:

* Render
* Railway
* DigitalOcean
* Oracle Cloud Free Tier
* AWS EC2
* Google Cloud VM
* Ubuntu VPS
* Docker

---

## 📌 Future Improvements

* SQLite or PostgreSQL database
* AI-generated article summaries
* Multi-language translation
* CVE filtering
* Threat categorization
* Daily and weekly digests
* Search command
* Admin dashboard
* Docker Compose
* Logging and monitoring

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you find this project useful, please consider giving it a ⭐ on GitHub.
# cybernews-bot
# cybernews-bot
