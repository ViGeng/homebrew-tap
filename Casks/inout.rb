cask "inout" do
  version "1.1.0"
  sha256 "b993ea9507fbcb143954b73d67198a9710b03045673f48d7f39e2210c4d74e62"

  url "https://github.com/ViGeng/inout/releases/download/v#{version}/inout-#{version}-macos-universal.zip"
  name "In-out"
  desc "Personal income, expense and asset tracker"
  homepage "https://github.com/ViGeng/inout"

  depends_on macos: :ventura

  app "inout.app"
end
