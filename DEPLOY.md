# Deployment Guide

## Option 1: Netlify (Free, Recommended)

The web version is a single static HTML file — no server needed.

### Via Netlify UI (easiest)

1. Push this repo to GitHub
2. Go to [app.netlify.com](https://app.netlify.com)
3. Click "Add new site" → "Import an existing project"
4. Connect your GitHub repo
5. Build settings are auto-detected from `netlify.toml`:
   - Publish directory: `web/static`
   - No build command needed
6. Click "Deploy site"

Your app will be live at `https://<your-site>.netlify.app`

### Via Netlify CLI

```bash
# Install
npm install -g netlify-cli

# Deploy (from project root)
netlify deploy --dir=web/static --prod
```

### Via drag-and-drop

1. Go to [app.netlify.com/drop](https://app.netlify.com/drop)
2. Drag the `web/static` folder onto the page
3. Done — instant deploy

---

## Option 2: VPS (DigitalOcean, Linode, etc.)

For the VPS route, you can either serve the static file with nginx, or run the Flask backend.

### A) Static file with nginx (simplest)

```bash
# On your VPS
sudo apt update && sudo apt install -y nginx

# Copy the static file
sudo cp web/static/index.html /var/www/html/index.html

# nginx is already configured to serve /var/www/html by default
# Visit http://your-vps-ip
```

### B) Flask backend (if you want server-side features later)

```bash
# On your VPS
sudo apt update && sudo apt install -y python3 python3-pip python3-venv nginx

# Clone your repo
git clone https://github.com/your-user/poker_DGS.git
cd poker_DGS

# Set up Python env
python3 -m venv venv
source venv/bin/activate
pip install flask gunicorn

# Test it
gunicorn -b 127.0.0.1:8000 web.app:app

# Set up systemd service
sudo tee /etc/systemd/system/poker-trainer.service << 'EOF'
[Unit]
Description=Poker DGS Trainer
After=network.target

[Service]
User=www-data
WorkingDirectory=/home/your-user/poker_DGS
ExecStart=/home/your-user/poker_DGS/venv/bin/gunicorn -b 127.0.0.1:8000 web.app:app
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl enable --now poker-trainer

# Configure nginx as reverse proxy
sudo tee /etc/nginx/sites-available/poker-trainer << 'EOF'
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
EOF

sudo ln -s /etc/nginx/sites-available/poker-trainer /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx

# Optional: add HTTPS with Let's Encrypt
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

---

## Quick comparison

| | Netlify | VPS (static) | VPS (Flask) |
|---|---|---|---|
| Cost | Free | ~$5/mo | ~$5/mo |
| Setup time | 2 min | 10 min | 30 min |
| HTTPS | Automatic | Manual (certbot) | Manual (certbot) |
| Maintenance | None | OS updates | OS + app updates |
| Custom domain | Yes (free) | Yes | Yes |
| Server-side logic | No | No | Yes |

For this app, **Netlify is the best choice** — it's free, zero maintenance, and the app is fully client-side.
