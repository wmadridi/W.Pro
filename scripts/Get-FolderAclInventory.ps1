#Requires -Version 5.1
<#
.SYNOPSIS
Creates a read-only CSV inventory of accessible directory ACL entries.
.DESCRIPTION
Demonstration script for an authorized lab. It never changes ACLs or attempts
to bypass access denied errors. Reparse-point directories are not traversed.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$RootPath,
    [Parameter(Mandatory)][string]$OutputCsv
)

$root = Get-Item -LiteralPath $RootPath -ErrorAction Stop
if (-not $root.PSIsContainer) { throw 'RootPath must be a directory.' }
if ($root.Attributes -band [IO.FileAttributes]::ReparsePoint) {
    throw 'RootPath must not be a reparse point.'
}

$queue = [System.Collections.Generic.Queue[System.IO.DirectoryInfo]]::new()
$queue.Enqueue($root)

& {
    while ($queue.Count -gt 0) {
        $dir = $queue.Dequeue()
        try {
            $acl = Get-Acl -LiteralPath $dir.FullName -ErrorAction Stop
            foreach ($ace in $acl.Access) {
                [pscustomobject]@{
                    Path = $dir.FullName
                    Owner = $acl.Owner
                    InheritanceDisabled = $acl.AreAccessRulesProtected
                    Identity = $ace.IdentityReference.Value
                    Rights = $ace.FileSystemRights.ToString()
                    AccessType = $ace.AccessControlType.ToString()
                    Inherited = $ace.IsInherited
                    Error = ''
                }
            }
        } catch {
            [pscustomobject]@{
                Path = $dir.FullName
                Owner = ''
                InheritanceDisabled = ''
                Identity = ''
                Rights = ''
                AccessType = ''
                Inherited = ''
                Error = $_.Exception.Message
            }
        }

        try {
            foreach ($child in (Get-ChildItem -LiteralPath $dir.FullName -Directory -Force -ErrorAction Stop)) {
                if (-not ($child.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                    $queue.Enqueue($child)
                }
            }
        } catch {
            Write-Warning "Unable to enumerate children of $($dir.FullName): $($_.Exception.Message)"
        }
    }
} | Export-Csv -LiteralPath $OutputCsv -NoTypeInformation -Encoding UTF8
