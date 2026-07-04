# start-product-api-no-newrelic.ps1

$projectRoot = "C:\inetpub\wwwroot\product_new"
$venvPath    = "$projectRoot\env"
$python      = "$venvPath\Scripts\python.exe"

& "$venvPath\Scripts\Activate.ps1"

Write-Host "Starting Waitress WITHOUT New Relic..."

& waitress-serve `
    --host=0.0.0.0 `
    --port=8080 `
    --threads=10 `
    product_api.wsgi:application