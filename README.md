# ViGeng Homebrew tap

The [Casks directory](Casks) lists the available Mac applications. Install an app using its fully qualified name.

## PDFPair

[PDFPair](https://github.com/ViGeng/pdfpair) translates selectable PDF text on Apple silicon Macs running macOS 14 or later. This cask installs the app and two Finder Quick Actions. Keep the default installation folders so Finder can locate the app.

```sh
brew install --cask vigeng/tap/pdfpair
open /Applications/PDFPair.app
```

Open **Connection** and save your API base URL, model and API key. The app includes a built-in offline example. See the [installation guide](https://github.com/ViGeng/pdfpair#install-or-upgrade) before switching from a manual installation.

Quit PDFPair before upgrading. The cask leaves your preferences and local Keychain entries intact.

```sh
brew upgrade --cask vigeng/tap/pdfpair
```

The [update workflow](.github/workflows/update-pdfpair.yml) checks the latest stable PDFPair release hourly. It also supports manual runs. The [updater](scripts/update_pdfpair.py) verifies the ZIP against the published SHA-256 manifest and changes only the cask version and checksum. It rejects a downgrade or an altered ZIP for the same version.
