<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-topical-authority-hub-spoke.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-topical-authority-hub-spoke'
)

$ErrorActionPreference = 'Stop'
$SkillId = '302'
$SkillSlug = 'seo-topical-authority-hub-spoke'
$RepoUrl = 'https://github.com/vbc-official/seo-topical-authority-hub-spoke.git'

$RequiredInputs = @(
    @{ Field = 'Core Pillar Topic'; Detail = 'Broad commercial or strategic subject area where the brand wants to build defensible organic authority.' },
    @{ Field = 'Audience & Expertise Level'; Detail = 'Target reader roles, pain points, and technical sophistication from novice to practitioner.' },
    @{ Field = 'Existing Content Inventory'; Detail = 'Current blog posts, docs, or landing pages related to the topic that can serve as spokes or be merged.' },
    @{ Field = 'Conversion Targets'; Detail = 'Primary product pages, lead magnets, or demo CTAs that each cluster should feed.' }
)
$Checklist = @(
    'Visual or tabular cluster blueprint showing 1 hub URL, all spoke URLs, target keywords, and search intents.',
    'Internal linking matrix specifying source URL, destination URL, and recommended anchor text.',
    'Phased publishing schedule grouped into Sprint 1 (Core Hub + BOFU Spokes) and Sprint 2 (Supporting Spokes).',
    'Confirmation that every existing related URL is either integrated into the cluster or redirected.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building Hub-and-Spoke Topical Authority Content Clusters'
            Category = 'SEO, Content & Copywriting'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
