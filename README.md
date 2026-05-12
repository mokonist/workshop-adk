# Google ADK Hello World Project

Google Agent Development Kit (ADK) を利用したシンプルな Hello World プロジェクトです。

## 前提条件

- Python 3.9 以上

## セットアップ手順

1. **仮想環境の作成と有効化**
   プロジェクトルートディレクトリ（このREADMEがあるディレクトリ）で以下のコマンドを実行し、`.venv` を作成・有効化します。

   **macOS / Linux の場合:**
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows の場合:**
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. **依存関係のインストール**
   `requirements.txt` から Google ADK をインストールします。

   ```sh
   pip install -r requirements.txt
   ```

3. **APIキーの設定**

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

## 実行方法

ADKのWebサーバーを起動します。`adk web` コマンドに対して、エージェントが含まれるディレクトリ（この場合はカレントディレクトリ `.`）を指定します。

```sh
# 仮想環境が有効になっていることを確認してください
adk web .
```

起動後、ターミナルに表示される URL（通常は `http://127.0.0.1:8000` などのローカルアドレス）をブラウザで開くことで、エージェントのWeb UIにアクセスし、「Hello World!」と返答するエージェントと対話することができます。
