# フォルダ同期コピー (Folder Sync Copier)

2 つの監視元フォルダを監視し、**新しくできたファイル**をそれぞれのコピー先フォルダへ自動でコピーする常駐ソフト（Windows）。

## 機能
- 監視元フォルダ参照 ×2、それぞれに対応するコピー先フォルダ参照
- 書き込み完了を待ってからコピー（サイズ安定を 2 回確認、途中ファイルをコピーしない）
- 同名同サイズはスキップ（重複・ループ防止）
- **Windows スタートアップ登録**チェックボックス（PC 起動時に自動実行＋自動監視開始）。
  PC 起動時（`--autostart`）はウィンドウを出さずにタスクトレイに常駐し、画面はトレイアイコンか
  アプリランチャーのパネルクリックで表示する。監視ペア未設定で始められない時はウィンドウを出して知らせる（v1.1.6）
- 二重起動防止。起動中にもう一度起動すると、動いている方の画面を前面に出して終了する（v1.1.6）
- **パッチ更新システム**（GitHub Releases を参照して自動更新）。監視中に更新した場合は再起動後に監視を再開し、
  画面を開いて更新したときは再起動後も画面を表示する（`--autostart --show`、v1.1.6）
- 設定は `%APPDATA%\FolderSyncCopier\config.json` に保存

## 使い方
1. `FolderSyncCopier.exe` を起動
2. 「組 1」「組 2」に監視元フォルダとコピー先フォルダを指定
3. 「▶ 監視開始」を押す
4. 必要なら「Windows スタートアップに登録」にチェック

## 開発 / ビルド
- 実行: `python main.py`
- exe ビルド: `build.bat`（または `python -m PyInstaller --onefile --windowed --name FolderSyncCopier main.py`）
- 生成物: `dist\FolderSyncCopier.exe`（単一ファイル・依存ライブラリ同梱）

## パッチ更新の有効化
`version.py` の `GITHUB_OWNER` / `GITHUB_REPO` を配布用リポジトリに書き換え、
新バージョンは `version.py` の `__version__` を上げて GitHub Releases に `.exe` を添付するだけ。
アプリの「更新を確認」ボタンで新版を検出・ダウンロード・自己置換・再起動する。

## ファイル構成
| ファイル | 役割 |
|---|---|
| `main.py` | GUI（Tkinter）本体 |
| `watcher.py` | フォルダ監視・コピーエンジン（ポーリング方式） |
| `config.py` | 設定の保存/読み込み |
| `startup.py` | Windows スタートアップ登録/解除（レジストリ HKCU\Run） |
| `updater.py` | パッチ更新（GitHub Releases） |
| `version.py` | バージョン・更新先設定 |
| `instance_guard.py` | 二重起動防止・起動済みの画面を前面に出す |
| `tests\` | テスト（`python -m pytest tests`） |
| `build.bat` | exe ビルドスクリプト |
