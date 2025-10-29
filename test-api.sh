#!/bin/bash

# API endpoint ve kimlik bilgileri
API_URL="http://localhost:8000/delete-user"
TOKEN="mysecrettoken123"

# Test kullanıcı adı
USERNAME="test.user"

# İstek gönder
curl -X POST "$API_URL" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"$USERNAME\"}"

# Alternatif olarak Windows PowerShell komutu:
# Invoke-RestMethod -Method Post -Uri $API_URL `
#   -Headers @{Authorization="Bearer $TOKEN"} `
#   -ContentType "application/json" `
#   -Body "{`"username`": `"$USERNAME`"}"