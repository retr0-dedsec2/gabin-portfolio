<#
.SYNOPSIS
    AVEN GROWTH ENGINE — automatisation Instagram (@aven.veyr) via agent-browser.

.DESCRIPTION
    Utilise ton propre navigateur (session persistante) pour automatiser la
    publication de Reels, la collecte de statistiques et le suivi des DM "SEEK".

    Commandes :
      doctor   Vérifie l'installation d'agent-browser
      login    Ouvre Instagram en mode visible pour te connecter (session sauvegardée)
      plan     Affiche le plan de 3 Reels du jour (plan.json)
      publish  Publie un Reel (vidéo + légende) avec validation humaine avant Share
      stats    Récupère vues / likes / commentaires des derniers Reels -> data/stats.json
      dm       Liste les conversations contenant "SEEK" (lecture seule)

.EXAMPLE
    .\aven.ps1 login
    .\aven.ps1 plan
    .\aven.ps1 publish -Video "C:\videos\ferrari.mp4" -Id d1r1
    .\aven.ps1 publish -Video "clip.mp4" -Caption "Ma légende..." -Auto
    .\aven.ps1 stats
    .\aven.ps1 dm

.NOTES
    Validation humaine par défaut : le script s'arrête avant le clic "Share".
    -Auto saute cette étape (publication automatique complète).
#>
[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [ValidateSet("help", "doctor", "login", "plan", "publish", "stats", "dm", "schedule")]
    [string]$Command = "help",

    [string]$Video,
    [string]$Id,
    [string]$Caption,
    [int]$Day = -1,
    [int]$Max = 10,
    [switch]$Auto
)

$ErrorActionPreference = "Continue"
# UTF-8 pour l'affichage (accents / emojis)
try {
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    $OutputEncoding = [System.Text.Encoding]::UTF8
} catch { }
$Root = $PSScriptRoot
$Data = Join-Path $Root "data"
$PlanFile = Join-Path $Root "plan.json"
$StateFile = Join-Path $Data "state.json"
$StatsFile = Join-Path $Data "stats.json"
$PubLog = Join-Path $Data "publications.json"
$Account = "aven.veyr"

if (-not (Test-Path $Data)) { New-Item -ItemType Directory -Path $Data | Out-Null }

# ---------------------------------------------------------------- helpers ---

$script:Base = @("--session-name", "aven")
$script:LastExit = 0

function AB {
    [CmdletBinding()]
    param(
        [switch]$Headed,
        [switch]$Quiet,
        [switch]$NoCapture,
        [Parameter(ValueFromRemainingArguments = $true)][string[]]$Rest
    )
    $a = [System.Collections.Generic.List[string]]::new()
    if ($Headed) { $a.Add("--headed") }
    foreach ($x in $script:Base) { $a.Add($x) }
    foreach ($x in $Rest) { $a.Add($x) }
    if (-not $Quiet) { Write-Host ("  > agent-browser " + ($a -join ' ')) -ForegroundColor DarkGray }
    if ($NoCapture) {
        # Ne pas capturer la sortie : au 1er lancement d'un navigateur visible,
        # Chrome hérite des handles et la capture bloquerait indéfiniment.
        & agent-browser @a
        $script:LastExit = $LASTEXITCODE
        return ""
    }
    $out = & agent-browser @a
    $script:LastExit = $LASTEXITCODE
    $text = (($out | ForEach-Object { "$_" }) -join "`n").Trim()
    if (-not $Quiet -and $text) { Write-Host ("  " + $text) -ForegroundColor DarkGray }
    return $text
}

# Cherche une référence @eN dans un snapshot -i selon un motif (rôle/texte)
function Find-Ref {
    param([string]$Pattern)
    $snap = AB -Quiet snapshot -i -c
    foreach ($line in ($snap -split "`r?`n")) {
        if ($line -match '^\s*(@e\d+)\s') {
            $ref = $Matches[1]
            if (($line -replace '^ *@e\d+\s*', '') -match $Pattern) { return $ref }
        }
    }
    return $null
}

function Click-TextAny {
    param([string[]]$Candidates, [switch]$Exact)
    foreach ($c in $Candidates) {
        $a = @("find", "text", $c, "click")
        if ($Exact) { $a += "--exact" }
        $null = AB -Quiet @a
        if ($script:LastExit -eq 0) { return $c }
        $a = @("find", "text", $c, "click", "--exact")
        $null = AB -Quiet @a
        if ($script:LastExit -eq 0) { return $c }
    }
    return $null
}

function Click-RoleAny {
    param([string]$Role, [string[]]$Names)
    foreach ($n in $Names) {
        $null = AB -Quiet find role $Role click --name $n
        if ($script:LastExit -eq 0) { return $n }
    }
    return $null
}

# Attend qu'un des textes apparaisse dans la page (sondage court, via eval -b)
function Wait-Contains {
    param([string[]]$Needles, [int]$Seconds = 30)
    $end = (Get-Date).AddSeconds($Seconds)
    while ((Get-Date) -lt $end) {
        foreach ($n in $Needles) {
            $js = "document.body.innerText.toLowerCase().includes(" + (ConvertTo-Json $n.ToLower()) + ")"
            $b64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($js))
            $r = AB -Quiet eval -b $b64
            if ($script:LastExit -eq 0 -and "$r" -match 'true') { return $n }
        }
        Start-Sleep -Milliseconds 900
    }
    return $null
}

function Save-State {
    $null = AB -Quiet state save $StateFile
    if (Test-Path $StateFile) { Write-Host "  Session sauvegardée : $StateFile" -ForegroundColor Green }
}

# innerText renvoyé par eval est parfois JSON-encodé ("...\n...") : on décode
function Get-InnerText {
    $raw = ABEval 'document.body.innerText'
    if (-not $raw) { return "" }
    try { return ("$raw" | ConvertFrom-Json) } catch { return "$raw" }
}

# eval via base64 : évite que Windows/PowerShell mangle les guillemets des JS.
# Les JS sont écrits entre guillemets simples côté PowerShell, avec des
# template literals (`...`) côté JavaScript : aucun backslash à échapper.
function ABEval {
    param([string]$Js)
    $b64 = [Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($Js))
    $r = AB -Quiet eval -b $b64
    if ($script:LastExit -ne 0 -or "$r" -match '(?i)evaluation error') { return "" }
    return $r
}

# Redémarre la session en mode fenêtre visible (--headed est ignoré si le
# daemon tourne déjà en headless)
function Restart-Headed {
    $null = AB -Quiet -NoCapture close
    Start-Sleep -Milliseconds 1500
}

function Test-LoggedIn {
    if ((AB -Quiet get url) -match '(?i)/accounts/login') { return $false }
    $links = ABEval 'document.querySelectorAll(`a[href*="accounts/login"]`).length'
    if ("$links" -match '^[1-9]') { return $false }
    $t = Get-InnerText
    if (-not $t) { return $false }
    if ($t -match "(?im)^\s*(se connecter|log in|sign up|s['’]inscrire)\s*$") { return $false }
    if ($t -match '(?i)(log in to instagram|se connecter à instagram)') { return $false }
    if ($t -match "(?i)(n.est pas disponible|isn.t available|create an account|cr[eé]ez un compte)") { return $false }
    return $true
}

function Read-Plan {
    if (-not (Test-Path $PlanFile)) { throw "plan.json introuvable : $PlanFile" }
    Get-Content $PlanFile -Raw -Encoding utf8 | ConvertFrom-Json
}

function Get-DayPlan {
    param($Plan, [int]$DayNum)
    if ($DayNum -lt 1) {
        $start = [datetime]::ParseExact($Plan.startDate, 'yyyy-MM-dd', $null)
        $DayNum = ((Get-Date) - $start).Days + 1
    }
    $found = $Plan.days | Where-Object { $_.day -eq $DayNum }
    if (-not $found) { throw "Jour $DayNum hors du plan (1 à $($Plan.days.Count))" }
    return $found
}

function Show-PlanDay {
    param($DayPlan, $Plan)
    Write-Host ""
    Write-Host "  JOUR $($DayPlan.day) — $($Plan.account) — objectif : $($Plan.goal)" -ForegroundColor Cyan
    Write-Host ("  " + ("-" * 70)) -ForegroundColor DarkGray
    $i = 0
    foreach ($s in $DayPlan.slots) {
        $i++
        $slotTime = $Plan.dailySlots[$i - 1]
        Write-Host ""
        Write-Host "  REEL $i ($($s.type)) — $($s.title)  [$slotTime]  id=$($s.id)" -ForegroundColor Yellow
        Write-Host "  Vidéo : $($s.video) — $($s.duration)s"
        Write-Host "  Textes à l'écran :" -ForegroundColor White
        foreach ($o in $s.overlays) { Write-Host "    $($o.time)  $($o.text)" }
        Write-Host "  Description :" -ForegroundColor White
        foreach ($line in ($s.caption -split "`n")) { Write-Host "    $line" }
    }
    Write-Host ""
    Write-Host "  Publication : .\aven.ps1 publish -Video <fichier> -Id <id>" -ForegroundColor Green
    Write-Host ""
}

function Add-JsonLog {
    param([string]$File, [hashtable]$Entry)
    $list = @()
    if (Test-Path $File) {
        try { $list = @(Get-Content $File -Raw -Encoding utf8 | ConvertFrom-Json) } catch { $list = @() }
    }
    $list += [pscustomobject]$Entry
    Set-Content -Path $File -Value ($list | ConvertTo-Json -Depth 6) -Encoding utf8
}

# ------------------------------------------------------------- commandes ----

function Cmd-Doctor {
    Write-Host "`n  Diagnostic agent-browser`n" -ForegroundColor Cyan
    $v = AB -Quiet --version
    if ($script:LastExit -ne 0 -or -not $v) {
        Write-Host "  agent-browser introuvable : npm i -g agent-browser && agent-browser install" -ForegroundColor Red
        return
    }
    Write-Host "  Version : $v" -ForegroundColor Green
    $null = AB -Quiet open "https://example.com"
    $title = AB -Quiet get title
    $null = AB -Quiet close
    if ($script:LastExit -eq 0 -and $title) {
        Write-Host "  Navigateur OK (test de rendu : $title)" -ForegroundColor Green
        if (Test-Path $StateFile) { Write-Host "  Session Instagram sauvegardée : $StateFile" -ForegroundColor Green }
        Write-Host "`n  Prêt. Étape suivante : .\aven.ps1 login`n" -ForegroundColor Cyan
    } else {
        Write-Host "  Échec du lancement du navigateur — essaie : agent-browser doctor`n" -ForegroundColor Red
    }
}

function Cmd-Login {
    Write-Host "`n  Ouverture d'Instagram (fenêtre visible)..." -ForegroundColor Cyan
    Restart-Headed
    #Attention : ne pas capturer la sortie de la 1re commande qui lance Chrome
    AB -NoCapture -Headed open "https://www.instagram.com/"
    Start-Sleep -Seconds 3
    Write-Host "  Connecte-toi dans la fenêtre du navigateur, puis appuie sur Entrée ici." -ForegroundColor Yellow
    Read-Host "  Prêt ?" | Out-Null
    if (-not (Test-LoggedIn)) {
        Write-Host "  Toujours déconnecté — relance .\aven.ps1 login" -ForegroundColor Red
        $null = AB -Quiet -NoCapture close
        exit 1
    }
    Save-State
    Write-Host "  Connecté en tant que @$Account (session persistante)." -ForegroundColor Green
    $null = AB -Quiet -NoCapture close
}

function Cmd-Plan {
    $plan = Read-Plan
    $day = Get-DayPlan -Plan $plan -DayNum $Day
    Show-PlanDay -DayPlan $day -Plan $plan
}

function Cmd-Publish {
    # Les vidéos générées par tools/make_videos.py portent l'id du plan :
    # .\aven.ps1 publish -Id d1r1 suffit si videos\d1r1.mp4 existe.
    if (-not $Video -and $Id) {
        $generated = Join-Path $Root "videos\$Id.mp4"
        if (Test-Path $generated) { $Video = $generated }
    }
    if (-not $Video) { throw "Indique -Video <chemin vers le fichier mp4/mov>" }
    if (-not (Test-Path $Video)) { throw "Fichier introuvable : $Video" }
    $Video = (Resolve-Path $Video).Path

    $plan = $null
    try { $plan = Read-Plan } catch { }
    $slot = $null
    if ($Id -and $plan) {
        foreach ($d in $plan.days) {
            $slot = $d.slots | Where-Object { $_.id -eq $Id } | Select-Object -First 1
            if ($slot) { break }
        }
        if (-not $slot) { throw "Aucun Reel d'id '$Id' dans plan.json" }
        if (-not $Caption) { $Caption = $slot.caption }
    }
    if (-not $Caption) { throw "Indique -Id (depuis le plan) ou -Caption" }

    Write-Host "`n  PUBLICATION REEL — @$Account" -ForegroundColor Cyan
    if ($slot) {
        Write-Host "  $($slot.title) ($($slot.type), $($slot.duration)s)" -ForegroundColor Yellow
        Write-Host "  Textes à ajouter dans Instagram :" -ForegroundColor White
        foreach ($o in $slot.overlays) { Write-Host "    $($o.time)  $($o.text)" }
    }

    Restart-Headed
    # Même remarque : appel nu, sans capture de sortie (lancement de Chrome)
    AB -NoCapture -Headed open "https://www.instagram.com/reel/create/flow/"
    Start-Sleep -Seconds 3
    if (-not (Test-LoggedIn)) {
        throw "Non connecté — lance d'abord : .\aven.ps1 login"
    }

    # 1) upload de la vidéo -------------------------------------------------
    $uploaded = $false
    $ref = Find-Ref 'type="file"'
    if ($ref) {
        $null = AB -Quiet upload $ref $Video
        if ($script:LastExit -eq 0) { $uploaded = $true }
    }
    if (-not $uploaded) {
        $null = AB -Quiet find first 'input[type="file"]' upload $Video
        if ($script:LastExit -eq 0) { $uploaded = $true }
    }
    if (-not $uploaded) {
        # sinon : bouton "Select files" visible -> on tente via le ref trouvé
        $btn = Find-Ref '(?i)(select files|sélectionner|choisir des fichiers|parcourir)'
        if ($btn) {
            $null = AB -Quiet upload $btn $Video
            if ($script:LastExit -eq 0) { $uploaded = $true }
        }
    }
    if (-not $uploaded) {
        Write-Host "  ⚠ Upload automatique impossible (interface Instagram)." -ForegroundColor Yellow
        $null = AB screenshot (Join-Path $Data "debug-upload.png")
        Read-Host "  Sélectionne TA vidéo manuellement dans le navigateur, puis Entrée" | Out-Null
    }

    # 2) avancer jusqu'à l'écran légende / Partager --------------------------
    for ($i = 0; $i -lt 4; $i++) {
        $waited = Wait-Contains -Needles @("write a caption", "écrivez une légende", "add a title", "partager", "share") -Seconds 12
        if ($waited) { break }
        $next = Click-TextAny @("Next", "Suivant")
        if (-not $next) { $next = Click-RoleAny -Role button -Names @("Next", "Suivant") }
        if (-not $next) { break }
        Start-Sleep -Seconds 2
    }

    # 3) légende -------------------------------------------------------------
    $filled = $false
    $ta = $null
    $null = AB -Quiet find first "textarea" fill $Caption
    if ($script:LastExit -eq 0) { $filled = $true }
    if (-not $filled) {
        $ta = Find-Ref 'textarea|contenteditable'
        if ($ta) {
            $null = AB -Quiet fill $ta $Caption
            if ($script:LastExit -eq 0) { $filled = $true }
        }
    }
    if (-not $filled) {
        $ta = Find-Ref 'textbox|textarea'
        if ($ta) {
            $null = AB -Quiet focus $ta
            $null = AB -Quiet keyboard inserttext $Caption
            $filled = ($script:LastExit -eq 0)
        }
    }
    if ($filled) { Write-Host "  Légende insérée." -ForegroundColor Green }
    else {
        Write-Host "  ⚠ Légende non insérée automatiquement — colle-la manuellement." -ForegroundColor Yellow
        Read-Host "  Presse Entrée quand c'est fait" | Out-Null
    }

    # 4) validation humaine --------------------------------------------------
    $shot = Join-Path $Data "preview-publish.png"
    $null = AB -Quiet screenshot $shot
    Write-Host "  Aperçu sauvegardé : $shot" -ForegroundColor DarkGray

    if (-not $Auto) {
        Write-Host "`n  ⏸ VALIDATION — vérifie la fenêtre du navigateur (légende, texte, musique)." -ForegroundColor Yellow
        $rep = Read-Host "  Entrée = publier maintenant, q = annuler"
        if ($rep -match '^(q|Q)') { Write-Host "  Publication annulée." -ForegroundColor Red; return }
    }

    # 5) partage -------------------------------------------------------------
    $share = Click-TextAny @("Share", "Partager", "Publier")
    if (-not $share) { $share = Click-RoleAny -Role button -Names @("Share", "Partager", "Publier") }
    if (-not $share) {
        $null = AB screenshot (Join-Path $Data "debug-share.png")
        throw "Bouton Partager introuvable (captures data\debug-share.png). Publie manuellement."
    }
    Start-Sleep -Seconds 4

    $done = Wait-Contains -Needles @("your reel has been shared", "votre reel a été publié", "reel shared") -Seconds 10
    $null = AB screenshot (Join-Path $Data "last-publish.png")

    Add-JsonLog -File $PubLog -Entry @{
        date     = (Get-Date -Format o)
        id       = $Id
        video    = $Video
        auto     = [bool]$Auto
        caption  = $Caption
        shared   = [bool]$done
    }
    Save-State
    if ($done) { Write-Host "`n  ✅ Reel publié !" -ForegroundColor Green }
    else { Write-Host "`n  ⚠ Publie vérifié via data\last-publish.png (statut incertain)." -ForegroundColor Yellow }
    $null = AB -Quiet -NoCapture close
}

function Cmd-Stats {
    Write-Host "`n  Collecte des statistiques de @$Account" -ForegroundColor Cyan
    $null = AB open "https://www.instagram.com/$Account/"
    $null = AB wait --load networkidle
    if (-not (Test-LoggedIn)) { throw "Non connecté — lance : .\aven.ps1 login" }

    $inner = Get-InnerText
    $followers = ""
    if ($inner -match '(?m)([\d.,\sKMB]+)\s*(followers|abonnés|abonnes)') { $followers = $Matches[1].Trim() }
    Write-Host "  Abonnés : $followers" -ForegroundColor Green

    $jsLinks = 'Array.from(new Set(Array.from(document.querySelectorAll(`a[href*="/reels/"],a[href*="/p/"]`)).map(a=>a.href))).slice(0,' + $Max + ').join("\n")'
    $linksRaw = ABEval $jsLinks
    $linksTxt = "$linksRaw"
    try { $linksTxt = $linksTxt | ConvertFrom-Json } catch { }
    $urls = @()
    foreach ($m in [regex]::Matches($linksTxt, 'https://www\.instagram\.com/(reels|p)/[A-Za-z0-9_-]+/?')) { $urls += $m.Value }
    $urls = @($urls | Select-Object -Unique | Select-Object -First $Max)
    if (-not $urls.Count) { throw "Aucun Reel trouvé sur le profil (ou compte non connecté)." }

    $history = @()
    if (Test-Path $StatsFile) {
        try { $history = @(Get-Content $StatsFile -Raw -Encoding utf8 | ConvertFrom-Json) } catch { $history = @() }
    }
    $lastRun = $history | Where-Object { $_.date } | Select-Object -Last 1

    $results = @()
    $n = 0
    foreach ($u in $urls) {
        $n++
        Write-Host "  [$n/$($urls.Count)] $u" -ForegroundColor DarkGray
        $null = AB open $u
        Start-Sleep -Seconds 2
        $null = AB wait --load networkidle
        $t = Get-InnerText
        $num = { param($re) if ($t -match $re) { ($Matches[1] -replace '[^\d,.\u00a0 ]', '').Trim() } else { "" } }

        $views = & $num '(?m)([\d.,\s\u00a0KMB]+)\s*(views?|vues)'
        $likes = & $num '(?m)([\d.,\s\u00a0KMB]+)\s*(likes?|j''aime)'
        $comments = & $num '(?m)([\d.,\s\u00a0KMB]+)\s*(comments?|commentaires)'
        $title = ""
        if ($t -match '(?m)^(.{3,80})$' -and $t) { $title = ($t -split "`r?`n" | Select-Object -First 1) }

        $results += [pscustomobject]@{
            url      = $u
            views    = $views
            likes    = $likes
            comments = $comments
            snippet  = $title
        }
    }

    $run = [pscustomobject]@{
        date      = (Get-Date -Format o)
        account   = $Account
        followers = $followers
        reels     = $results
    }
    $history += $run
    Set-Content -Path $StatsFile -Value ($history | ConvertTo-Json -Depth 6) -Encoding utf8

    Write-Host ""
    Write-Host ("  {0,-16} {1,10} {2,8} {3,10}" -f "REEL", "VUES", "LIKES", "COMMENTS") -ForegroundColor Cyan
    foreach ($r in $results) {
        $label = if ($r.snippet.Length -gt 15) { $r.snippet.Substring(0, 15) } else { $r.snippet }
        if (-not $label) { $label = ($r.url -split '/')[-1].Substring(0, 8) }
        Write-Host ("  {0,-16} {1,10} {2,8} {3,10}" -f $label, $r.views, $r.likes, $r.comments)
    }
    if ($lastRun -and $lastRun.reels) {
        Write-Host ""
        Write-Host "  Évolution depuis $($lastRun.date.Substring(0, 10)) :" -ForegroundColor Yellow
        foreach ($r in $results) {
            $prev = $lastRun.reels | Where-Object { $_.url -eq $r.url } | Select-Object -First 1
            if ($prev -and $prev.views -and $r.views) {
                $a = [double](($prev.views -replace '[^\d.]', '') -replace '\.', '')
                $b = [double](($r.views -replace '[^\d.]', '') -replace '\.', '')
                if ($b -gt $a) { Write-Host ("    +{0} vues  {1}" -f ($b - $a), $r.snippet) -ForegroundColor Green }
            }
        }
    }
    Write-Host "`n  Sauvegardé : $StatsFile`n" -ForegroundColor Green
}

function Cmd-DM {
    Write-Host "`n  Scan des DM pour le mot-clé SEEK — @$Account" -ForegroundColor Cyan
    $null = AB open "https://www.instagram.com/direct/inbox/"
    $null = AB wait --load networkidle
    if (-not (Test-LoggedIn)) { throw "Non connecté — lance : .\aven.ps1 login" }
    Start-Sleep -Seconds 2

    $raw = ABEval 'Array.from(document.querySelectorAll(`a[href*="/direct/t/"]`)).map(a=>a.href+" :: "+a.innerText.replace(/\s+/g," ").trim()).join("\n")'
    $txt = "$raw"
    try { $txt = $txt | ConvertFrom-Json } catch { }
    $found = 0
    foreach ($line in ($txt -split "`r?`n")) {
        if ($line -match '(?i)seek') { Write-Host "  🔵 $line" -ForegroundColor Green; $found++ }
    }
    if ($found -eq 0) {
        Write-Host "  Aucune conversation 'SEEK' détectée dans la liste chargée." -ForegroundColor Yellow
        $null = AB screenshot (Join-Path $Data "dm-inbox.png")
        Write-Host "  Capture : data\dm-inbox.png" -ForegroundColor DarkGray
    } else {
        Write-Host "`n  $found conversation(s) à traiter." -ForegroundColor Green
    }
    Write-Host "  (Lecture seule — aucune réponse envoyée automatiquement.)`n" -ForegroundColor DarkGray
}

function Cmd-Schedule {
    $plan = Read-Plan
    $day = Get-DayPlan -Plan $plan -DayNum $Day
    $pubs = @()
    if (Test-Path $PubLog) {
        try { $pubs = @(Get-Content $PubLog -Raw -Encoding utf8 | ConvertFrom-Json) } catch { $pubs = @() }
    }
    Write-Host "`n  ⏳ Programmateur du jour $($day.day) — créneaux $($plan.dailySlots -join ' / ')`n" -ForegroundColor Cyan

    $i = 0
    foreach ($slot in $day.slots) {
        $i++
        $slotTime = $plan.dailySlots[$i - 1]
        $hm = $slotTime -split ':'
        $target = (Get-Date -Hour ([int]$hm[0]) -Minute ([int]$hm[1]) -Second 0)

        $already = $pubs | Where-Object { $_.id -eq $slot.id } | Select-Object -Last 1
        if ($already) {
            Write-Host "  ✓ $($slot.id) déjà publié ($($already.date)) — ignoré." -ForegroundColor DarkGray
            continue
        }
        if ($target -lt (Get-Date)) {
            $rep = Read-Host "  ⏰ Créneau $slotTime passé pour $($slot.id) ($($slot.title)). Publier maintenant ? (o/n)"
            if ($rep -notmatch '^(o|y|O)') { continue }
        } else {
            Write-Host "  ⏳ Attente du créneau $slotTime — $($slot.title) ($($slot.id))" -ForegroundColor Yellow
            while ((Get-Date) -lt $target) {
                $left = $target - (Get-Date)
                Write-Host "`r  Il reste $([int]$left.TotalMinutes) min $([int]($left.TotalSeconds % 60)) s   " -NoNewline
                Start-Sleep -Seconds 10
            }
            Write-Host ""
        }

        Write-Host ""
        Write-Host "  🔔 CRÉNEAU — $($slot.title) ($($slot.type))" -ForegroundColor Cyan
        Write-Host "  Vidéo : $($slot.video) ($($slot.duration)s)"
        foreach ($o in $slot.overlays) { Write-Host "    $($o.time)  $($o.text)" }
        Write-Host "  Légende prévue :" -ForegroundColor White
        foreach ($line in ($slot.caption -split "`n")) { Write-Host "    $line" }

        $path = Read-Host "  Chemin de la vidéo (Entrée = juste le brief, q = quitter)"
        if ($path -match '^(q|Q)$') { return }
        if ($path) {
            $Video = $path
            $Id = $slot.id
            $Caption = $null
            Cmd-Publish
        } else {
            Write-Host "  Brief affiché — publie manuellement sur Instagram." -ForegroundColor DarkGray
        }
    }
    Write-Host "`n  ✅ Tous les créneaux du jour sont traités.`n" -ForegroundColor Green
}

function Cmd-Help {
    Write-Host @"

  AVEN GROWTH ENGINE — automatisation de @$Account

  .\aven.ps1 doctor             vérifie agent-browser
  .\aven.ps1 login              connexion Instagram (fenêtre visible, session sauvegardée)
  .\aven.ps1 plan               plan des 3 Reels du jour
  .\aven.ps1 plan -Day 3        plan d'un jour précis
  .\aven.ps1 publish -Id d1r1               publie videos\d1r1.mp4 (validation avant Share)
  .\aven.ps1 publish -Video <f> -Id d1r1     publie un autre fichier avec la légende du plan
  .\aven.ps1 publish -Video <f> -Caption "..." -Auto   publication entièrement auto
  .\aven.ps1 stats              vues/likes/commentaires -> data/stats.json (+ évolution)
  .\aven.ps1 dm                 liste les conversations "SEEK" (lecture seule)
  .\aven.ps1 schedule           attend les créneaux 12h/17h/20h et te guide pour publier

  Par défaut, publish s'arrête avant le clic "Partager" pour validation humaine.
  -Auto supprime cette étape (à utiliser une fois les formats stabilisés).

"@ -ForegroundColor Cyan
}

# ------------------------------------------------------------------ main ----

# Important : la toute première commande qui démarre le daemon navigateur ne doit
# PAS avoir sa sortie capturée (Chrome hérite des handles -> blocage). On démarre
# donc le daemon une fois sur about:blank, en appel "nu".
if ($Command -ne "help") {
    AB -Quiet -NoCapture open "about:blank"
}

try {
    switch ($Command) {
        "doctor"  { Cmd-Doctor }
        "login"   { Cmd-Login }
        "plan"    { Cmd-Plan }
        "publish" { Cmd-Publish }
        "stats"   { Cmd-Stats }
        "dm"      { Cmd-DM }
        "schedule"{ Cmd-Schedule }
        default   { Cmd-Help }
    }
} catch {
    Write-Host "`n  ERREUR : $_`n" -ForegroundColor Red
    exit 1
}
