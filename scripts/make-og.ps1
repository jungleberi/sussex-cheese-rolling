param(
    [string]$In = "assets/img/hero-action.jpg",
    [string]$Out = "assets/img/og-cover.jpg",
    [int]$Width = 1200,
    [int]$Height = 630
)

Add-Type -AssemblyName System.Drawing

$src = [System.Drawing.Image]::FromFile((Resolve-Path $In).Path)
$srcAspect = $src.Width / $src.Height
$targetAspect = $Width / $Height

if ($srcAspect -gt $targetAspect) {
    $cropH = $src.Height
    $cropW = [int][Math]::Round($cropH * $targetAspect)
    $cropX = [int][Math]::Round(($src.Width - $cropW) / 2)
    $cropY = 0
} else {
    $cropW = $src.Width
    $cropH = [int][Math]::Round($cropW / $targetAspect)
    $cropX = 0
    $cropY = [int][Math]::Round(($src.Height - $cropH) * 0.35)
}

$bmp = New-Object System.Drawing.Bitmap($Width, $Height)
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
$g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality

$dest = New-Object System.Drawing.Rectangle(0, 0, $Width, $Height)
$srcRect = New-Object System.Drawing.Rectangle($cropX, $cropY, $cropW, $cropH)
$g.DrawImage($src, $dest, $srcRect, [System.Drawing.GraphicsUnit]::Pixel)
$g.Dispose()

$encoder = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
$params = New-Object System.Drawing.Imaging.EncoderParameters(1)
$params.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, [long]88)
$bmp.Save($Out, $encoder, $params)

Write-Output "Saved $Out ($Width x $Height)"
$bmp.Dispose()
$src.Dispose()
