# 環境構築
[READMEに戻る](./README)

## 実行環境
* WSL
    * version 2.6.3.0
* Docker
    * version 26.1.3
* python 
    * 3.10


## モデルの重みダウンロード
下記のHuggingFaceページからモデルを取得した。

[HuggingFaceURL](https://huggingface.co/bclavie/JaColBERT/tree/main)

ダウンロード後下記のフォルダはいかに格納する。
```
Late-Inter-Lab
└──model_weights
   ├── README.md
   ├── artifact.metadata
   ├── config.json
   ├── gitattributes
   ├── model.safetensors
   ├── special_tokens_map.json
   ├── tokenizer_config.json
   └── vocab.txt
```
## 仮想環境使った寛容構築
dockerコンテナを使って環境構築を実施した。下記に例を示します。
```
docker run -it --gpus all --name jaColBert_env -v /mnt/e/Late-Inter-Lab:/workspace pytorch/pytorch:2.2.0-cuda12.1-cudnn8-runtime bash
```

## ライブラリダウンロード
### ■ aptでインストール
下記のコマンドでライブラリをダウンロードする。
```
apt-get update && apt-get install -y gcc
```
### ■ pipでインストール
```
pip install --upgrade pip
pip install -r requirements.txt
```

[READMEに戻る](./README)