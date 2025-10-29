param (
    [Parameter(Mandatory = $true)]
    [string]$Username
)

Import-Module ActiveDirectory

try {
    Remove-ADUser -Identity $Username -Confirm:$false
    Write-Output "Kullanıcı '$Username' başarıyla silindi."
    exit 0
}
catch {
    Write-Error "Hata oluştu: $_"
    exit 1
}
