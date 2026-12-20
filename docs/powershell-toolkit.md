# PowerShell infrastructure audit toolkit

A public, read-only demonstration of collecting folder permissions for administrator review.

## Purpose

Inventory ACL inheritance and explicitly assigned permissions to support investigation and migration preparation. The demo does not grant, revoke, or modify access.

## Example

```powershell
.\scripts\Get-FolderAclInventory.ps1 -RootPath 'C:\LabData' -OutputCsv '.\acl-inventory.csv'
```

Run only against a lab or a directory you are authorized to inspect. Reports can include account names and access information; keep the resulting CSV private. This demonstration does not compute effective access across group memberships, nor does it include SMB share permissions.

[Source script](../scripts/Get-FolderAclInventory.ps1)
