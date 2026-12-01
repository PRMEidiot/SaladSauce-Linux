#!/bin/bash
# Reconstrói a ISO SaladSauce a partir de ~/saladsauce/work (rootfs + iso).
set -euo pipefail
W=$HOME/saladsauce/work
SRC=$HOME/saladsauce/iso/antiX-26.1_x64-full.iso
OUT=$HOME/saladsauce/SaladSauce-Linux-1.0_x64.iso
cd "$W"

rm -f iso/antiX/linuxfs
podman unshare mksquashfs rootfs iso/antiX/linuxfs -comp zstd -Xcompression-level 15 -b 256K -noappend -quiet >/dev/null
( cd iso/antiX && md5sum linuxfs > linuxfs.md5 )
KB=$(podman unshare du -sk --apparent-size rootfs | cut -f1)
echo "UncompressedSizeKB=$KB.00" > iso/antiX/linuxfs.info

rm -f "$OUT"
xorriso -indev "$SRC" -outdev "$OUT" \
  -rm /antiX/vmlinuz /antiX/vmlinuz.md5 /antiX/vmlinuz.ver -- \
  -map iso/antiX/linuxfs /antiX/linuxfs -map iso/antiX/linuxfs.md5 /antiX/linuxfs.md5 \
  -map iso/antiX/linuxfs.info /antiX/linuxfs.info \
  -map iso/version /version \
  -map iso/boot/isolinux /boot/isolinux -map iso/boot/syslinux /boot/syslinux \
  -map iso/boot/grub/grub.cfg /boot/grub/grub.cfg -map iso/boot/grub/theme /boot/grub/theme \
  -volid "SaladSauce_1.0" -boot_image any replay -commit >/dev/null 2>&1
ls -la "$OUT"
