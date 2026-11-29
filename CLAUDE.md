# CLAUDE.md（PSN_TRX_XIAO_ESP32C3-V2）

Claude Code がこのリポジトリで作業するときの前提です。Mac と Windows 11 の両方で使います。

## 返答
- 返答・途中経過の説明はすべて日本語で。
- コミットメッセージは日本語で書く。`Co-Authored-By: Claude` の行は付けない。
- V1 との比較や元回路との対照は、このリポジトリに書かない。

## 測定に使う PC は Windows 11
送信の確認（`manual/送信ドライブ段の確認.pdf`、平衡変調器〜Q18 を Q19 を付ける前に確かめる）は Windows 11 の PC で行う。コマンドや手順は Windows 向けに案内する。

| 項目 | 内容 |
|---|---|
| オシロスコープ | RIGOL DS1202Z-E（2ch）、LAN で `192.168.0.141`、SCPI ポート 5555 |
| 波形の取り込み | `py docs\tools\scope_iq_fit.py <周波数Hz> [回数]` → CH1 Vpp・CH2 Vpp・比 dB・位相差。IP は同ファイルの `HOST` |
| Python | `winget install Python.Python.3.12`、`py -m pip install numpy` |
| 基板とのやりとり | USB-C（COM ポート）、115200bps。Arduino IDE のシリアルモニタか Tera Term。改行は LF・CR のどちらでもよい |
| 主なコマンド | `tone <Hz>`（0 で止める）、`out <5〜100>`、`w` で保存（打たなければ保存されない） |

- 送信の測定は必ず PTT を押した送信中に行う（受信中の CLK0 は局発 38〜41MHz）。
- Q19 を付けないうちも、ANT には 50Ω ダミーロードをつなぐ。12V 電源は電流制限 300mA。

## 関係する資料
- `manual/送信ドライブ段の確認.pdf` … 2ch・LAN での確認手順（図入り）
- `manual/平衡変調器ドライバ確認.md` … 同じ確認の元の文章と、シミュレーションの目安の値
- `manual/送信IQ調整手順.md` … Q19 を付けた後、SDR で逆側帯波を詰める手順
- `manual/送信IQ波形確認記録.md` … Q15・Q16 の I/Q をオシロで測った記録（`scope_iq_fit.py` の使い方の例）
- `manual/調整手順.md` … 全体の調整手順
