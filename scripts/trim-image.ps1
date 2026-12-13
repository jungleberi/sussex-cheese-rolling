param(
    [Parameter(Mandatory = $true)][string]$In,
    [Parameter(Mandatory = $true)][string]$Out,
    [int]$MaxWidth = 1800,
    [int]$Quality = 88
)

Add-Type -AssemblyName System.Drawing

$inputPath = (Resolve-Path $In).Path
$bmp = [System.Drawing.Bitmap]::FromFile($inputPath)
$w = $bmp.Width
$h = $bmp.Height

function Test-WhiteRow([int]$y) {
    for ($x = 0; $x -lt $w; $x += 24) {
        $c = $bmp.GetPixel($x, $y)
        if ($c.R -lt 244 -or $c.G -lt 244 -or $c.B -lt 244) { return $false }
    }
    return $true
}

function Test-WhiteColumn([int]$x) {
    for ($y = 0; $y -lt $h; $y += 24) {
        $c = $bmp.GetPixel($x, $y)
        if ($c.R -lt 244 -or $c.G -lt 244 -or $c.B -lt 244) { return $false }
    }
    return $true
}

$top = 0
while ($top -lt ($h - 2) -and (Test-WhiteRow $top)) { $top++ }
$bottom = $h - 1
while ($bottom -gt $top -and (Test-WhiteRow $bottom)) { $bottom-- }
$left = 0
while ($left -lt ($w - 2) -and (Test-WhiteColumn $left)) { $left++ }
$right = $w - 1
while ($right -gt $left -and (Test-WhiteColumn $right)) { $right-- }

$cropW = $right - $left + 1
$cropH = $bottom - $top + 1
$rect = New-Object System.Drawing.Rectangle($left, $top, $cropW, $cropH)
$crop = $bmp.Clone($rect, $bmp.PixelFormat)

$targetW = [Math]::Min($MaxWidth, $cropW)
$targetH = [int][Math]::Round($cropH * $targetW / $cropW)
$resized = New-Object System.Drawing.Bitmap($targetW, $targetH)
$graphics = [System.Drawing.Graphics]::FromImage($resized)
$graphics.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
$graphics.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
$graphics.DrawImage($crop, 0, 0, $targetW, $targetH)
$graphics.Dispose()

$encoder = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$encoderParams = New-Object System.Drawing.Imaging.EncoderParameters(1)
$encoderParams.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]$Quality)
$resized.Save($Out, $encoder, $encoderParams)

Write-Output "Cropped $($w)x$($h) -> $($cropW)x$($cropH); saved $targetW x $targetH JPEG to $Out"

$resized.Dispose()
$crop.Dispose()
$bmp.Dispose()
