<#
.SYNOPSIS
PowerShell runner for standalone skill repository dat-survey-design-likert-analysis.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dat-survey-design-likert-analysis'
)

$ErrorActionPreference = 'Stop'
$SkillId = '213'
$SkillSlug = 'dat-survey-design-likert-analysis'
$RepoUrl = 'https://github.com/vbc-official/dat-survey-design-likert-analysis.git'

$RequiredInputs = @(
    @{ Field = 'Research Objective'; Detail = 'Decisions the survey will inform and target respondent population.' },
    @{ Field = 'Draft Questions or Raw Responses'; Detail = 'Proposed survey items or exported CSV of respondent answers.' },
    @{ Field = 'Scale Definition'; Detail = 'Likert scale points (1-5, 1-7) or NPS (0-10) and any reverse-coded items.' },
    @{ Field = 'Comparison Segments'; Detail = 'Subgroups to compare (e.g., plan tier, tenure, region).' }
)
$Checklist = @(
    'Bias-audited survey questionnaire (or data cleaning log for existing responses).',
    'Item-by-item summary table (n, distribution %, Top-2-Box %, median, mean, 95% CI).',
    'Statistically tested subgroup comparison table with low-n warnings.',
    'Prioritized action summary linking quantitative gaps to qualitative themes.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Designing Unbiased Surveys and Analyzing Likert-Scale Results'
            Category = 'Data Analytics & Spreadsheets'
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
