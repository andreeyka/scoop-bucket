# Scoop Bucket

Install [AgyGate](https://github.com/andreeyka/agygate) on 64-bit Windows with [Scoop](https://scoop.sh/).

```powershell
scoop bucket add andreeyka https://github.com/andreeyka/scoop-bucket
scoop install andreeyka/agygate
agygate --help
```

## Update

```powershell
scoop update
scoop update agygate
```

## Remove

```powershell
scoop uninstall agygate
```

## Maintenance

The update workflow checks for stable releases hourly and can also be run manually. It verifies the Windows archive against the release checksums before updating the manifest.

The manifests in this bucket use the [MIT License](LICENSE). Each packaged project has its own license.
