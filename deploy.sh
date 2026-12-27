#!/bin/bash

set -e

echo "Starting deployment..."

cd /opt/students/student4/app

git pull origin main

.venv/bin/pip install -r requirements.txt

.venv/bin/python manage.py migrate

sudo systemctl restart student4.service

echo "Deployment completed!"