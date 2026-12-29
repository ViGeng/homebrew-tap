# Changelog

## PDFPair distribution | 2026-12-29 21:49 UTC

The plan was to install PDFPair and its two Finder actions together and preserve user settings during upgrades. The new cask uses the official PDFPair release ZIP. A scheduled workflow verifies subsequent releases before updating the cask. An isolated Homebrew test upgraded the application and both services from build 9 to build 10 without changing the saved connection or permission.

## PDFPair first launch through Homebrew | 2026-12-29 22:30 UTC

The plan was to simplify first launch for users who choose the Homebrew cask. After Homebrew verifies the archive checksum, the cask checks the signature and bundle identifier and removes the download quarantine attribute only from PDFPair.app. The README and cask caveats explain the security tradeoff and link to the direct download. The published ZIP, DMG and version remain unchanged.

A temporary tap installed and reinstalled the release in a separate app directory on a Mac that had previously approved this build. Both launches opened a window. Both Finder workflows retained their quarantine attributes. A simulated version update preserved the installation steps and caveats.
