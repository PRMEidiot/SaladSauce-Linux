# SaladSauce Linux 1.0

**English** · [Português](README.pt-BR.md)

A **lighter remaster** of [antiX Linux](https://antixlinux.com) 26.1 (full, 64-bit, Debian 13 "trixie" base),
made for personal use. It boots with **sysVinit** by default and uses the **IceWM** desktop.

> **Credit:** SaladSauce Linux is a derivative of antiX Linux and Debian. Everything underneath is still
> antiX/Debian, with the same repositories and packages. This project only trims the image and changes the branding.
> It is not an official antiX or Debian project.

## What changed compared to antiX 26.1 full

| | antiX 26.1 full | SaladSauce 1.0 |
|---|---|---|
| ISO size | ~2.45 GB | ~1.79 GB |
| Unpacked system | ~7.2 GB | ~5.3 GB |
| Packages | 2059 | 2018 |
| Default init | runit | **sysVinit** |
| RAM after boot (2 GB VM) | — | ~230 MB |

- Removed: LibreOffice, the "Legacy" 5.10 kernel and kernel headers, professional audio plugins,
  server/phone hardware firmware, `locales-all` and `hunspell-tr` (full list in
  [`config/removed-packages.txt`](config/removed-packages.txt)).
- Memory tuning in [`config/99-saladsauce.conf`](config/99-saladsauce.conf) (`swappiness=10`, more balanced file cache).
- **SaladSauce** branding: `os-release`, `lsb-release`, hostname, boot menu (BIOS and UEFI), conky,
  installer and icons. `ID=debian` and the ISO's `/antiX/` folder are kept because `apt` and the boot process depend on them.
- The system language is English (`en_US.UTF-8`, US keyboard).

## Usage

1. Download the ISO from **Releases** and verify the checksum: `sha256sum -c SaladSauce-Linux-1.0_x64.iso.sha256`
2. Write it to a USB stick (careful: this erases the stick): `sudo dd if=SaladSauce-Linux-1.0_x64.iso of=/dev/sdX bs=4M status=progress conv=fsync`
3. Boot from the USB stick. To install, use the **Install SaladSauce** icon on the desktop.

After installing, run `sudo apt update` before installing any package (the ISO ships with empty `apt` lists).

## Default login (live session)

| User | Password |
|---|---|
| `demo` | `demo` |
| `root` | `root` |

These only apply to the live session. The installer asks you to create your own user and password.

## Test status

- Tested: **BIOS** boot in a VM (qemu/KVM), boot menu, desktop and sysVinit init.
- Tested: **UEFI** boot of the live system on real hardware (from a Ventoy USB stick).
- Tested: **installation to disk** with the bundled installer (works on the current ISO).

## How it was built

1. Extract the original ISO and its `linuxfs` (zstd squashfs, 256 KB blocks).
2. Remove packages in a `chroot` (`apt-get purge`, simulating with `-s` first).
3. Change the branding (see above) and the BIOS boot menu logo/title with [`scripts/rebrand_gfx.py`](scripts/rebrand_gfx.py).
4. Rebrand the UEFI (GRUB) menu and make sysVinit the default init with [`scripts/rebrand_grub.py`](scripts/rebrand_grub.py).
5. Rename the modern kernel to `vmlinuz` (the installer's media check requires it), then recompress and build the ISO with [`scripts/build-iso.sh`](scripts/build-iso.sh), which reuses the original ISO's boot setup (`xorriso -boot_image any replay`).

The scripts assume the `~/saladsauce/{iso,work}` layout and were written for this specific build; they are a record of the
process, not a generic installer.

## Known pitfalls (fixed in the current ISO)

- The installer checks `linuxfs`, `initrd.gz` **and `vmlinuz`** against their `.md5` files. If `vmlinuz` is missing it reports
  "The installation media is corrupt". The first upload of this ISO had this bug.
- GRUB's default init is the first entry of `inits` in `boot/grub/config/init.cfg`, not a kernel parameter.

## License

The system inherits the licenses of its packages (mostly GPL), like antiX and Debian. The scripts and config files in this
repository are under the MIT license. Source code for the packages is available from the Debian and antiX repositories.
