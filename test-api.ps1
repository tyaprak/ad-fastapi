# API endpoint ve kimlik bilgileri
$API_URL = "http://localhost:8000/delete-user"
$TOKEN = "mysecrettoken123"

# Test kullanıcı adı
$USERNAME = "test.user"

# İstek gönder
$headers = @{
    "Authorization" = "Bearer $TOKEN"
}

$body = @{
    "username" = $USERNAME
} | ConvertTo-Json

Invoke-RestMethod `
    -Method Post `
    -Uri $API_URL `
    -Headers $headers `
    -ContentType "application/json" `
    -Body $body