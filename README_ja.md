# ランダム 3-CNF に対する Feige–Kim–Ofek 型の証拠の限界（部分式を許しても）

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24646659.svg)](https://doi.org/10.5281/zenodo.24646659)

**結果.** n 変数・m = βn 節のランダム 3-CNF について、定数 c₀ > 0 があり、β ≤ c₀·n^{0.4} なら高い確率で、**どの部分式にも** Feige–Kim–Ofek の形の反駁の証拠は無い。証拠の形は、矛盾する偶数被覆の族（各節の使用 ≤ r 回）の本数が r·（不均衡 ＋ 2 次の部分の上界）/2 を上回るもので、2 次の部分は最大固有値（スペクトルの形）か単位対角の SDP の値（SDP の形）で抑える。Guruswami–Kothari–Manohar の [GKM, Lemma 9.6] の素描の証拠にも、定数倍を除いて当たる（[Wit17] の 2-XOR の部分は除く）。正確な主張と確率は `manuscript.md` の第 2 節。

これは**この形の証拠についての否定の結果**で、その模型の中で証明したもの。他の反駁の方法、証拠を見つける算法、計算量のクラスについては何も言わない。

## 状態
- 各段は紙の上の証明。ただし (P8) の分散の評価と Remark 2.5 は素描。作業を見ていない別のモデルのインスタンスが独立に検証した（訂正つきで全て正しい。訂正は反映して原稿の付録に一覧）。**人の専門家の査読は受けていない**
- 未解決・未確認：定義と FKO の原文の全ての変種との対応、(P8) の分散の評価は素描、GKM の semirandom の改良で使う 2-XOR の部分は範囲外、形によらない否定（2 次の部分の本当の最大値の下界）は未解決
- 新規性：8 本の論文の読んだ範囲（多くは一部のみ。FKO、Müller–Tzameret、GKM §9、Raghavendra–Rao–Schramm、Hsieh–Kothari–Mohanty–Munhá Correia–Sudakov、Feige–Ofek 2007、Bandeira–Kunisky–Nizić-Nikolac–Pesenti–Wang、Schmidhuber–Hastings。書誌は manuscript.md の References）にこの主張は見当たらない。FKO にあるのは式全体についての発見的な数え上げ（FKO §1.1）で、原稿ではこれを FKO に帰属させている。網羅的な調査ではない
- 小さい例の数値（スペクトルの形は n ≤ 20000、SDP の形は n ≤ 1500、部分式を選ぶ貪欲で発見的な手続き）は主張と矛盾しない。証明の代わりではない

## 中身・著者・AI の使い方・ライセンス
英語版の README.md と同じ（実行のしかた、必要なもの：sdp.py・cancel.py には cvxpy と SCS が必須、同梱していないもの：table.txt・cancel_table.md を作るスクリプトと、補題 4.2 の星の照合・一次モーメントの数値）。著者 avaava791。作業に Claude（Anthropic）を使い、各証明は構成を見ていない別のモデルのインスタンスが検証した。原稿と文書は CC BY 4.0（`LICENSE-TEXT`）、スクリプトは Apache-2.0（`LICENSE`）、スクリプトの出力のデータは CC BY 4.0。

Zenodo に保存：この版（v0.1.0）の DOI [10.5281/zenodo.24646659](https://doi.org/10.5281/zenodo.24646659)、全ての版の DOI [10.5281/zenodo.24646658](https://doi.org/10.5281/zenodo.24646658)。
