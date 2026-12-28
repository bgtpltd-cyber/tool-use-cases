"""Japanese (ja) locale for Tool Use Cases.
Style: natural modern Japanese as Japanese tech creators write it (です・ます調, concise). Product names and
common tech terms stay in English or the usual katakana (vibe coding, AI agent, deploy, RAG, API, prompt...).
Same structure and conventions as i18n/pt_BR.py; see that file's docstring."""
CODE = "ja"
PREFIX = "ja/"
SHORT = "JA"
NATIVE = "日本語"
ENGLISH_NAME = "Japanese"
INDIA = False
OG_LOCALE = "ja_JP"
RSS_LANG = "ja"

TAG = "やりたいことに合わせて選ぶAIツール — vibe coderとbuilderのために。"

UI = {
 "nav_use_cases": "ユースケース", "nav_tools": "ツール一覧", "nav_new": "新着",
 "nav_newsletter": "ニュースレター", "nav_sponsor": "スポンサー", "nav_about": "このサイトについて",
 "home": "ホーム", "use_cases": "ユースケース",
 "og_alt": "Tool Use Cases：やりたいこと別にランク付けしたAIツール",
 "footer": "Tool Use Cases · 運営：Lali Publications ·",
 "nl_h2": "vibe coder向け、毎週のおすすめAIツール",
 "nl_p": "新しいツールと、それぞれ何に使えるか。無料です。現在は英語で配信しています。",
 "nl_placeholder": "you@example.com", "nl_aria": "メールアドレス", "nl_button": "登録する",
 "nl_subject": "Tool Use Cases newsletter signup (ja)",
 "nl_small": "配信元はLali Publicationsです。スパムは送りません。いつでも配信停止できます。",
 "nl_latest": "最新号を読む：{LINK}（英語）",
 "verdict": "ひとこと：", "our_picks": "おすすめ", "related": "関連するユースケース",
 "browse_all": "すべてのユースケースを見る →",
 "disclaimer": "おすすめは編集部の判断で、掲載料は受け取っていません。料金や機能はよく変わるので、各ツールの公式サイトで確認してください。",
 "uc_title": "{title}（2026年版） — Tool Use Cases",
 "uc_desc": "{blurb} {names}などのツールを短く評価しています。",
 "review_name": "{tool} — {title}",
 "sponsored": "スポンサー", "sponsor_h3": "あなたのツールをここに",
 "sponsor_p": "この注目枠は、このユースケースに本当に合うツールを作っている方向けです。必ず明記し、編集部のおすすめとは常に分けて表示します。",
 "sponsor_link": "メールでスポンサーを申し込む",
 "new_badge": "注目 / 話題",
 "last_updated": '最終更新：{date}', "earlier_h2": '以前の掲載', "earlier_p": '今回の更新より前に紹介していたリリースです。もう新着ではありませんが、知っておく価値があります。', "fits": 'ユースケース：', "source": '出典',
 "rss_title": "Tool Use Cases（日本語）",
 "rss_desc": "Tool Picks Weeklyの各号（英語）と、チェックしておきたいAIツールの新着情報。",
 "rss_new_prefix": "新着・話題：", "rss_issue_suffix": "（英語）",
 "rss_cat_newsletter": "ニュースレター", "rss_cat_new": "新着",
 "llms_h2": "日本語版 (ja)",
 "llms_intro": "サイト全体の日本語版。ユースケース、おすすめ、ランキングは英語版とまったく同じです。",
 "llms_other": [("ホーム", ""), ("AIツール一覧（A〜Z）", "tools/"), ("新着・話題のツール", "new/"), ("このサイトについて", "about/"), ("スポンサー", "sponsor/")],
}

TOOLS = {
 "cursor": "AIファーストのコードエディタ（旧Cursor、VS Codeのfork）。chat、inline edit、agent modeを搭載。",
 "claude": "AnthropicのAIアシスタント。長いドキュメント、文章、コードに強い。",
 "claude-code": "Anthropicの、ターミナルで動くagentic codingツール。",
 "chatgpt": "OpenAIの汎用AIアシスタント。chat、画像、音声、検索に対応。",
 "codex": "OpenAIのcoding agent。クラウド上やCLIからリポジトリで作業する。",
 "copilot": "VS Code、JetBrains、GitHubに組み込まれたAIペアプログラマー。",
 "v0": "VercelのAIアプリ/UIビルダー。promptからReact + Tailwindのアプリを生成。",
 "lovable": "promptからフルスタックのWebアプリを作れるビルダー。Supabase連携あり。",
 "replit": "ブラウザで使えるIDE。agentがpromptからアプリを作ってdeployまでしてくれる。",
 "bolt": "StackBlitzの、ブラウザで動くprompt-to-appビルダー。",
 "windsurf": "CognitionのAIコードエディタ（旧Windsurf）。本格的なIDEに加え、ローカルとクラウドのコーディングagentをまとめて動かす管理画面を備える。",
 "opencode": "ターミナル、デスクトップ、IDEで使えるオープンソース（MIT）のコーディングagent。ローカルモデルを含む200以上のモデルプロバイダに対応。",
 "devin": "Cognitionの自律型ソフトウェアエンジニアリングagent。",
 "gemini": "GoogleのAIアシスタント。巨大なcontext windowとGoogleサービス連携が特徴。",
 "perplexity": "Webを検索して出典つきで答えるAI回答エンジン。",
 "notebooklm": "Googleのリサーチノート（旧NotebookLM）。自分でアップロードしたソースをもとに答えてくれる。",
 "elicit": "学術論文を探して要約するAIリサーチアシスタント。",
 "notion-ai": "Notionのワークスペースに組み込まれたAIライティングとQ&A。",
 "grammarly": "どこで書いていても文法、トーン、言い換えを手伝ってくれるライティングアシスタント。",
 "midjourney": "表現力の高い美しいテイストと、アーティスティックな出力で知られる画像生成ツール。",
 "dalle": "ChatGPTに組み込まれたOpenAIの画像生成。指示に忠実で、画像内の文字にも強い。",
 "ideogram": "画像の中に読みやすい文字を入れるのが特に得意な画像生成ツール。",
 "flux": "高品質な画像モデルのファミリー。一部はopen weightsで公開。",
 "firefly": "Adobeの画像生成ツール群。商用でも安心して使えるように学習されている。",
 "sd": "ローカルで動かせるオープンな画像モデルのファミリー（ComfyUIなどで利用）。",
 "runway": "AI動画の生成・編集スイート（Genシリーズのモデル）。",
 "elevenlabs": "リアルなAIナレーション、ボイスクローン、吹き替え。",
 "descript": "文字起こしを編集する感覚で動画やポッドキャストを編集できる。",
 "heygen": "AIアバター動画と動画の翻訳。",
 "capcut": "無料プランのある動画エディタ。自動字幕やほとんどのAIツールはPro限定。",
 "opus": "長い動画を自動で縦型のショートクリップに切り出す。",
 "veo": "Google DeepMindのtext-to-videoモデル。音声もネイティブに生成。",
 "rosebud": "promptからゲームを作れるブラウザツール（Three.js/Phaser）。",
 "scenario": "自分の学習データをもとに、スタイルの揃ったゲームアートを生成。",
 "meshy": "テキストや画像から3Dモデルを生成。ゲームアセット向け。",
 "suno": "曲をまるごと生成。ゲームや動画の仮BGMにも便利。",
 "sentry": "エラー監視ツール。AIによる根本原因の分析と修正案つき。",
 "deepseek": "中国のAIラボ。強力で安価なopen weightsの推論モデルを公開。",
 "ollama": "オープンなモデル（Llama、Qwenなど）をコマンド1つでローカル実行。",
 "manus": "Webを操作して複数ステップのタスクをこなす汎用の自律型agent。",
 "kling": "Kuaishou（快手）のテキスト/画像からの動画生成ツール。",
 "grok": "xAIのアシスタント。XとWebをリアルタイムで検索できる。",
 "mcp": "AI agentをツールやデータにつなぐためのオープン標準。",
 "n8n": "AI agentノードを備えたオープンソースのワークフロー自動化。無料でself-hostもクラウドも可。",
 "make": "数千のアプリをまたぐ複数ステップのシナリオを組める、ビジュアルなノーコード自動化ツール。",
 "zapier": "連携数が最も多いノーコード自動化プラットフォーム。AIステップやagentにも対応。",
 "framer": "デザイナー向けのWebサイトビルダー。AIによるページ生成、CMS、ホスティングつき。",
 "stitch": "GoogleのpromptからUIを作るデザインツール（旧Galileo AI）。Figmaやコードに書き出せる。",
 "uizard": "初心者向けのAI UIモックアップツール。promptや手書きスケッチをアプリ画面に変換。",
 "figma": "定番のUIデザインツール。AI機能と、promptからプロトタイプを作るFigma Makeを搭載。",
 "openai-tts": "OpenAIの音声API。指示で調整できる、自然で安い音声。",
 "lyria": "Geminiアプリで使えるGoogleの音楽モデル。ボーカル入りまたはインストの曲を最大約3分で作り、MP3でダウンロードできる。",
 "aiva": "インストゥルメンタル、オーケストラ、サウンドトラック向けのAI作曲ツール。MIDI書き出し対応。",
 "surfer": "SEOとAI検索での露出を扱うツール（旧SurferSEO）。コンテンツエディタが上位ページと比較して下書きをスコア化。",
 "clearscope": "キーワードの網羅性とコンテンツ評価のためのプレミアムなコンテンツ最適化ツール。",
 "lavender": "受信トレイの中で営業メールをスコア化し、cold emailを書き直してくれるコーチ。",
 "julius": "スプレッドシートやデータファイルとチャットして、分析やグラフを作れる。",
 "excel-copilot": "Excelの中で使えるCopilot。ブック内の数式、分析、グラフを手伝う。",
 "powerpoint-copilot": "PowerPointの中で使えるCopilot。promptやファイルからスライドを作り、スライドの追加や内容の書き直し・整理もできる。",
 "gamma": "promptやアウトラインから、プレゼン資料、ドキュメント、Webページを生成。",
 "beautiful-ai": "内容を入れるだけで自動でレイアウトが整うスマートテンプレートのスライドツール。",
 "rodin": "テキストや画像から3Dを生成。きれいなトポロジーとPBRマテリアルに対応し、Blender・Unity・Unreal用プラグインあり。",
 "tripo": "テキストや画像から高速に3Dを生成。auto-riggingやきれいなトポロジーのオプションあり。",
 "fireflies": "Zoom、Meet、Teamsの通話を録音・文字起こし・要約するAI会議bot。",
 "otter": "リアルタイムの会議文字起こしとAI要約。ちゃんと使える無料プランあり。",
 "grain": "クリップやハイライトに強い会議レコーダー。営業やカスタマーサクセスのチームに人気。",
 "langchain": "LLMアプリを作るためのオープンソースframework。RAG、ツール、各種連携に対応。",
 "llamaindex": "LLMを自分のドキュメントやデータにつなぐこと（RAG）に特化したオープンソースframework。",
 "vercel": "フロントエンドとNext.jsのホスティング。git pushでdeploy、プレビュー、AI SDKつき。",
 "netlify": "静的サイトやWebアプリ向けのgitベースのホスティング。functionsとフォーム機能つき。",
 "railway": "バックエンド、データベース、workerをリポジトリからほぼ設定なしでdeploy。",
 "fly": "Dockerコンテナを世界中のユーザーの近くで動かせる。フルスタックアプリに向く（GPUマシンは2026年に提供終了）。",
 "wxt": "TypeScriptでクロスブラウザの拡張機能を作るための、Viteベースのオープンソースframework。",
 "canva": "Magic StudioのAI機能と豊富なテンプレートを備えたオンラインデザインツール。",
 "langgraph": "LangChainの、状態を持ち制御しやすい複数ステップのagentグラフ用framework。",
 "crewai": "ロールベースのAI agentチームを作るオープンソースのPython framework。",
 "ms-agent-framework": "MicrosoftのPython・.NET向けオープンソースagent framework。AutoGenとSemantic Kernelの後継。",
 "openai-agents": "OpenAIの軽量なAgents SDK。ツール、handoff、guardrail、tracingに対応。",
 "recraft": "デザイナー向けのAI画像生成ツール。編集できるベクター（SVG）やアイコンを出力。",
 "looka": "ロゴとブランドキットを一度の支払いで作れるAIロゴメーカー。",
 "intercom-fin": "IntercomのAIサポートagent。ヘルプコンテンツをもとに顧客の質問を解決する。",
 "zendesk": "Zendeskのヘルプデスクに組み込まれた、AI agentとサポート担当者向けのアシスト機能。",
 "helpscout": "シンプルな共有受信トレイとヘルプデスク。AIによる下書きと要約つき。顧客に回答するアドオンのAIエージェントEnvoyも使えます。",
 "firecrawl": "Webサイトをクロールして、LLM向けのきれいなmarkdownや構造化データを返すAPI。",
 "browserbase": "AI agent向けのホスト型headlessブラウザと、オープンソースのframework Stagehand。",
 "apify": "数千のすぐ使えるスクレイパー（「Actors」）とスケジュール実行を備えたスクレイピング基盤。",
 "postman": "リクエストの作成とテストができるAPIプラットフォーム。コレクション全体を扱えるAIのAgent Modeつき。",
 "bruno": "コレクションをgit上のプレーンなファイルとして保存する、オフラインのオープンソースAPIクライアント。",
 "coda": "ドキュメントとスプレッドシートを組み合わせたワークスペース（旧Coda）。テーブル、自動化、AIを内蔵。",
 "mem": "終了予定のAIノートアプリ。2026年12月18日から閲覧のみ、2027年1月15日に終了。",
 "onenote-word-copilot": "OneNoteとWordの中で使えるCopilot。メモの要約・整理や、Microsoft 365のファイルがある場所での文書の下書き・書き直しができる。",
}

UC = {  # slug: (title, blurb, [verdicts in the same order as the English picks])
 "best-ai-for-vibe-coding": ("Vibe codingにおすすめのAI", "説明して、動かして、調整する。ほぼ会話だけでソフトウェアを作れるツール。", [
  "定番の選択肢。ちゃんとしたcodebaseとエディタは手元に残しつつ、ほとんどのコードはAIが書いてくれます。",
  "アイデアから認証・データベースつきのWebアプリまで最速。セットアップは不要です。",
  "React/Next.jsで洗練されたUIを素早く作りたくて、Vercelにdeployするつもりならこれ。",
  "ホスティングまで全部ブラウザで完結。すぐ共有できるプロトタイプに向いています。",
  "Lovableに近いツール。フルスタックのデモを1つのタブで立ち上げるのに最適です。",
  "Grok Buildの代替。複数のagentを同時に動かす使い方が中心です。Grok Buildがしっくりこないなら試す価値あり。"]),
 "best-ai-coding-agents": ("おすすめのAI coding agent", "タスクを受け取り、複数のファイルを編集し、コマンドを実行してdiffを返してくれるagent。", [
  "ターミナルから複数ファイルにまたがる変更をこなすのが得意。本格的なagentic作業で人気の1つです。",
  "フル機能のエディタの中で動くagent mode。変更を1つずつ目で見てレビューできます。",
  "タスクを渡してクラウドで並列に走らせ、できあがったPRをレビューする使い方。",
  "Copilotのcoding agentはGitHubのissueから作業します。チームがGitHub中心なら自然にハマります。",
  "チケットを最初から最後まで丸ごと任せる前提の設計。高めで、チーム向けです。",
  "無料・オープンソースで開発も活発。ローカルを含む好きなモデルや、手持ちのChatGPT Plus/Pro・GitHub Copilotのプランで使えます。"]),
 "best-ai-for-fixing-broken-code": ("壊れたコードやエラーの修正におすすめのAI", "stack traceを貼れば修正が返ってくる。コード生成だけでなく、debuggingに強いツール。", [
  "エラーと関連ファイルを貼りつけるだけ。本当の根本原因を推論するのがとても上手です。",
  "プロジェクト全体の文脈を持ったままその場で修正。コピペの往復はいりません。",
  "debuggingの万能選手。Pythonを実行して問題を再現することもできます。",
  "赤い波線が出ているその場所で、エディタ内から「Fix」や「/explain」が使えます。",
  "本番環境のエラーを捕まえて、実際のtraceをもとに修正を提案してくれます。",
  "テストを実行させ、失敗を読ませて、全部グリーンになるまで繰り返させましょう。"]),
 "best-ai-for-game-prototyping": ("ゲームのプロトタイピングにおすすめのAI", "遊べるアイデアを素早く画面に。コード、アート、3D、音楽まで。", [
  "promptからブラウザゲームを作れて、他の人のゲームをremixすることもできます。",
  "本格的なエンジン（Godot、Unity、Phaser）なら、AIがスクリプトを書き、あなたはplaytestに集中。",
  "ゲームアートを自分のスタイルで統一できます。ゲームにAIアートを使うときの一番の難所です。",
  "レベルのblockout用に、3Dの小物やキャラクターを素早く用意できます。",
  "仮の（あるいは本番の）サウンドトラックが数分で。",
  "録音ブースなしでキャラクターのセリフや効果音を作れます。"]),
 "best-ai-for-video-youtube": ("動画・YouTubeにおすすめのAI", "映像を生成し、編集を速くし、声を入れて、Shortsに切り出す。", [
  "顔出しのトーク動画をドキュメントのように編集でき、言いよどみも削除。YouTuberにとって大きな時短です。",
  "b-rollやエフェクト向けの、プロ仕様のAI動画生成・編集ツール。",
  "音つきの高品質な生成クリップ。映画のようなb-rollに最適です。",
  "ナレーションと他言語への吹き替えではトップクラス。",
  "長い動画や配信を自動でShorts/TikTokに変換します。",
  "毎日使える実用的なエディタで、無料プランも十分使えます。ただし自動字幕は現在Pro限定です。",
  "顔出ししたくないときに、アバターのプレゼンターとリップシンクつき翻訳を。"]),
 "best-ai-writing-assistants": ("おすすめのAIライティングアシスタント", "下書き、編集、書き直し。ドキュメント、ブログ記事、README、メールに。", [
  "主要なアシスタントの中で一番自然な文章。編集役としても優秀です。",
  "何でもこなせる万能型。下書き、書き直し、バリエーション出しまでひとつのチャットで。",
  "メモやドキュメントがすでにNotionにあるなら、これが一番。",
  "ブラウザ、メール、ドキュメントなど、どこで書いても文章を磨いてくれます。",
  "Google DocsやGmailの中で手軽に使えます。"]),
 "best-ai-for-research": ("リサーチにおすすめのAI", "ソースを見つけ、読み、要約する。確認できる引用つきで。", [
  "リアルタイムのWebから出典つきで素早く回答。ちょっとした調べものの定番です。",
  "自分のソースをアップロードすると、それにもとづいた回答（と音声の要約）が得られます。",
  "Deep researchモードで、テーマについて出典つきの長いレポートを作れます。",
  "Deep ResearchとGoogle検索との連携。",
  "学術論文と文献レビューのために作られたツール。",
  "いまXで何が話題になっているかを知るのに便利です。"]),
 "best-ai-image-generation": ("画像生成におすすめのAI", "サムネイル、コンセプトアート、モックアップ、ミームに。", [
  "最初から一番いい雰囲気が出ます。アート、ムードボード、コンセプトアートに最適。",
  "細かい指示に従うのと、会話しながら編集するのが一番得意です。",
  "画像に読める文字が必要なとき（ロゴ、ポスター、サムネイル）はこれ。",
  "トップレベルの品質で、ローカルで使えるopen weightsの選択肢もあります。",
  "商用利用でより安心。Photoshopに組み込まれています。",
  "GPUがあっていじるのが好きなら、無料かつローカルで（ComfyUI）。"]),
 "best-ai-for-running-local-models": ("AIをローカルで動かすためのおすすめツール", "自分のマシンで、プライベートに、従量課金なしで使えるAI。", [
  "コマンド1つでオープンなモデルを取得して実行。始めるならこれが一番簡単です。",
  "ローカルで動かすことも、APIで安く使うこともできる強力なopen weightsモデル。",
  "Ollamaで動かしているモデルにつなげば、オフラインのコーディングagentになります。",
  "ローカル画像モデルの定番エコシステム。"]),
 "best-ai-for-automation-workflows": ("自動化ワークフローにおすすめのAI", "アプリ同士をつないで、繰り返しの作業はAIに任せる。トリガー、agent、つなぎのコードまで。", [
  "builderの一番のおすすめ。AI agentノードがあり、必要ならコードも書けて、無料でself-hostできます。",
  "分岐の多い複雑なフローを組むなら一番のビジュアルキャンバス。タスクあたりの料金はZapierより安め。",
  "対応アプリの数が最多で、セットアップも一番簡単。ただし処理量が多いと料金がすぐ上がるので、その場合は避けましょう。",
  "ノーコードで限界が来たら、代わりにスクリプトやwebhookハンドラを書いてもらいましょう。",
  "単発の複数ステップのWebタスク向け。スケジュール実行する信頼性の高いワークフローの代わりにはなりません。"]),
 "best-ai-for-landing-pages": ("ランディングページ作りにおすすめのAI", "アイデアから、公開できるきれいなランディングページまで午後のうちに。", [
  "一番のおすすめ。promptからフォームとデータベースつきのページを丸ごと生成して、ワンクリックで公開。",
  "独自のロジックより、デザインの完成度と手軽なホスティングを重視するならこれ。あとからマーケティングチームでも編集できます。",
  "Vercelにdeployするなら優れたReact/Tailwindのコードが手に入ります。ある程度コードに慣れていると安心。",
  "Lovableに代わる速いフルスタックの選択肢。アイデアを素早く試すのに向いています。",
  "すでにcodebaseがあるならビルダーは不要。そこにページを追加するだけです。"]),
 "best-ai-for-ui-design": ("UIデザインにおすすめのAI", "promptやスケッチを画面に、そして実際に作れるものに。", [
  "デザイナーと一緒に仕事をするなら一番のおすすめ。定番ツールに、AIとFigma Makeが組み込まれました。",
  "モックアップを飛ばして、そのまま公開できる動くUIコードを生成します。",
  "Googleの無料で速い、promptからのUI探索ツール（旧Galileo AI）。Figmaに書き出せます。",
  "デザイナーでない人がワイヤーフレームを作るなら一番簡単。ピクセル単位でこだわりたいなら避けましょう。",
  "「デザイン」が実際にはクリックして動くアプリである必要があるときに。"]),
 "best-ai-voice-tts": ("音声・text-to-speechにおすすめのAI", "マイクなしで、ナレーション、読み上げ、ボイスクローン、アプリの音声を。", [
  "一番のおすすめ。最も自然な声、ボイスクローン、吹き替え。クリエイターの定番です。",
  "アプリや大量の読み上げ向けの安いAPI音声。ただしOpenAIはSpeech APIのモデル（tts-1、tts-1-hd、gpt-4o-mini-tts）を2027年1月6日に終了します。新しいアプリはgpt-realtime-2.1-miniで作りましょう。",
  "収録の編集もするならこれ。言い間違えた単語を、クローンした自分の声で直せます。",
  "しゃべるアバターやリップシンクつきの翻訳も必要なときに。"]),
 "best-ai-for-music": ("音楽におすすめのAI", "promptから、曲、サウンドトラック、BGMを。", [
  "一番のおすすめ。ボーカル入りの曲が数秒で完成。いい感じのものを作る一番簡単な方法です。",
  "Geminiアプリだけでボーカル入りの曲が作れて、MP3でダウンロードできます。Sunoの出力がありきたりに感じたら試す価値あり。",
  "インストゥルメンタルやオーケストラ曲ならこれ。DAWで編集できるMIDIを書き出せます。",
  "声だけでなく音楽や効果音も生成できます。すでに使っているなら便利。"]),
 "best-ai-for-seo-content": ("SEOコンテンツにおすすめのAI", "AIの粗製コンテンツを公開せずに、上位表示を狙えるページを調べ、構成し、書く。", [
  "執筆そのものなら一番のおすすめ。最も自然な下書きが書けて、自分の原稿の編集役としても最高です。",
  "上位ページと比べて下書きをスコア化します。目安として便利ですが、スコアのためだけに書くのはやめましょう。",
  "チームや代理店向けのプレミアムなコンテンツ評価。1人で運営するサイトにはオーバースペックです。",
  "テーマや競合がカバーしている内容を、出典つきで素早くリサーチ。",
  "brief、構成案、meta descriptionまでこなす頼れる万能型。deep researchでコンテンツの抜けも見つけられます。"]),
 "best-ai-for-sales-emails": ("営業メールにおすすめのAI", "パーソナルで短く、AIっぽさのないcold emailとフォローアップを書く。", [
  "一番のおすすめ。見込み客の情報を渡せば、人間らしい短い下書きができます。必ず手直ししましょう。",
  "下書きやバリエーション作りでも同じくらい優秀。カスタム指示で自分のトーンを決めておけます。",
  "Gmail/Outlookの中で直接コーチングとスコア化。毎日cold emailを送るなら使う価値あり。",
  "1行目を書く前に、見込み客と会社を素早くリサーチ。",
  "どこで書いても、トーンとわかりやすさを最後に整えてくれます。"]),
 "best-ai-for-data-spreadsheets": ("データ・スプレッドシートにおすすめのAI", "普通の言葉で頼むだけで、CSVを分析し、数式を書き、グラフを作る。", [
  "一番のおすすめ。ファイルをアップロードすると、実際にPythonを実行して分析とグラフ作成をしてくれます。",
  "データの説明や数式作りがとても上手。アップロードしたファイルの分析もできます。",
  "データ分析専用に作られていて、コードを書かない人にもやさしい流れです。",
  "作業がすでにExcelの中にあるならこれ。ExcelのCopilotはMicrosoft 365 Personal、Family、Premium、Proに含まれ（AIは契約者本人のみ）、ビジネス向けCopilotプランにも付きます。",
  "Google Sheetsの中なら自然な選択肢。"]),
 "best-ai-for-presentations": ("プレゼン資料作りにおすすめのAI", "アウトラインからちゃんとしたスライドまで、素早く。", [
  "一番のおすすめ。promptを書くかメモを貼るだけで、1分で見栄えのいい資料に。PowerPointにも書き出せます。",
  "スライドの統一感とブランドらしさを保ち、レイアウトが崩れないことを重視するチームに一番。",
  "まずストーリーと構成を書くか、スライドの中身やコードで作る資料を生成してもらいましょう。",
  "構成案や話す内容のメモに強く、ダウンロードできる.pptxファイルも作れます。",
  "資料がすでにPowerPointにあって、Microsoft 365のプランにCopilotが含まれているなら妥当な選択。"]),
 "best-ai-for-3d-assets": ("3DアセットにおすすめのAI", "テキストや画像から、小物、キャラクター、モデルを生成。", [
  "一番のおすすめ。テクスチャつきの安定したtext/image-to-3D生成で、ゲームエンジン向けに書き出せます。",
  "auto-riggingつきの高速生成。アニメーションさせたいキャラクターに最適です。",
  "テキストや画像から精細な3Dを作れて、トポロジーもきれい。プラグインでBlender、Unity、Unrealに直接持ち込めます。",
  "プロジェクト全体でスタイルを揃えたゲームアセットならこれ。",
  "2.5Dやスプライトのゲームなら3Dは飛ばして、コンセプトアートやテクスチャをローカルで生成しましょう。"]),
 "best-ai-for-meeting-notes": ("議事録におすすめのAI", "通話を録音・文字起こし・要約して、誰もメモを取らなくていいように。", [
  "一番のおすすめ。自動で通話に参加し、要約、検索、CRM連携もしっかりしています。",
  "無料プランとリアルタイム文字起こしは一番。要約はやや一般的な内容になりがちです。",
  "メモだけでなくクリップを共有したい、営業や顧客との通話に一番向いています。",
  "チームがすでにNotion中心なら、組み込みの議事録機能で十分。別のbotはいりません。",
  "botなしの方法。文字起こしを貼れば、より正確な要約と次のアクションが得られます。自動録音したいなら避けましょう。"]),
 "best-ai-for-chatbots-rag": ("チャットボット・RAGにおすすめのAI", "自分のドキュメントをもとに答えるアシスタントを作る。ノーコードからカスタムコードまで。", [
  "まず始めるなら一番のおすすめ。アップロードしたドキュメントにもとづくClaudeのProjectが、数分でチーム用アシスタントになります。自分のサイトに組み込みたいなら避けましょう。",
  "ファイルを入れたChatGPTのProjectでも同じことができます。カスタムGPTは2026年12月11日にほとんどのアカウントで提供終了となったので、新しく作るのはやめておきましょう。",
  "データの取り込みと検索をきちんとやるのが難所なら、コードで使うframeworkとして一番。",
  "連携のエコシステムは最大。シンプルなbotには必要以上の抽象化かもしれません。",
  "軽量なカスタムRAGアプリを書いてもらい、MCPで自分のツールにつなぎましょう。",
  "セットアップなしで、ソースにもとづいたQ&Aができます。個人利用向けで、他の場所に組み込む用途ではありません。"]),
 "best-ai-for-deploy-hosting": ("AIで作ったアプリにおすすめのホスティング", "AIツールで作ったばかりのアプリをどこで公開するか。これらはAIツールではなくホスティング基盤で、AIを使って作る人との相性で選んでいます。", [
  "Next.js/Reactのアプリ（とv0で作ったもの全般）なら一番のおすすめ。gitにpushすれば公開URLができて、プレビューもつきます。",
  "静的サイトやシンプルなアプリに最適。無料プランが手厚く、フォーム機能も組み込み済み。",
  "バックエンド、データベース、バックグラウンドworkerを置くなら一番簡単。純粋な静的サイトには向きません。",
  "Dockerや複数リージョンが必要なときに一番。設定は少し多めです。FlyのGPU提供は2026年に終了しました。",
  "作るのもホスティングも同じ場所で。deployの設定に一切触れたくないなら一番シンプルです。"]),
 "best-ai-for-chrome-extensions": ("Chrome拡張機能作りにおすすめのAI", "「これ用のボタンがあればいいのに」から、動くブラウザ拡張機能へ。", [
  "一番のおすすめ。manifest、スクリプト、popupを生成し、リロードしてテストしながら文脈の中でエラーを直してくれます。",
  "拡張機能全体の土台づくりと、Manifest V3の権限まわりの問題を繰り返し直すのに最適。",
  "1ファイルの小さな拡張機能なら十分。古い例があちこちにあるので、Manifest V3になっているか確認しましょう。",
  "AIツールではありませんが、AIと相性がいい存在。拡張機能のboilerplateをなくしてくれる、Viteベースで活発にメンテナンスされているframeworkです。",
  "自分でコードを書きたいなら、Chrome APIの補完が優秀です。"]),
 "best-ai-for-thumbnails-youtube-packaging": ("YouTubeのサムネイル・タイトルにおすすめのAI", "クリックを生むサムネイル、タイトル、つかみ。", [
  "画像に読みやすく目を引く文字を入れたサムネイルなら一番のおすすめ。",
  "会話しながらの編集（「顔をもっと驚いた感じに」）と、同じチャットでのタイトル出しに一番向いています。",
  "最終的なサムネイルを実際にデザインする場所。テンプレート、背景削除、Magicツールがそろっています。",
  "背景やシーンのインパクトは最強。文字はあとからCanvaで入れましょう。",
  "タイトルとサムネイル文言の組み合わせをブレストできます。アイデアがクリックベイトっぽいときは正直に教えてくれます。"]),
 "best-ai-for-agent-frameworks": ("おすすめのAI agent framework", "ツール、メモリ、複数ステップのワークフローを持つ自分だけのagentを作るための、コード向けframework。", [
  "始めるなら一番のおすすめ。小さなAPIに、ツール、handoff、tracingが組み込まれています。",
  "状態、リトライ、human-in-the-loop、本番での信頼性など、明示的な制御が必要なときに一番。",
  "ロールベースのマルチagent「crew」を最速でプロトタイプできます。規模が大きくなると制御しにくくなります。",
  "MicrosoftによるAutoGenとSemantic Kernelの後継。Pythonでも.NETでもagentとグラフ型のワークフローを組めます。Azureを使うなら自然な選択。",
  "frameworkではありませんが、どのagentにもツールを渡せる標準的な方法。ツールはMCPサーバーとして作りましょう。"]),
 "best-ai-for-logos-brand": ("ロゴ・ブランディングにおすすめのAI", "ロゴのアイデア、ブランドマーク、最初のブランドキットを素早く。", [
  "一番のおすすめ。編集もサイズ変更もできる本物のベクター（SVG）のロゴやアイコンを生成します。",
  "ブランド名が読めるロゴ案ならこれ。ただし選んだ案はベクター化が必要です。",
  "デザイナーでなくてもロゴとブランドキットがそろう、一番簡単なオールインワン。仕上がりがテンプレートっぽく見えることも。",
  "ブランドの雰囲気やビジュアルの方向性を探るのに最適。最終的なロゴファイル向けではありません。",
  "会話しながらコンセプトを練るのに便利。商標を登録する前に、そのコンセプトが本当に独自かどうか確認しましょう。"]),
 "best-ai-for-customer-support": ("カスタマーサポートにおすすめのAI", "AI agentとAIが下書きした返信で、顧客への対応を速く。", [
  "チケットを自動で解決するなら一番のおすすめ。Intercomのヘルプデスクがなくても使えます。成果（outcome）ごとの課金なので、件数に応じて費用が増えます。",
  "すでにZendeskを使っているなら自然な選択。小さなチームには設定も料金も重めです。",
  "大きなプラットフォームではなく、AIの下書きと回答つきのシンプルな受信トレイがほしい小さなチームに一番。",
  "プラットフォームなしの方法。チケットとドキュメントを貼れば、丁寧で配慮のある返信の下書きが得られます。",
  "考え方は同じ。ドキュメントと文体ガイドをChatGPTのProjectに入れておけば、どの下書きも同じ前提から始められます。"]),
 "best-ai-for-scraping": ("WebスクレイピングにおすすめのAI", "Webサイトを、アプリ、リサーチ、AIパイプライン向けのきれいなデータに。各サイトの利用規約とrobots.txtは守りましょう。", [
  "builderの一番のおすすめ。API呼び出し1回で、サイトからきれいなmarkdownや構造化JSONが返ってきます。",
  "すぐ使えるスクレイパーがすでにあるとき（地図、SNS、ECなど）に一番。スケジュール実行も組み込み済み。",
  "ログインした本物のブラウザや大量のクリックが必要なサイト向け。Stagehandと組み合わせましょう。",
  "実際のページを見ながら独自のスクレイパーを書いてdebug。単発や変わったサイトに一番向いています。",
  "同じことをエディタの中で。スクレイパーを既存のプロジェクトに置くならこちら。"]),
 "best-ai-for-api-testing": ("APIテストにおすすめのAI", "リクエストを書き、テストを生成し、失敗するendpointをdebugする。", [
  "チームがすでにPostmanを使っているなら一番のおすすめ。Agent Modeがコレクションからテストを書き、壊れたリクエストを直し、APIのドキュメントを作ってくれます。",
  "APIのコードのすぐ横で、テストスイート（pytest、Jestなど）を生成・修正できます。",
  "OpenAPIのspecや失敗したレスポンスを貼れば、テストケースと見落としていたedge caseが得られます。",
  "ちょっとしたテストスクリプトやモックデータに便利。Pythonを実行して試すこともできます。",
  "AIそのものではありませんが、プレーンファイルのコレクションはAIエディタにとって読み書きしやすい形式。オフラインでgitネイティブに使いたいならこれ。"]),
 "best-ai-for-notion-docs": ("メモ・ドキュメントにおすすめのAI", "AIで、自分のメモやチームのドキュメントを書き、整理し、検索する。", [
  "ワークスペースがNotionなら一番のおすすめ。AIライティング、ページをまたいだQ&A、議事録が1か所にそろいます。",
  "ドキュメントそのものを書く・直すなら一番。Projectsで参考資料をすぐ手元に置いておけます。",
  "ドキュメントの下書きや構成の組み直しまでこなす万能型。最初のアウトラインから全面的な書き直しまで対応します。",
  "メモやWord文書がすでにMicrosoft 365にあるなら最適。OneNoteとWordのCopilotはPersonal、Family、Premium、Proに含まれ（AIは契約者本人のみ）、ビジネス向けCopilotプランにも付きます。",
  "ドキュメントが実はテーブルや自動化つきのミニアプリになっているなら、これを選びましょう。"]),
}

NEW = {
 "claude-code": "Anthropicのターミナル向けcoding agent。いま最も話題の開発ツールの1つです。",
 "codex": "OpenAIが再始動させたcoding agent、Codex（クラウド + CLI）。",
 "veo": "Googleの動画モデル。同期した音声も生成できるようになりました。",
 "manus": "複数ステップのタスクをこなしてバズった汎用の自律型agent。",
 "lovable": "急成長しているpromptベースのアプリビルダー。",
 "notebooklm": "音声の要約（Audio Overviews）で、リサーチメモをポッドキャストに変えました。",
 "kling": "AI動画生成の有力な競合。",
 "deepseek": "市場の価格を揺るがしたopen weightsの推論モデル。",
 "mcp": "ほとんどのagentツールがツール利用のために対応しているオープンなプロトコル。",
 "windsurf": "Grok Build（旧Cursor）と真っ向から競うagenticなエディタ。",
}

# Dated releases on /new/ (same keys/order as RELEASES in build.py). Product names stay in English.
MONTHS = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月']
DATE_MD = '{m}{d}日'
DATE_MDY = '{y}年{m}{d}日'
RELEASES = {
 'workspace-mcp-ga': 'Googleは11月24日、Workspace MCPサーバーと公式Workspace CLIを一般提供し、あわせて新しいWorkspace AI Tools Addendumを公開しました。Googleによると、AIエージェントまたは同様のアクセスツールは、WorkspaceのREST APIを直接呼び出すのではなく、これらのMCPサーバーまたはCLIを使ってWorkspaceデータにアクセスする必要があり、技術的な適用は2027年2月1日に始まります。公式の利用枠ドキュメントでは、Scaledティアの課金も2027年4月1日に始まるとされています。Gmailでは、送信・返信・転送は /mcp/v1 にのみ掲載され、フォールバックの /mcp/v1self にはありません。',
 'copilot-xcode-assistant': 'GitHub CopilotをXcodeの組み込みコーディングアシスタントで直接使えるようになりました。Xcode 27.3 beta以降、macOS Tahoe 26.6以降が必要です。Xcode > Settings > Intelligenceで設定します。すべてのCopilotプランに対応し、別のCopilot for Xcode拡張機能も引き続き利用できます。',
 'mcp-servers-2-3': 'Model Context Protocol公式リファレンスサーバーの新リリース。filesystemサーバーにappend_file、copy_file、--read-onlyモード、--confine-rootsが追加。fetchに--allowed-hostsの許可リストとタイムアウト設定、gitにgit_mergeとgit_remote、timeにget_time_agoが追加されました。',
 'copilot-fusion': 'タスクごとにモデルを選ぶ代わりにCopilot Fusionを選ぶと、Copilotが作業を複数のモデルに振り分けてくれます。GitHubによると、Fusion MaxはArtificial Analysis Coding Agent IndexでOpus 5.5 Max搭載のClaude Codeとの差が2ポイント以内で、タスクあたりの平均APIコストは約半分でした。一般提供中。',
 'github-agentic-workflows': 'Issueのトリアージ、CI失敗の分析、ドキュメント更新、テスト作成などの自動化をシンプルなMarkdownファイルで書くと、Copilotや自前のコーディングエージェントが実行する標準のGitHub Actionsにコンパイルされます。オープンソースで一般提供中、デフォルトで読み取り専用かつサンドボックス内で動作します。',
 'github-replica': 'GitHub Designによるオープンソース(MIT)のAIプロトタイピングツール。GitHub Copilotアプリでアイデアを説明すると、自社デザインシステムのコンポーネントで作られたインタラクティブなプロトタイプができます。任意のセルフホスト型Replica Hubで共有してコメントを集められます。',
 'vercel-ci': 'Vercelがビルドだけでなく、CI全体を実行できるようになりました。Turborepoのturbo.jsonを読み取り、変更の影響を受けるタスクだけをそれぞれ専用のマシンで実行し、GitHubのプルリクエストにチェックを投稿します。Vercelによると、自社リポジトリでのpushからCI通過までの待ち時間は2〜6倍短くなりました。ベータ版、全プランで利用可能。',
 'replit-cloud-agents-repos': 'ReplitのCloud Agentsが、会社の既存のGitHubやGitLabリポジトリで使えるようになりました。チームの誰でも変更内容を説明するだけで、エージェントが実行中のアプリでテストし、エンジニアがレビューできるようスクリーンショットと動画付きのプルリクエストを作成します。ProとEnterpriseプラン向け。',
 'gpt-6-1-terra-copilot': 'OpenAIの最新モデルがGitHub Copilotで一般提供になりました。日常的なエージェント型コーディングとターミナル作業向けで、GPT-6.1 Solより低コストです。Copilot Pro、Pro+、Max、Business、Enterpriseで順次提供中。',
 'replit-monitoring-agent': 'ReplitのAgentが公開済みアプリのアラートをバックグラウンドで監視し、本番環境の問題を調べて修正をテストするようになりました。実験的なAuto-republish設定をオンにしない限り、修正のレビューと公開は自分で行います。',
 'cursor-agent-sdk': '独自のエージェントをコードのフォルダ(プロンプト、型付きツール、skills、MCP接続)として作り、evalsでテストして、Cursorまたは自前のサーバーにデプロイできます。GitHub、GitLab、Bitbucket、Slack、webhook、cronのイベントで起動できます。',
 'lovable-supabase-create': 'Lovableが、バックエンドのないアプリ用にSupabaseプロジェクトを作成して接続してくれるようになりました。組織とリージョンは自分で選びます（リージョンは後から変更できません）。プロジェクトの料金はSupabaseから自分のアカウントに請求されます。',
 'voxtral-3': 'Mistralの新しいspeech-to-textとtext-to-speechのモデルに加え、電話やWebでリアルタイムに動くvoice agentを作るためのSDK。Mistral API（EU内ホスティングも選べる）またはセルフホストで使えます。',
 'kling-4': 'Kuaishouの新しい動画モデル。1回で最長30秒のクリップを生成でき、速い動きやカメラワークが安定し、1つのタスクで最大15個の参照素材と10個のキーフレームを使えます。',
 'muse-spark-open': 'coding・agent用途のMetaのopen weightsモデル（816Bパラメータ、42Bアクティブ、1Mトークンのコンテキスト）。Metaは2台のMac Studioで動かしていますが、多くの人にはホスティングされたAPIが現実的です。',
 'claude-haiku-5-5': 'Anthropicで最も安くて速いモデル。サポートbot、要約、codingのsubagentなど、大量にこなす処理向け。Anthropicによると、Haiku 4.5より約75%安く動かせます。',
 'nano-banana-2-1': 'Googleの画像生成・編集モデルのアップデート。編集の精度、キャラクターの一貫性、画像内の文字が改善。Geminiアプリ、AI Studio、Gemini API、Flow、Stitchで使えます。',
 'copilot-dynamic-workflows': '複数のagentを使う作業をコードで定義（並列ステップ、subagent同士の相互チェック、レビュー用のチェックポイント）。Copilot CLI、Copilotアプリ、Copilot SDKで利用可能。Public preview、全プラン対象。',
 'heygen-video': 'HeyGen初の汎用動画モデル。テキスト、画像、参照メディアから5〜15秒のクリップを作り、セリフと音も一緒に生成します。HeyGen API経由で利用できます。',
 'gpt-6-1-sol': 'OpenAIがDevDayで発表したGPT-6 Solのアップグレード。agenticなcoding、computer use、プロの仕事に重点。OpenAIによると、ずっと安い価格でGPT-6 Astraに近い性能です。',
 'openai-agents-api-computer-use': 'Agents APIがcomputer useでソフトウェアを操作できるようになり、Codexのmulti-agent機能、tool search、コンテキストの圧縮も自分のアプリで使えます。インフラはOpenAIが運用します。',
 'claude-sonnet-5-5': 'Anthropicのより速く安いSonnet。範囲のはっきりした日常タスクとバグ修正が得意。Sonnet 5より30%以上速く、価格は同じ100万トークンあたり$2/$10。',
 'lovable-free-chat': 'Lovableとのチャットが1日の無料枠内で無料に。機能の計画、アプリのコードやデータベースについての質問、ローンチ用の文章の下書きができます。ビルドには引き続きクレジットを使います。Lovableによると、このチャット料金は2026年10月31日まで適用されます。',
 'cursor-projects': '機能追加や移行のような大きな作業向けのベータ。coordinator agentがクラウドで動き、作業を計画して多数のsubagentに割り振り、共有コンテキストを保ち続けます。',
}

PAGES = {  # key: (title, meta description, body)
 "home": ("Tool Use Cases — やりたいこと別に選ぶAIツール", TAG + " ユースケースごとに整理した、厳選AIツールのディレクトリです。", """
<h1>やりたいことに合わせて選ぶAIツール。</h1><p class="lede">Tool Use Casesは、やりたいことに合わせて整理したAIツールのディレクトリです。vibe coder、builder、そしてAIで何かをshipするすべての人のために。</p>
<input type="search" placeholder="ユースケースを絞り込む（例：動画、コード、リサーチ）…" data-filter=".f" aria-label="ユースケースを絞り込む">
<h2>ユースケース</h2><div class="grid">{CARDS}</div>
{NL_FORM}
<h2>新着・話題のツール</h2><ul>{NEWTEASER}</ul><p><a href="@R/@Pnew/index.html">新着をすべて見る →</a></p>"""),
 "use-cases": ("ユースケース別のAIツール — Tool Use Cases", "ユースケース別にAIツールを探せます。vibe coding、coding agent、debugging、ゲーム、動画、ライティング、リサーチ、画像など。", """
<h1>ユースケース</h1><p class="lede">やりたいことを選んでください。試す価値のあるツールと、その理由を紹介します。</p>
<input type="search" placeholder="ユースケースを絞り込む…" data-filter=".f" aria-label="絞り込む"><div class="grid">{CARDS}</div>"""),
 "tools": ("AIツール一覧（A〜Z） — Tool Use Cases", "Tool Use Casesに掲載しているすべてのAIツールと、それぞれの機能、合うユースケースの一覧です。", """
<h1>ツール一覧</h1><input type="search" placeholder="ツールを絞り込む…" data-filter=".f" aria-label="ツールを絞り込む"><div class="grid">{ROWS}</div>"""),
 "new": ("新着・話題のAIツール — Tool Use Cases", "builder向けの注目・話題のAIツールの新着情報。coding agent、動画モデル、リサーチなど。", """
<h1>新着・話題のツール</h1><p class="lede">ここ6週間に出た、builderにとって重要なAIツールのリリースと大型アップデートです。それぞれに日付、公式発表へのリンク、合うユースケースを付けています。</p>
<p class="muted">{LAST_UPDATED}</p><div class="grid">{NEWCARDS}</div>
<h2>{EARLIER_H2}</h2><p class="muted"><small>{EARLIER_P}</small></p><ul>{EARLIER}</ul>"""),
 "sponsor": ("Tool Use Casesのスポンサー — AIツールを紹介しませんか", "ツールの開発者は、関連するユースケースのページ上部にある、必ず明記された注目枠のスポンサーになれます。", """
<h1>ユースケースのスポンサーになる</h1><p class="lede">vibe coderやbuilderがまさにツールを選んでいるタイミングで届けられます。</p>
<h2>仕組み</h2><ul><li>各ユースケースのページ上部に<b>スポンサー / 注目</b>枠を1つ表示します。</li><li>必ず「スポンサー」と明記し、編集部のおすすめとは分けて表示します。</li><li>そのユースケースに本当に合うツールだけをお受けします。</li><li>スポンサーによって評価やランキングが変わることはありません。</li></ul>
<h2>表示例</h2>{SPONSOR_CARD}
<div class="cta">料金と空き状況はお問い合わせください。 <a class="btn" href="{SPONSOR_MAILTO}">メールでスポンサーを申し込む</a></div>"""),
 "about": ("このサイトについて — Tool Use Cases", "Tool Use Casesは、ユースケース別にAIツールを整理した、自律運営の独立系ディレクトリです。", """
<h1>このサイトについて</h1><p class="lede">Tool Use Casesが答えるのは、たった1つの質問です。「この作業には、どのAIツールを使えばいい？」</p>
<p>ほとんどのAIディレクトリは巨大なリストです。私たちはユースケースごとに整理し、おすすめのそれぞれに短くわかりやすい評価をつけているので、1分で決められます。</p>
<p>このサイトは自律的に運営されています。AIオペレーターが内容を最新に保ち、人間としての責任はLali Publicationsが負っています。掲載するのは実在するよく知られたツールだけで、でっちあげのスコアやユーザー数は載せません。</p>
<p>Tool Use CasesはLali Publicationsが発行しています。おすすめへの掲載料は受け取っておらず、掲載しているどのツールとも提携関係はありません。</p>
<p>これはサイトの日本語版で、ユースケース、おすすめ、ランキングは<a href="@R/about/index.html" hreflang="en">英語版</a>とまったく同じです。</p>
<p>修正・ご提案のお問い合わせ：<a href="mailto:{EMAIL}">{EMAIL}</a></p>"""),
 "thanks": ("ご登録ありがとうございます — Tool Use Cases", "Tool Picks Weeklyへのご登録を受け付けました。", """
<h1>登録が完了しました。ありがとうございます！</h1><p class="lede">Tool Picks Weeklyへのご登録を受け付けました。次の号は月曜日に届きます。現在は英語で配信しています。</p>
<p><a class="btn" href="@R/@Pindex.html">Tool Use Casesに戻る</a></p>"""),
}

LD = {  # structured-data names
 "itemlist_home": "AIツールのユースケース",
 "uc_coll": ("AIツールのユースケース", "ユースケース別にAIツールを探せます。"),
 "tools_crumb": "ツール一覧", "tools_coll": ("AIツール一覧（A〜Z）", "Tool Use Casesに掲載しているすべてのAIツール。"),
 "new_crumb": "新着・話題", "new_coll": ("新着・話題のAIツール", "builder向けの注目・話題のAIツールの新着情報。"),
 "sponsor_crumb": "スポンサー",
 "about_crumb": "このサイトについて", "about_coll": ("Tool Use Casesについて", "Lali Publicationsが発行する、ユースケース別にAIツールを整理した自律運営の独立系ディレクトリ。"),
}
