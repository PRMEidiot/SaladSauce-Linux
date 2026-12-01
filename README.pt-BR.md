# SaladSauce Linux 1.0

[English](README.md) · **Português**

Remaster **mais leve** do [antiX Linux](https://antixlinux.com) 26.1 (full, 64-bit, base Debian 13 "trixie"),
feito para uso pessoal. Boot padrão com **sysVinit** e desktop **IceWM**.

> **Crédito:** o SaladSauce Linux é um derivado do antiX Linux e do Debian. Todo o sistema por baixo
> continua sendo antiX/Debian, com os mesmos repositórios e pacotes. Este projeto só enxuga e troca a identidade visual.
> Não é um projeto oficial do antiX nem do Debian.

## O que mudou em relação ao antiX 26.1 full

| | antiX 26.1 full | SaladSauce 1.0 |
|---|---|---|
| Tamanho da ISO | ~2,45 GB | ~1,79 GB |
| Sistema descompactado | ~7,2 GB | ~5,3 GB |
| Pacotes | 2059 | 2018 |
| Init padrão | runit | **sysVinit** |
| RAM após o boot (VM 2 GB) | — | ~230 MB |

- Removidos: LibreOffice, kernel 5.10 "Legacy" e os `headers`, plugins de áudio profissionais,
  firmwares de hardware de servidor/celular, `locales-all` e `hunspell-tr` (lista em
  [`config/removed-packages.txt`](config/removed-packages.txt)).
- Ajustes de memória em [`config/99-saladsauce.conf`](config/99-saladsauce.conf) (`swappiness=10`, cache de arquivos mais equilibrado).
- Identidade **SaladSauce**: `os-release`, `lsb-release`, hostname, menu de boot (BIOS e UEFI), conky,
  instalador e ícones. Mantive `ID=debian` e a pasta `/antiX/` da ISO porque o `apt` e o boot dependem deles.

## Como usar

1. Baixe a ISO em **Releases** e confira o checksum: `sha256sum -c SaladSauce-Linux-1.0_x64.iso.sha256`
2. Grave num pendrive (cuidado: apaga o pendrive): `sudo dd if=SaladSauce-Linux-1.0_x64.iso of=/dev/sdX bs=4M status=progress conv=fsync`
3. Dê boot pelo pendrive. Para instalar, use o ícone **Install SaladSauce** no desktop.

Depois de instalar, rode `sudo apt update` antes de instalar qualquer pacote (a lista do `apt` vai vazia na ISO).

## Login padrão (sessão live)

| Usuário | Senha |
|---|---|
| `demo` | `demo` |
| `root` | `root` |

Valem só na sessão live. O instalador pede para você criar o seu próprio usuário e senha.

## Estado dos testes

- Testado: boot **BIOS** em VM (qemu/KVM), menu, desktop e init sysVinit.
- Testado: boot **UEFI** do sistema ao vivo em hardware real (a partir de um pendrive Ventoy).
- Testado: **instalação em disco** com o instalador incluído (funciona na ISO atual).

## Como foi feito

1. Extrair a ISO original e o `linuxfs` (squashfs zstd, blocos de 256 KB).
2. Remover pacotes em um `chroot` (`apt-get purge`, com simulação `-s` antes).
3. Trocar a identidade (ver acima) e o logo/título do menu BIOS com [`scripts/rebrand_gfx.py`](scripts/rebrand_gfx.py).
4. Trocar a identidade do menu UEFI (GRUB) e tornar o sysVinit o init padrão com [`scripts/rebrand_grub.py`](scripts/rebrand_grub.py).
5. Renomear o kernel moderno para `vmlinuz` (a checagem de mídia do instalador exige esse nome), recomprimir e gerar a ISO com [`scripts/build-iso.sh`](scripts/build-iso.sh), que reaproveita a configuração de boot da ISO original (`xorriso -boot_image any replay`).

Os scripts assumem a estrutura `~/saladsauce/{iso,work}` e foram escritos para este build específico; são um registro do processo, não um instalador genérico.

## Problemas conhecidos (corrigidos na ISO atual)

- O instalador confere `linuxfs`, `initrd.gz` **e `vmlinuz`** contra os arquivos `.md5`. Se `vmlinuz` não existir, ele mostra
  "The installation media is corrupt". O primeiro upload desta ISO tinha esse erro.
- O init padrão do GRUB é a primeira entrada de `inits` em `boot/grub/config/init.cfg`, e não um parâmetro do kernel.

## Licença

O sistema herda as licenças dos seus pacotes (majoritariamente GPL), como no antiX e no Debian. Os scripts deste repositório
estão sob a licença MIT. O código-fonte dos pacotes está disponível nos repositórios do Debian e do antiX.
