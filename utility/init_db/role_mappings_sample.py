"""
role_mappings.py — Mapping from service name patterns to role identifiers.

All patterns are evaluated in order — last match wins.
"""

ROLE_MAPPINGS = {
    "Backup server": "VBRBACKUPSERVER",
    "Backup server (Veeam Software Appliance)": "VEEAMSOFTWAREAPPLIANCE",
    "Veeam Infrastructure Appliance": "VEEAMINFRASTRUCTUREAPPLIANCE",
    "Veeam backup & replication console": "VBRCONSOLE",
    "Web UI and Host Management console PC": "HOSTMANAGEMENTCONSOLE",
    "Web UI PC": "HOSTMANAGEMENTCONSOLE",
    "Host Management console PC": "HOSTMANAGEMENTCONSOLE",
    "Remote access PC": "REMOTEACCESSPC",
    "REST client": "RESTCLIENT",
    "Backup repository": "VBRBACKUPREPOSITORY",
    "Microsoft Windows/Linux-based backup repository": "VBRBACKUPREPOSITORY",
    "On-premises backup repository": "VBRBACKUPREPOSITORY",
    "Backup repository (linux)": "VBRBACKUPREPOSITORYLINUX",
    "Backup repository (microsoft windows)": "VBRBACKUPREPOSITORYWINDOWS",
    "Source backup repository": "VBRBACKUPREPOSITORYSRC",
    "Target backup repository": "VBRBACKUPREPOSITORYDST",
    "Backup repository (source)": "VBRBACKUPREPOSITORYWANACCELERATORSRC",
    "Backup repository (target)": "VBRBACKUPREPOSITORYWANACCELERATORDST",
    "Mount server": "VBRMOUNTSERVER",
    "Mount server running vPower NFS Service": "VBRPOWERNFS",
    "Gateway server" : "VBRGATEWAY",
    "Gateway server working with backup repository": "VBRGATEWAY",
    "Gateway server (Linux)": "VBRGATEWAYLINUX",
    "Gateway server (Microsoft Windows)": "VBRGATEWAYWINDOWS",
    "Gateway server (for on-premises backup repository in case of Veeam Data Cloud Vault) On-premises backup repository": "VBRGATEWAYVEEAMDATACLOUD",
    "Gateway server (for on-premises backup repository in case of Veeam Data Cloud Vault)": "VBRGATEWAYVEEAMDATACLOUD",
    "Gateway server for Veeam Data Cloud Vault": "VBRGATEWAYVEEAMDATACLOUD",
    "NFS backup repository%": "NFSREPOSITORY",
    "Backup proxy%": "VBRBACKUPPROXY",
    "Guest interaction proxy": "VBRGIP",
    "Log shipping server%": "VBRLOGSHIPPING",
    "Tape Server": "TAPESERVER",
    "Tape server (Linux)": "TAPESERVERLINUX",
    "Tape server (Windows)": "TAPESERVERWINDOWS",
    "WAN accelerator (source and target)": "VBRWANACCELERATOR",
    "WAN accelerator (source)": "VBRWANACCELERATORSRC",
    "WAN accelerator (target)": "VBRWANACCELERATORDST",
    "CDP proxy (source)": "VBRCDPPROXYSRC",
    "CDP proxy (target)": "VBRCDPPROXYDST",
    "Cache repository": "VBRCACHEREPOSITORY",
    "Old cache repository": "VBRCACHEREPOSITORYOLD",
    "New cache repository": "VBRCACHEREPOSITORYNEW",
    "Veeam ONE%": "VBRVEEAMONE",
    "Esxi server": "VMWAREESXI",
    "Esxi host": "VMWAREESXI",
    "ESXi CDP (source)": "VMWAREESXICDPSRC",
    "ESXi CDP (target)": "VMWAREESXICDPDST",
    "Vcenter server": "VMWAREVCENTER",
    "vCenter Server CDP (source)": "VMWAREVCENTERCDPSRC",
    "vCenter Server CDP (target)": "VMWAREVCENTERCDPDST",
    "vCenter Server universal CDP (target)": "VMWAREVCENTERCDPDST",
    "Hyper-V host": "HYPERV",
    "Hyper-V Off-host backup proxy": "HYPERVOFFHOSTPROXY",
    "SCVMM": "SCVMM",
    "VM guest OS": "VMGUESTOS",
    "VM guest OS (Linux)": "VMGUESTOSLINUX",
    "VM guest OS (Linux/Unix)": "VMGUESTOSNIX",
    "VM guest OS (Microsoft Windows)": "VMGUESTOSWINDOWS",
    "MS SQL VM guest OS": "VMSQLSERVER",
    "Universal CDP Source": "UNIVERSALDCPSRC",
    "ESXi universal CDP (target)": "VMWAREESXICDPDST",
    "Active Directory Domain Controllers": "MSADDC",
    "NFS share": "NFSSHARE",
    "SMB (CIFS) backup repository (Microsoft Windows)": "SMBSHARE",
    "Veeam Data Cloud Vault (AWS Edition)%": "VEEAMDATACLOUDVAULTAWS",
    "Veeam Data Cloud Vault%azure%": "VEEAMDATACLOUDVAULTAZURE",
    "Dell Data Domain": "DELLDATADOMAIN",
    "HPE StoreOnce": "HPESTOREONCE",
    "Veeam ai assistant%": "VEEAMAI",
    "Veeam update notification server%": "VEEAMUPDATE",
    "Veeam Update Repository%": "VEEAMUPDATE",
    "%vbr.butler.veeam.com%": "VEEAMUPDATE",
    "Veeam signature update server%": "VEEAMUPDATESIGNATURE",
    "Smtp server": "SMTPSERVER",
    "Syslog server": "SYSLOG",
    "Amazon EC2 helper appliance": "AWS",
    "Amazon S3 object storage%": "S3STORAGE",
    "S3 compatible object storage": "S3STORAGE",
    "Smart Object Storage API (SOSAPI) compatible S3 object storage": "S3STORAGE",
    "Instant Recovery to Azure helper appliance": "AZURE",
    "Instant Recovery for Azure helper appliance": "AZURE",
    "Microsoft Azure object storage%": "AZURE",
    "Microsoft Azure proxy appliance": "AZURE",
    "Temporary Azure VMs used to create templates of Instant Recovery to Azure helper appliances": "AZURE",
    "Microsoft Azure storage account%": "AZURE",
    "Amazon S3 CRL distribution points%": "CRL",
    "Google Cloud CRL distribution points%": "CRL",
    "Microsoft Azure CRL distribution points": "CRL",
    "Veeam Update Server CRL distribution points%": "CRL",
    "Veeam Data Cloud Vault CRL distribution points": "CRL",

    # --- added: unambiguous gaps found in VBR13.csv ---
    "Hyper-V server": "HYPERV",
    "Cache repository (Linux)": "VBRCACHEREPOSITORY",
    "Amazon CRL distribution points%": "CRL",
    "Certificate Revocation Lists": "CRL",
    "Microsoft SQL VM guest OS": "VMSQLSERVER",
    "VM guest OS (Windows)": "VMGUESTOSWINDOWS",
    "Backup server (primary or standby)": "VBRBACKUPSERVER",

    # --- TO DECIDE: still unmapped in VBR13.csv (uses = occurrences). Pick a role id and uncomment ---
    # "Alletra 6000/Nimble storage system": "",   # 2x
    # "Alletra 9000": "",   # 4x
    # "Any backup infrastructure component": "",   # 1x
    # "Application Backup Repository": "",   # 1x
    # "Applications on VMs in the virtual lab": "",   # 2x
    # "Archive repository": "",   # 1x
    # "Azure Instance Metadata Service endpoint ( http://169.254.169.254 )": "",   # 1x
    # "Azure restore proxy appliance": "",   # 1x
    # "Azure Windows VM Agent Distribution location ( go.microsoft.com / aka.ms / github.com / objects.githubusercontent.com )": "",   # 1x
    # "Azure Windows VM agent distribution location ( go.microsoft.com / aka.ms / github.com / objects.githubusercontent.com )": "",   # 1x
    # "Backup Server Cluster member": "",   # 2x
    # "Deduplicating appliance": "",   # 2x
    # "Dell PowerMax storage system": "",   # 2x
    # "Dell PowerScale storage system": "",   # 3x
    # "Dell SC Series storage system": "",   # 2x
    # "Dell Unity XT": "",   # 3x
    # "DNS server": "",   # 1x
    # "File server (Windows or Linux)": "",   # 14x
    # "Gmail REST API ( gmail.googleapis.com / accounts.google.com / gstatic.com )": "",   # 1x
    # "Helper appliance": "",   # 10x
    # "Helper host": "",   # 5x
    # "HPE 3PAR StoreServ storage system": "",   # 4x
    # "HPE Alletra 5000": "",   # 2x
    # "HPE Alletra Storage MP B10000": "",   # 4x
    # "IBM Cloud object storage": "",   # 1x
    # "Internet-facing proxy server": "",   # 2x
    # "Key Management System (KMIP) server": "",   # 1x
    # "Microsoft Active Directory VM guest OS": "",   # 3x
    # "Microsoft Azure Resource Manager service ( https://management.azure.com )": "",   # 2x
    # "Microsoft Entra ID ( https://login.microsoftonline.com )": "",   # 2x
    # "Microsoft Entra ID ( login.microsoftonline.com / login.windows.net )": "",   # 1x
    # "Microsoft Exchange 2003/2007 CAS Server": "",   # 1x
    # "Microsoft Exchange 2010/2013/2016/2019 CAS Server": "",   # 1x
    # "Microsoft Graph REST API ( graph.microsoft.com / login.microsoftonline.com )": "",   # 1x
    # "Microsoft SMB3 server (Hyper-V storage)": "",   # 3x
    # "Microsoft SQL Server hosting the Veeam Backup & Replication configuration database": "",   # 1x
    # "NAS filer (Dell PowerScale (formerly Isilon) or Nutanix Files storage system)": "",   # 3x
    # "NAS filer (NetApp Data ONTAP or Lenovo ThinkSystem DM/DG Series storage system)": "",   # 4x
    # "NAS filer (NetApp Data ONTAP)": "",   # 1x
    # "NDMP server": "",   # 1x
    # "NTP server": "",   # 1x
    # "NTS server": "",   # 2x
    # "Nutanix Files storage system": "",   # 3x
    # "Off-host backup proxy": "",   # 1x
    # "Oracle VM guest OS (Linux)": "",   # 3x
    # "Oracle VM guest OS (Microsoft Windows)": "",   # 4x
    # "PostgreSQL configuration database": "",   # 2x
    # "PostgreSQL VM guest OS": "",   # 3x
    # "Primary backup repository": "",   # 1x
    # "Primary or secondary backup repository": "",   # 1x
    # "Primera storage system": "",   # 3x
    # "Proxy appliance": "",   # 2x
    # "Restored VM": "",   # 2x
    # "SMB share": "",   # 3x
    # "Source extent": "",   # 2x
    # "Storage system": "",   # 12x
    # "Target extent": "",   # 2x
    # "Ubuntu Azure repository ( http://azure.archive.ubuntu.com/ubuntu/ )": "",   # 1x
    # "Unity storage system": "",   # 3x
    # "VM guest OS (VM with MS SQL/Oracle or PostgreSQL)": "",   # 2x
    # "VMs in the virtual lab": "",   # 2x
    # "VMware Cloud Director": "",   # 1x
}
