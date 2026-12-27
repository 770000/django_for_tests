#!/bin/bash

set -e

echo "Starting deployment..."

cd /opt/students/student2/app

git pull origin main

.venv/bin/pip install -r requirements.txt

.venv/bin/python manage.py migrate

sudo systemctl restart student2.service

echo "Deployment completed!"