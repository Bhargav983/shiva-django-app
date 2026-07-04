# -------------------------------
# Start Product API with New Relic monitoring (Windows-safe)
# -------------------------------

# 1️⃣ Configuration
$env:NEW_RELIC_LICENSE_KEY = "30b20520e58fbccdd3ce44be055f6324FFFFNRAL"
$env:NEW_RELIC_APP_NAME     = "Product API"
$env:NEW_RELIC_MONITOR_MODE = "true"
$env:NEW_RELIC_LOG          = "stdout"
$env:NEW_RELIC_LOG_LEVEL    = "info"
$env:NEW_RELIC_DEBUG        = "true"

$venvPath = "C:\inetpub\wwwroot\product_new\env"
$python   = "$venvPath\Scripts\python.exe"
$uvicorn  = "$venvPath\Scripts\uvicorn.exe"
$asgiApp  = "product_api.asgi:application"
$bindHost = "0.0.0.0"
$port     = 8080
$workers  = 1  # Windows only supports 1 worker safely

# 2️⃣ Activate virtual environment
& "$venvPath\Scripts\Activate.ps1"

# 3️⃣ Ensure New Relic is installed
& $python -m pip show newrelic > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Installing New Relic Python agent..."
    & $python -m pip install newrelic
}

# 4️⃣ Generate newrelic.ini if it does not exist
$newRelicIni = "C:\inetpub\wwwroot\product_new\newrelic.ini"
if (-not (Test-Path $newRelicIni)) {
    Write-Host "Generating newrelic.ini..."
    & $python -m newrelic.admin generate-config $env:NEW_RELIC_LICENSE_KEY $newRelicIni
    # Update the app name
    (Get-Content $newRelicIni) -replace 'app_name = Python Application', "app_name = $env:NEW_RELIC_APP_NAME" |
        Set-Content $newRelicIni
}




# 6️⃣ Start Uvicorn with New Relic monitoring
Write-Host "Starting Uvicorn with New Relic monitoring..."
& $python -m newrelic.admin run-program $uvicorn $asgiApp --host $bindHost --port $port --workers $workers

Write-Host "Product API started. Monitoring with New Relic enabled."
