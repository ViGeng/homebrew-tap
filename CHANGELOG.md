# Changelog

## PDFPair distribution | 2026-12-29 21:49 UTC

The plan was to install PDFPair and its two Finder actions together and preserve user settings during upgrades. The new cask uses the official PDFPair release ZIP. A scheduled workflow verifies subsequent releases before updating the cask. An isolated Homebrew test upgraded the application and both services from build 9 to build 10 without changing the saved connection or permission.
