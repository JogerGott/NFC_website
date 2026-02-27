$dir = "c:\ASCENT\Current Proyects\NFC (Value convertions Merchandise)\NFCwebsite\SmartProfile_Screens"
New-Item -ItemType Directory -Force -Path $dir | Out-Null

Write-Host "Downloading Public View Screen 1..."
curl.exe -L -o "$dir\07_Public_SmartProfile_View.png" "https://lh3.googleusercontent.com/aida/AOfcidWjCLsr_WzKS8_GtnNQ-dZcRuMOuFdJM3nceuQnyEkcq6S1Qu6_WDvbjKLh2SNiv5xJV9JBVDqEcEiqGLZlXsImyqd6XMLt_cHjAjQruZn4dAJ8A9kj6bZy-UrEskb0qQqnBG_TfkM0CH4SXTez0oEYAMVJewHyG0PA0gaVptJDCEUXsMHjzVZc2s2jBMGuriKYScCpUakZ_Bc618kpwXRPtBkXbQr6d3qxoHVwNKIgVSX1jFFWZd14o0o"
curl.exe -L -o "$dir\07_Public_SmartProfile_View.html" "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sX2RlMGY2YzIzMmJkMTQyM2U4NTIzNjk2NzVjNDc3N2U2EgsSBxC42de_hR0YAZIBIwoKcHJvamVjdF9pZBIVQhMzMjU5NDY2OTk1MTI5ODc5ODAz&filename=&opi=89354086"

Write-Host "Downloading Appearance Settings Screen 2..."
curl.exe -L -o "$dir\08_Profile_Appearance_Settings.png" "https://lh3.googleusercontent.com/aida/AOfcidXpdY516WN-VrF_McK2MTnW8UijKcFySrA6j__JAqqx2o9aemVp9CHEUJGdAvPvbLReFlYG3xfhXweUzxp5YA9-RekxUgC_y0EnjGktG6y-F-YibLQmjClCJLxFiQTjbTr5LFPWtD1T__9Aca7HDRGe4SOD1DK8jRsLKHBbdZ4o3wc5xOPkkug2F-UmVvC9qv-gQvumtk_J4FMd6I1KL9CdQUhTQEb2z3VELGFTkFM7Bpzjb3ScNjdYFjs"
curl.exe -L -o "$dir\08_Profile_Appearance_Settings.html" "https://contribution.usercontent.google.com/download?c=CgthaWRhX2NvZGVmeBJ7Eh1hcHBfY29tcGFuaW9uX2dlbmVyYXRlZF9maWxlcxpaCiVodG1sXzM4NjA0NmVlOGE5NzRiNjFiYTg5NjA3NDA1NDlhZTQ2EgsSBxC42de_hR0YAZIBIwoKcHJvamVjdF9pZBIVQhMzMjU5NDY2OTk1MTI5ODc5ODAz&filename=&opi=89354086"

Write-Host "Download Complete."
