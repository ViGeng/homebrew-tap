cask "pdfpair" do
  version "1.1.0"
  sha256 "66d94522417a4500b6a1562f1e36c7c1bd0e197d18b23f80e30e5d972d026161"

  url "https://github.com/ViGeng/pdfpair/releases/download/v#{version}/PDFPair.zip"
  name "PDFPair"
  desc "PDF translator with side-by-side layouts and Finder Quick Actions"
  homepage "https://github.com/ViGeng/pdfpair"

  depends_on arch: :arm64
  depends_on macos: :sonoma

  app "PDFPair.app"
  service "Translate to English.workflow"
  service "Translate to Chinese.workflow"
end
