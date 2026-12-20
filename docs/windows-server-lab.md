# Windows Server infrastructure lab

An isolated Hyper-V practice environment for Windows Server administration. All names below are generic demonstration names; no production configurations are included.

## Lab design

```mermaid
flowchart LR
  U[Windows client] --> DC[DC01: AD DS / DNS]
  U --> FS[FS01: SMB shares]
  DC --> FS
  GPO[Group Policy] --> U
  GPO --> FS
```

## Practice scenarios

- Build and prepare a Windows Server VM; configure network, updates and base services.
- Deploy AD DS and DNS; create organizational units, users and role-based security groups.
- Join client and file servers to the domain and validate name resolution.
- Establish SMB shares with separate read and modify groups and least-privilege NTFS ACLs.
- Design GPO-based drive mappings, logon policies and administrative baselines.
- Plan DFS namespaces and replication, then validate access and replication in an isolated lab.

## Validation checklist

- Domain join and DNS resolution succeed.
- Read-only user cannot create or modify files; modify user can.
- GPO applies on the targeted test OU; inspect `gpresult /r`.
- ACL inheritance and exceptions are documented.
- DFS replication health and recovery are tested before rollout.

This is a lab design and learning record, not a production deployment guide or claim that all scenarios have been completed.
