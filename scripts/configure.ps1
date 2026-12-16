param(
    [Parameter(Mandatory = $true, HelpMessage = "Your exact GitHub username (e.g. Amirhosein-Rabei)")]
    [string]$GitHubUsername,

    [Parameter(Mandatory = $false, HelpMessage = "Optional path to your Resume PDF to copy into assets/Amirhosein-Rabei-Resume.pdf")]
    [string]$ResumePdfPath = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$ReadmePath = Join-Path $RepoRoot "README.md"

if (-not (Test-Path -LiteralPath $ReadmePath)) {
    throw "README.md not found at $ReadmePath"
}

$CleanUser = $GitHubUsername.Trim().TrimStart('@')
$Content = Get-Content -LiteralPath $ReadmePath -Raw -Encoding UTF8
$Updated = $Content -replace '__GITHUB_USERNAME__', $CleanUser
Set-Content -LiteralPath $ReadmePath -Value $Updated -Encoding UTF8 -NoNewline

Write-Host "[OK] Updated README.md links for GitHub user: $CleanUser" -ForegroundColor Green

if ($ResumePdfPath -and (Test-Path -LiteralPath $ResumePdfPath)) {
    $DestPdf = Join-Path $RepoRoot "assets\Amirhosein-Rabei-Resume.pdf"
    Copy-Item -LiteralPath $ResumePdfPath -Destination $DestPdf -Force
    Write-Host "[OK] Copied Resume PDF to assets/Amirhosein-Rabei-Resume.pdf" -ForegroundColor Green
}
