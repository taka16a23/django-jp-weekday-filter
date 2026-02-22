# django-jp-weekday-filter

Django Admin の一覧画面に **曜日フィルター（＋日本の祝日フィルター）**
を追加するためのカスタム `SimpleListFilter` です。

日本の祝日判定には Python の `holidays` ライブラリを利用します。

------------------------------------------------------------------------

## 特徴

-   Django Admin の list_filter に簡単追加
-   曜日（月〜日）でフィルタ可能
-   日本の祝日フィルター対応
-   任意の日付フィールドに対応（FK 経由も可）
-   汎用 ModelAdmin で再利用可能

------------------------------------------------------------------------

## 依存関係

-   holidays 0.91
    https://pypi.org/project/holidays/

### インストール

``` bash
pip install holidays
```

------------------------------------------------------------------------

## 使い方

### 1. Filter を Admin に追加

``` python
from django.contrib import admin
from jp_weekday_filter import WeekdayFilter


@admin.register(MyModel)
class MyModelAdmin(admin.ModelAdmin):
    list_filter = (WeekdayFilter,)
    weekday_filter_field = "date"
```

------------------------------------------------------------------------

## フィルター項目

-   MON
-   TUE
-   WED
-   THU
-   FRI
-   SAT
-   SUN
-   Holiday（日本祝日）

------------------------------------------------------------------------

## 設計方針

-   Django Admin 標準 `SimpleListFilter` を使用
-   DBフィルタは `__week_day` lookup を利用
-   祝日は Python 側で `holidays` ライブラリにより判定

------------------------------------------------------------------------

## 注意点

### データ件数が多い場合

祝日フィルターは Python ループで判定するため、
大量データではパフォーマンスに注意してください。

必要に応じて以下を検討してください：

-   祝日テーブルの作成
-   キャッシュ導入
-   DB側での事前フラグ管理

------------------------------------------------------------------------

## 動作確認環境

-   Django 4.2+
-   Python 3.10+
-   holidays 0.91

------------------------------------------------------------------------

## License

MIT License
