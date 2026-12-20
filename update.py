import os
import json
import urllib.request
import urllib.error
import re
from datetime import datetime, timezone, timedelta

# --- Configuration ---
M3U_FILE = "live.m3u"

# Placeholder stream URL used for upcoming match rows & heading
# (Most M3U parsers skip entries that don't have a URL line below #EXTINF)
UPCOMING_PLACEHOLDER_URL = "https://viralclub.top/upcoming.m3u8"

# 1. Primary Worker API Configuration (Live & Upcoming)
ENABLE_API_LIVE = True       # Set True to show {DYNAMIC_API_LIVE}, False to hide it
ENABLE_API_UPCOMING = True   # Set True to show {DYNAMIC_UPCOMING_MATCHES}, False to hide it
API_PRIMARY_URL = "https://masfi-tanha.la9730137.workers.dev/api/v1/user.json?username=ROBIN"
API_ALT_URL = "https://masfi-tanha.la9730137.workers.dev/api/v1/user?username=ROBIN"
API_KEY = os.environ.get("STREAM_API_KEY", "").strip()
API_AUTH_TOKEN = os.environ.get("STREAM_API_TOKEN", "").strip()
API_CATEGORY_IDS = []

# 2. Secondary GitHub Sports M3U Playlist
ENABLE_SPORTS_M3U = False  # Set True to show Sports_data.m3u, False to hide it
SPORTS_M3U_URL = "https://raw.githubusercontent.com/sm-monirulislam/Upcoming-and-Live-Sports-Data/refs/heads/main/Sports_data.m3u"

# Set to True if you want all Sports_data.m3u channels placed under group-title="Sports Live",
# or False to keep their original group-title ("Cricket", "Football", "Others", etc.)
OVERRIDE_SPORTS_M3U_GROUP = True

# 3. External Movie Playlist URLs
HINDI_MOVIES_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/hindimovies.m3u"
BENGALI_MOVIES_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/banglamovies.m3u"
ENGLISH_MOVIES_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/englishmovies.m3u"

# --- Template ---
PLAYLIST_TEMPLATE = """#EXTM3U
# Auto-Updated via Actions at: {UPDATE_TIMESTAMP}

# ==========================================
# 🏆 Sports LIVE
# ==========================================

{DYNAMIC_API_LIVE}

{DYNAMIC_SPORTS_M3U}

# ==========================================
# ⏳ Upcoming Matches (BD Time)
# ==========================================

{DYNAMIC_UPCOMING_MATCHES}

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://iili.io/CjUgT6G.th.jpg",T Sports
https://tvsen5.aynaott.com/TndtrtnuAfsdg/tracks-v1a1/mono.ts.m3u8

# #EXTINF:-1 tvg-name="Willow TV" tvg-logo="https://i.ibb.co.com/KpXz60d6/images-17.jpg" group-title="Sports Live",Cricbuzz Live
# http://live.ftpbdlive.com:8080/live/FTPBD-LIVETV/FTPBD-2026/22.m3u8

# #EXTINF:-1 tvg-name="Willow TV" tvg-logo="https://i.ibb.co.com/9HNtwDKJ/images-2.jpg" group-title="Sports Live",Willow TV
# https://tvsen7.aynaott.com/rEBp38Ax/index.m3u8

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/Z6Y14TZ9/images-3.jpg",PTV Sports
http://103.114.11.37:8081/PTV/tracks-v1a1/mono.m3u8?token=sbox

##EXTINF:-1 group-title="Sports Live" tvg-logo="https://dtil.tmsimg.com/assets/s143807_ld_h15_ac.png?lock=720x540",Star Sports 2
#http://103.114.11.37:8081/Star-sports-2/index.m3u8?token=sbox

##EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/YJtbyFB/images-18.jpg",Star Sports Select 1
#http://103.114.11.37:8081/Star-select-1/index.m3u8?token=sbox

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/TFkR87R/images-1.png",Ten Cricket
https://drk6xq0vhn.gpcdn.net/hls/ten_cricket_hd_720/index.m3u8

#EXTINF:-1 tvg-chno="628" channel-id="019de785-3a0f-7a8d-aa40-1bc1d60c9817" tvg-country="GB" tvg-language="eng" group-title="Sports Live" tvg-logo="https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/logos/tnt-sports-1.png",TNT Sports 1
https://tvsen5.aynaott.com/asdfadsf/index.m3u8

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/fhfW0rk/download-4.png",Fifa+
https://d2w9q46ikgrcwx.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-of5cbk3sav3w5/v1/sysdata_s_p_a_fifa_7/samsungheadend_us/latest/main/hls/playlist.m3u8

# #EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/2Yq7tQ3J/images-2.png",Bein Sports
# https://tvsen6.aynaott.com/beinsports/index.m3u8

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://i.ibb.co.com/ym83QZvd/download.png",Bein Sports Extra
https://bein-esp-xumo.amagi.tv/playlistR720P.m3u8

#EXTINF:-1 tvg-id="019efa45-e8e5-7353-a606-b361cf5f42ce" tvg-name="Cricket Gold" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-09/images_dde39b3fb713d4946a32e2c8ad5db00a_playmist_cricket_gold_400x400.jpg" group-title="Sports Live",Cricket Gold
https://tvsen6.aynaott.com/M2W2UR49dmeKbZnmdRzN/index.m3u8

# #EXTINF:-1 group-title="Sports Live" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SONY_SPORTS_TEN_1/images/LOGO_HD/image.png",Sony Sports 1
# https://stream.ottplus.live/live/ten_1_hd_abr/live/ten_1_hd_720/chunks.m3u8

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SONY_SPORTS_TEN_2/images/LOGO_HD/image.png",Sony Sports 2
http://103.114.11.37:8081/Sony-sports-2/tracks-v1a1/mono.m3u8?token=sbox

#EXTINF:-1 group-title="Sports Live" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SONY_SPORTS_TEN_5/images/LOGO_HD/image.png",Sony Sports 3
http://103.114.11.37:8081/Sony-sports-3/tracks-v1a1/mono.m3u8?token=sbox

# #EXTINF:-1 group-title="Sports Live" tvg-logo="https://abusaeeidx.github.io/Tv-Channel-Logo/CricHD/runded/12-by-xfireflix.png" tvg-name="A Sports",A Sports
# https://playztv-apps.pages.dev/a-sports/index.m3u8

#EXTINF:-1 group-title="Sports Live" tvg-id="DDSports.in@HD" tvg-logo="https://i.ibb.co.com/YBKF3Z50/images.png",WWE Superstar
https://dpv6ceilvhyrw.cloudfront.net/en-sub-cc1/index.m3u8

# ==========================================
# 📺 BD TV
# ==========================================

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CjUVOHG.th.jpg",Bangla Vision
https://tvsen5.aynaott.com/tgUzrtunAFgd/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQpLHadezgXahsoVDya0qDQXw81vBZjEgKwQSnyc_m_YQ&s=10",Jalsha Bangla
https://dish.porosh.com.bd/hls/jalshabangla.m3u8

#EXTINF:-1 tvg-id="019de785-3978-7f99-9708-4a0d34e53511" tvg-name="Boishakhi TV" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-02/images_8a69251df11b66c4e85e7a2fe6d89286_playmist_boishakhi_tv_400x400.jpg" group-title="BD TV",Boishakhi TV
https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.postimg.cc/Zqgx8hm1/20260430-184013.png?ref=skym3u.dev",Channel 1
https://drk6xq0vhn.gpcdn.net/hls/channel_1_hd_720/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://tstatic.akash-go.com/cms-ui/images/custom-content/1735556516924.png",Channel 24
http://premiumtvs.space/live/YqXTywueEV/damp2purchase/391.ts

# #EXTINF:-1 group-title="BD TV" tvg-logo="https://www.jagobd.com/wp-content/uploads/2024/11/news21.jpg",News 21
#http://103.190.133.68:1935/news21live/live/playlist.m3u8

# #EXTINF:-1 tvg-id="NagorikTV.bd" tvg-logo="https://i.postimg.cc/Z54fVGww/20240822_230947.png" tvg-chno="90" group-title="BD TV",Nagorik TV

#EXTINF:-1 tvg-id="local.264717e2eb106e90" tvg-name="SRK" tvg-logo="https://asset.bioscopelive.com/uploads/images/2025/08/11/thumbnails_58ebcef1efcc65837557de15952d2643_goplay_srk_tv_landscape.jpg" tvg-chno="108" group-title="BD TV",SRK
https://srknowapp.ncare.live/srktvhlswodrm/srktv.stream/playlist.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CeMZ8fs.th.png",ATN News
https://tvsen6.aynaott.com/da6WMXAksrtyhFg/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/fV9sQ582/images-16.jpg",Rana Cable TV
https://ranacable.duckdns.org/RanaMovie/tracks-v1a1/mono.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CjUEHuV.th.jpg",Somoy TV
https://tvsen6.aynaott.com/4XcqdofghuAsdsdfS/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CjUX1CN.th.png",News 24
https://tvsen6.aynaott.com/dsrhshRAfAvfsde/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CjUTzjj.th.jpg",DBC News
https://tvsen6.aynaott.com/pF66TkzxfnunSFSdS/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/C5XhmFV.png",NTV
https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/ntvuk00332211.stream/playlist.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://6rgfinyqha.gpcdn.net/uploads/images/2026/11/09/images_42c7bce47c64da73636596cb922d4ff3_goplay_channel_9.png",Channel 9
https://drk6xq0vhn.gpcdn.net/hls/channel_9.m3u8

#EXTINF:-1 group-title="BD TV" tvg-name="Deepto" tvg-logo="https://i.postimg.cc/bYSFJHG9/20240822-230812.png?ref=skym3u.dev",Deepto
https://byphdgllyk.gpcdn.net/hls/deeptotv/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/TxDnNNC9/1000109104.png",Ayna TV
https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/ayna.stream/tracks-v1a1/mono.m3u8

#EXTINF:-1 tvg-logo="https://iili.io/CeM6ooG.th.jpg" group-title="BD TV",RTV
https://tvsen6.aynaott.com/rtv/tracks-v1a1/mono.ts.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-01/images_99c9ba1977777337bdc037f79ed921ea_playmist_channel_i_500x296.jpg",Channel I
https://tvsen6.aynaott.com/FNHpYdAfsdrhgAdfsw/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CjpNgix.th.jpg",Ekhon TV
https://tvsen6.aynaott.com/fbgZdfyjudjdj/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/CwNc0IS.th.jpg",Desh TV
https://tvsen6.aynaott.com/ryFkXfhmSFDfggA/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://upload.wikimedia.org/wikipedia/en/d/d7/Duronto_TV_Logo.png",DURONTO TV
http://103.114.11.37:8081/Duronto/tracks-v1a1/mono.m3u8?token=sbox

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co/jhPSkLR/Picsart-23-06-07-10-30-19-289.png",SA TV
https://nkafmbewiff.gpcdn.net/tile_3/1080p.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co/LnTmZLD/Picsart-23-06-07-10-15-30-064.png",Bangla Tv
https://drk6xq0vhn.gpcdn.net/hls/bangla_tv_hd_720/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/cKwm7GSD/download-3.png",Deshe Tv
https://deshitv.deshitv24.net/live/myStream/playlist.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/rRjBxb5R/download-5.jpg",Independent TV
https://drk6xq0vhn.gpcdn.net/hls/independent_tv_720/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-id="019de785-397a-7df0-b523-b00c861be256" tvg-name="Mohona TV" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-02/images_1c2c83a36e990c46964ce6ef25528d84_playmist_mohona_tv400x400.jpg",Mohona TV
https://tvsen6.aynaott.com/tnuxfnunffynyunudn/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://s4.gifyu.com/images/image534fa27d7683f33d.png",Ekushey TV
https://tvsen6.aynaott.com/y4mEVZNAAGbbZX/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/C5X9K1j.md.png",Ekattor TV
https://nkafmbewiff.gpcdn.net/tile_1/1080p.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/C74OoNa.th.png",Jamuna TV
https://tvsen6.aynaott.com/KGdZEdA7qzsdtjAd/index.m3u8

# #EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/zD6f8mT/images-3.png",Channel 9
# https://nkafmbewiff.gpcdn.net/tile_7/master.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/zh8zDdmp/5.jpg",Thikana Tv
https://5dd3981940faa.streamlock.net/thikanatv/thikanatv/playlist.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://i.ibb.co.com/21Jj6JyF/sanonda.jpg",Sanonda TV
http://27.124.71.27/Sun_Bangla/index.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://iili.io/ClcgnwX.th.jpg",Bangla Natok
https://vods2.aynaott.com/gseriesDrama/tracks-v1a1/mono.ts.m3u8

#EXTINF:-1 group-title="BD TV" tvg-logo="https://imglink.cc/cdn/B1Dn0E5UKs.png",Movie Bangla
https://m.mxonlive.xyz/proxy-5441/auto_proxy.php?url=http://alvetv.com/moviebanglatv/8080/index.m3u8

# ==========================================
# 📺 INDIAN BANGLA TV
# ==========================================

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CEtU2af.th.jpg",ZEE Bangla
https://d1rc86nwwc9fag.cloudfront.net/260723/smil:zeebangla.smil/chunklist_b896000.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CEtU2af.th.jpg",ZEE Bangla [Backup]
https://raw.githubusercontent.com/ahan443/vibe-tv/refs/heads/main/ZeeBanglaHD.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://i.imgur.com/lLhY3yS.jpeg",Jalsha Movies
http://live.balajibroadband.com:3500/live/457.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://i.imgur.com/lLhY3yS.jpeg",Jalsha Movies [Backup]
http://103.114.11.37:8081/Jalsha-Movies/index.m3u8?token=sbox

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CEtU2af.th.jpg",Colors Bangla Cinema
http://live.balajibroadband.com:3500/live/756.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CE2C1G2.th.jpg",Star Jalsa
https://da86m1sqpm3o0.cloudfront.net/28072023/smil:starjalsha.smil/chunklist_b1928000.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CwNMSCN.th.jpg",ZEE Bangla Sonar
https://drk6xq0vhn.gpcdn.net/hls/zee_bangla_cinema_e7kn3tv8qp5lx2z.m3u8

#EXTINF:-1 tvg-id="019de785-399f-7d6a-9f41-dc7f834b3300" tvg-name="TV9 Bangla" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-02/images_4c08302f7fbe506a998e74c89fcf08ac_playmist_tv9_bangla_400x400.jpg" group-title="Indian Bangla",TV9 Bangla
https://dyjmyiv3bp2ez.cloudfront.net/pub-iotv9banaen8yq/liveabr/playlist.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/Ckk5qiv.th.jpg",ZB Cinema
https://server.zillarbarta.com/ZBCINEMA/index.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CwN1YYJ.th.jpg",Enter 10
https://live-bangla.akamaized.net/liveabr/pub-iobanglakp3sff/live_240p/chunks.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CjpIwzb.th.jpg",COLORS Bangla
https://yupptvcatchupire.yuppcdn.net/preview/colorsbanglahd/800.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CjL1Wnj.th.png",Rongeen TV
https://server.thelegitpro.in/rongeentv/rongeentv/index.m3u8

# #EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CjLENsf.th.jpg",Akash Ath
# https://allinonereborn2.online/livtest3/stream_proxy.php?url=https%3A%2F%2Fallinonereborn2.online%2Fsony-new%2Fplaylists%2Fsony_aath.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/Ce1euqu.th.jpg",Sun Bangla
http://27.124.71.27/Sun_Bangla/index.m3u8

#EXTINF:-1 tvg-id="019de785-39a3-74dd-8ef6-fbe0295e1222" tvg-name="kolkata TV" tvg-logo="https://web.aynaott.com/storage/019dd92f-107c-7056-9e79-e5233f6e51d9/uploads/images/2026-07-02/images_067234e427ca902620258631b762cea8_playmist_kolkata_tv_400x400.jpg" group-title="Indian Bangla",kolkata TV
https://tvsen6.aynaott.com/kolkatatv/index.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CwOJwUx.th.jpg",Sony Ath
http://27.124.71.27/Sony_Aath/index.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CwOJwUx.th.jpg",Sony Ath [Backup]
http://103.114.11.37:8081/Sony-8/tracks-v1a1/mono.m3u8?token=sbox

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://iili.io/CwN0v0g.th.jpg",Bangla Plus
https://live-stream.utkalbongo.com/hls/livebanglatvstream.m3u8

#EXTINF:-1 group-title="Indian Bangla" tvg-logo="https://i.ibb.co/GyDcpFZ/Aaj-tak-logo.png",Aaj Tak Bangla
https://aajtaklive-amd.akamaized.net/hls/live/2014416/aajtak/aajtaklive/live_720p/chunks.m3u8

# ==========================================
# 📺 MUSIC TV
# ==========================================

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://tubextra.b-cdn.net/images.png",YRF Music HD
https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg01412-xiaomiasia-yrfmusic-xiaomi/playlist.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://pub-dbd59bcc344f405ab5a1f9697b81831f.r2.dev/zoom.webp",Zoom
https://d2esfk1pb9cdob.cloudfront.net/chunklist_1.m3u8

#EXTINF:-1 tvg-id="9XJalwa.in" tvg-name="9X Jalwa" tvg-logo="https://i.imgur.com/qubgOi5.png" tvg-chno="236" group-title="Indian Music",9X Jalwa
https://d3kdywbtdfbp9z.cloudfront.net/v1/manifest/93ce20f0f52760bf38be911ff4c91ed02aa2fd92/dff423e0-3c82-46d6-9ecb-3baa96b5694a/70fca4d1-156e-4c03-baa4-9a4b602e33d5/0.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-id="9XJhakaas.in" tvg-name="9X Jhakaas" tvg-logo="https://dtil.tmsimg.com/assets/s90012_ld_h15_aa.png?lock=720x540" tvg-chno="239",9X Jhakaas
https://wiselp.wiseplayout.com/9X_Jhakaas/master.m3u8

#EXTINF:-1 tvg-id="9XM.in" tvg-name="9XM" tvg-logo="https://dtil.tmsimg.com/assets/s77447_ld_h15_aa.png?lock=720x540" tvg-chno="241" group-title="Indian Music",9XM
https://streams.tangotv.in/9XM/ORIGIN/tracks-v1a1/mono.m3u8

#EXTINF:-1 tvg-id="9XM.in" tvg-name="9XM" tvg-logo="https://dtil.tmsimg.com/assets/s77447_ld_h15_aa.png?lock=720x540" tvg-chno="241" group-title="Indian Music",9XM [Backup]
https://cc-706183qeo55ez.akamaized.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-706183qeo55ez/DIYC/PMSL/9X/9XMusic_IN/9XMusic_IN.m3u8

#EXTINF:-1 tvg-name="Hindi Hits HD" group-title="Indian Music",Hindi Hits HD
http://146.59.253.52:8080/hindihitshd/index.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-name="Joo Music",Joo Music
https://livecdn.live247stream.com/joomusic/tv/playlist.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-name="Music India",Music India
https://cdn.pishow.tv/ott/live/226/master.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-name="Music India",Music India [Backup]
https://streams.tangotv.in/MUSICINDIA/ORIGIN/tracks-v1a1/mono.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://imgur.com/79g2kMA.png",Music Masti
https://live20.bozztv.com/giatvplayout7/giatv-209592/tracks-v1a1/mono.ts.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://iili.io/Ck8EfSa.th.jpg",B4U Music
https://streams.tangotv.in/B4UMUSIC/ORIGIN/tracks-v1a1/mono.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://pub-dbd59bcc344f405ab5a1f9697b81831f.r2.dev/channel-149.webp",Sangeet Bhojpuri
https://cdn.pishow.tv/ott/live/1293/master.m3u8

#EXTINF:-1 group-title="Indian Music" tvg-logo="https://tubextra.b-cdn.net/download%20(14).jpg",Sangeet Bangla
https://mumt05.tangotv.in/87NeALx2SANGEETBANGLA/index.m3u8

# ==========================================
# 📺 Movies Channel
# ==========================================

#EXTINF:-1 group-title="Movies Channel" tvg-name="Movies Now" tvg-logo="https://i.ibb.co.com/QvKnybgx/images-5.jpg",Movies Now
http://27.124.71.27/Movies_Now/index.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-name="Sony Movies" tvg-logo="https://i.ibb.co.com/zkFHw9d/download-2.jpg",Sony Movies
https://a-cdn.klowdtv.com/live1/smc_720p/chunks.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-logo="https://i.ibb.co.com/XZw1Qbbx/download-1.png",Action Hollywood Movies
https://amg01076-lightningintern-actionhollywood-samsungnz-82rry.amagi.tv/playlist/amg01076-lightningintern-actionhollywood-samsungnz/playlist.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-logo="https://i.ibb.co.com/cMPnd53/download-3.jpg",Hindi Movie Club
https://sis-global.prod.samsungtv.plus/v1/tvpprd/sc-mp2ar4ca425xo.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-logo="https://imgur.com/79g2kMA.png",Goldmines Bollywood
https://vods2.aynaott.com/hindimovies/tracks-v1a1/mono.ts.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-logo="https://imgur.com/79g2kMA.png",Hindi Movies 3
https://vods2.aynaott.com/hindimovies/index.m3u8

#EXTINF:-1 group-title="Movies Channel" tvg-logo="https://pub-dbd59bcc344f405ab5a1f9697b81831f.r2.dev/channel-73.webp",Bangla Dubbed Movies
https://183.giatvcdn.com/giatvplayout7/giatv-210419/tracks-v1a1/mono.ts.m3u8


# ==========================================
# 📺 Indian Entertainment
# ==========================================

#EXTINF:-1 tvg-name="Sony Max" tvg-logo="https://iili.io/CeW7rwG.th.jpg" group-title="Hindi",Sony Max
http://live.balajibroadband.com:3500/live/476.m3u8

#EXTINF:-1 tvg-name="Colors Cineplex" tvg-logo="https://i.ibb.co.com/CKdjfpRG/download-2.png" group-title="Hindi",Colors Cineplex
http://live.balajibroadband.com:3500/live/1763.m3u8

#EXTINF:-1 tvg-name="Colors Cineplex" tvg-logo="https://i.ibb.co.com/CKdjfpRG/download-2.png" group-title="Hindi",Colors Cineplex [Backup]
https://d1rc86nwwc9fag.cloudfront.net/260723/smil:rishteycineplexukdev.smil/chunklist_b1928000.m3u8

# #EXTINF:-1 tvg-name="Sony Max 2" tvg-logo="https://jiotv.catchup.cdn.jio.com/dare_images/images/SonyWAH.png" group-title="Hindi",Sony Wah
# http://live.balajibroadband.com:3500/live/1393.m3u8

# #EXTINF:-1 tvg-name="Sony Max 2" tvg-logo="https://i.ibb.co.com/23pJ9NM8/download-1.jpg" group-title="Hindi",Sony Max 2
# https://drk6xq0vhn.gpcdn.net/live/max_2_abr/index.m3u8

#EXTINF:-1 tvg-name="Bollywood Old" tvg-logo="https://thumbs.dreamstime.com/b/bollywood-cinema-vintage-indian-movie-cinematography-theater-poster-welcome-neon-retro-d-classic-film-posters-board-gold-logo-118624129.jpg?w=768" group-title="Hindi",Bollywood Old
https://vods2.aynaott.com/hindimovies/tracks-v1a1/mono.ts.m3u8

#EXTINF:-1 tvg-name="Sony SAB" tvg-logo="https://img.favpng.com/14/9/13/sony-sab-logo-sony-sab-logo-in-orange-and-black-Fhr0xfHf_t.jpg" group-title="Hindi",Sony SAB
https://drk6xq0vhn.gpcdn.net/hls/sony_sab_b3rt8lp1kx9fm6y.m3u8

#EXTINF:-1 tvg-name="Sony SAB" tvg-logo="https://img.favpng.com/14/9/13/sony-sab-logo-sony-sab-logo-in-orange-and-black-Fhr0xfHf_t.jpg" group-title="Hindi",Sony SAB [Backup]
http://live.balajibroadband.com:3500/live/471.m3u8

#EXTINF:-1 group-title="Hindi" tvg-logo="https://raw.githubusercontent.com/sm-monirulislam/SM-IPTV/main/images/sony-pix-hd.png",Sony Pix HD
https://drk6xq0vhn.gpcdn.net/hls/sony_pix_t8pz2vb6gd4ry1m.m3u8

# #EXTINF:-1 tvg-id="SonyEntertainmentTelevision" tvg-name="Sony Entertainment TV" tvg-logo="https://assets-prod.services.toffeelive.com/f_png,w_300,q_85/-y50-JQBv9knK3AHLzSn/posters/0ab48ac0-ec84-4ca2-9601-746ff3cb809e.webp" tvg-chno="307" group-title="Indian Entertainment",Sony Entertainment TV
# https://stream.ottplus.live/live/sony_ent_hd_abr/index.m3u8

#EXTINF:-1 group-title="Hindi" tvg-logo="https://raw.githubusercontent.com/sm-monirulislam/SM-IPTV/main/images/zee-action.png",Zee Action
https://drk6xq0vhn.gpcdn.net/hls/zee_action_y1kb7mn3xd8vr5w_720/index.m3u8

#EXTINF:-1 group-title="Hindi" tvg-id="B4UMovies.in" tvg-name="B4U Movies" tvg-logo="https://dtil.tmsimg.com/assets/s140063_ld_h9_aa.png?lock=720x540" tvg-chno="176",B4U Movies
https://cdn.pishow.tv/ott/live/419/master.m3u8

#EXTINF:-1 tvg-id="AndTV.in" tvg-name="&TV [Backup 1]" tvg-logo="https://dvdh7g0f0hwck.cloudfront.net/assets/images/channel/%26TV_Transparent_c5cc189b-8493-48d2-b07c-3fa4f92d754a.png" tvg-chno="287" group-title="Indian Entertainment",&TV
https://3f56f997.wurl.com/master/f36d25e7e52f1ba8d7e56eb859c636563214f541/U2Ftc3VuZy1nYl9BbmRUVl9ITFM/playlist.m3u8

#EXTINF:-1 tvg-id="ColorsRishteyAmericas.in" tvg-name="Colors Rishtey Americas" tvg-logo="https://i.imgur.com/xkOunuW.png" tvg-chno="291" tvg-language="hin" tvg-country="IN" group-title="Indian Entertainment" nexus-score="100",Colors Rishtey Americas
https://manatv.akamaized.net/090823/smil:ristheyamerica.smil/playlist.m3u8

#EXTINF:-1 tvg-id="DangalTV.in" tvg-name="Dangal" tvg-logo="https://dtil.tmsimg.com/assets/s142771_ld_h15_aa.png?lock=720x540" tvg-chno="292" group-title="Indian Entertainment",Dangal
https://live-dangal.akamaized.net/liveabr/playlist.m3u8

#EXTINF:-1 tvg-logo="https://i.ibb.co/KjjqnRH/Picsart-23-06-30-21-35-20-283.png" group-title="Hindi",SHEMAROO BOLLYWOOD
https://cdn-uw2-prod.tsv2.amagi.tv/linear/amg00864-shemarooenterta-shemabollywood-ono/playlist.m3u8

#EXTINF:-1 tvg-id="HumTV.pk" tvg-name="HUM TV" tvg-logo="https://i.postimg.cc/vT4DKmf3/20240925_075103.png" group-title="Entertainment",HUM TV
https://cdn4.mjunoon.tv:8087/streamtest/82M/chunks.m3u8

#EXTINF:-1 tvg-id="HumTV.pk" tvg-name="HUM TV" tvg-logo="https://i.postimg.cc/vT4DKmf3/20240925_075103.png" group-title="Entertainment",HUM TV [Backup]
https://g4wlkwx8l23a-hls-live.5centscdn.com/HUM/271ddf829afeece44d8732757fba1a66.sdp/HUM/TV1/chunks_dvr.m3u8

# ==========================================
# 📺 Pakistani Channel
# ==========================================

#EXTINF:-1 group-title="Pakistani" tvg-name="HUM Masala" tvg-logo="https://yt3.ggpht.com/a/AATXAJxoVpGct1foR5mXifBQfUwKDEOfGFQESSBYEHg5=s900-c-k-c0xffffffff-no-rj-mo",HUM Masala
http://38.101.217.46/HumMasala/index.m3u8

#EXTINF:-1 group-title="Pakistani" tvg-logo="https://ev-img-cdn-lb.shoq.com.pk/prd-peg-data/default/images/logos/live/ary-digital.png",Ary Digital
https://cdn4.mjunoon.tv:8087/streamtest/84M/chunks.m3u8

# ==========================================
# 🏆 Islamic
# ==========================================

#EXTINF:-1 group-title="Islamic" tvg-logo="https://i.ibb.co.com/5gMzQmLm/Islamic.jpg",Islamic TV
https://app24.jagobd.com.bd/c3VydmVyX8RpbEU9Mi8xNy8yMFDEEHGcfRgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcEdsEfeDeKiNkVN3PTOmdFseWRtaW51aiPhnPTI2/islamictvbd.stream/index.m3u8

#EXTINF:-1 group-title="Islamic" tvg-logo="https://i.ibb.co.com/ynGHYLH9/download.jpg",Peace TV Bangla
https://dzkyvlfyge.erbvr.com/PeaceTvBangla/tracks-v1a1/mono.m3u8?sid=dyNhNcg1VEi3XupQTz4JtA

#EXTINF:-1 group-title="Islamic" tvg-logo="https://i.ibb.co.com/hJ332kvz/Madani-Tv.jpg",Madani TV
https://tvsen3.aynaott.com/z24qLsqV/index.m3u8

#EXTINF:-1 group-title="Islamic" tvg-logo="https://i.ibb.co.com/84cYwzVL/Sunnah-Tv.png",Sunnah TV
http://m.live.net.sa:1935/live/sunnah/chunklist.m3u8

# ==========================================
# 🏆 Infotainment
# ==========================================

#EXTINF:-1 tvg-id="AnimalPlanet.in" tvg-name="Animal Planet" tvg-logo="https://upload.wikimedia.org/wikipedia/commons/thumb/2/20/2018_Animal_Planet_logo.svg/960px-2018_Animal_Planet_logo.svg.png" tvg-chno="429" group-title="Documentary & Wildlife",Animal Planet
https://drk6xq0vhn.gpcdn.net/hls/animal_plnet_sd_720/index.m3u8

#EXTINF:-1 group-title="Documentary & Wildlife" tvg-logo="https://6rgfinyqha.gpcdn.net/uploads/images/2026/11/12/mnemonics_eeb6d70d6636b0f7b2250ad2bf1f6358_goplay_discovery_hd.png",Discovery HD
https://drk6xq0vhn.gpcdn.net/hls/discovery_hd.m3u8

#EXTINF:-1 group-title="Documentary & Wildlife" tvg-logo="https://assets-prod.services.toffeelive.com/KS6x-JQBv9knK3AHwDZy/posters/6594d216-aaca-4eee-b6f5-bbc6b80feb15.webp",Discovery Pakistan
https://livecdn.live247stream.com/discoverpakistan/web/playlist.m3u8

#EXTINF:-1 group-title="Documentary & Wildlife" tvg-logo="https://i.ibb.co.com/yF8cbnXj/images-4.jpg",Wild Fox Hindi
https://bamusa-naturetime-emea-eng-rakuten.amagi.tv/playlist.m3u8

#EXTINF:-1 group-title="Documentary & Wildlife" tvg-logo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR4ZQWcPxt5kC7VHUHvcGN5is8XySLDC5RFpVKcctUgHw&s=10",Real Wild
https://cdn-ue1-prod.tsv2.amagi.tv/linear/amg00426-littledotstudio-realwild-tcl/playlist.m3u8

#EXTINF:-1 group-title="Science Fiction" tvg-logo="https://assets-prod.services.toffeelive.com/AS6s-JQBv9knK3AHDTZb/posters/eab8fd0f-9351-464c-b45e-332f38b49f4b.webp",Discovery Science
https://drk6xq0vhn.gpcdn.net/hls/discovery_science_720/index.m3u8

#EXTINF:-1 xui-id="142365" tvg-id="" tvg-name="NAT GEO WILD HD" tvg-logo="https://i.postimg.cc/qvhngJ1Z/National-Geography.jpg" group-title="Documentary & Wildlife",NAT GEO WILD HD
http://dvltv.cc:80/play/JvsXz_cArojddiYVPA_CZU5hEmrO2wJbeGXGNSnXx78/ts

#EXTINF:-1 tvg-id="BBCEarth.ca" tvg-name="BBC Earth" tvg-logo="https://bbcearth.ca/wp-content/uploads/2024/02/BBCEarth_Logo-1.png" tvg-chno="431" group-title="Documentary & Wildlife",BBC Earth [Backup 1]
https://amg00793-amg00793c6-xumo-us-2669.playouts.now.amagi.tv/BBCStudios-BBCEarthA-hls/playlist.m3u8

#EXTINF:-1 tvg-id="InvestigationDiscovery.in" tvg-name="Investigation Discovery" tvg-logo="https://dtil.tmsimg.com/assets/s157811_ld_h15_aa.png?lock=720x540" tvg-chno="439" group-title="Documentary & Wildlife",Investigation Discovery
https://drk6xq0vhn.gpcdn.net/hls/id_hd_720/index.m3u8

#EXTINF:-1 tvg-id="local.bc3ae4d983e661a3" tvg-name="Love Nature" tvg-logo="https://i.postimg.cc/MZR248Yw/20240823-024104.png" tvg-chno="440" group-title="Documentary & Wildlife",Love Nature
https://bamusa-naturetime-emea-eng-rakuten.amagi.tv/playlist.m3u8

# ==========================================
# 🎬 Hindi Movies
# ==========================================

{DYNAMIC_HINDI_MOVIES}

# ==========================================
# 🎬 Bengali Movies
# ==========================================

{DYNAMIC_BENGALI_MOVIES}

# ==========================================
# 🎬 English Movies
# ==========================================

{DYNAMIC_ENGLISH_MOVIES}

# ==========================================
# 📺 CARTOON TV
# ==========================================

#EXTINF:-1 tvg-id="Pogo.in" tvg-name="Pogo" tvg-logo="https://i.postimg.cc/C1s5Hf5P/20240823_021444.png" tvg-chno="479" group-title="Kids",Pogo
https://stream.ottplus.live/live/pogo_sd_abr/index.m3u8

#EXTINF:-1 tvg-name="Disney" tvg-logo="https://jiotv.catchup.cdn.jio.com/dare_images/images/Disney_Channel.png" group-title="Kids",Disney
http://181.119.215.61:8000/play/a0g1/index.m3u8

#EXTINF:-1 tvg-id="DiscoveryKids.in" tvg-name="Discovery Kids" tvg-logo="https://i.postimg.cc/C1s5Hf5P/20240823_021444.png" tvg-chno="480" group-title="Kids",Discovery Kids
https://stream.ottplus.live/live/discovery_kids_abr/index.m3u8

#EXTINF:-1 tvg-id="ToonGoggles.us" tvg-name="Toon Goggles" tvg-logo="https://tvpnlogopus.samsungcloud.tv/platform/image/sourcelogo/vc/00/02/34/USBB1900004J9_20240520T214715SQUARE.png" tvg-chno="490" group-title="Kids",Toon Goggles
https://d1eg24xrsfr6kv.cloudfront.net/v1/master/3722c60a815c199d9c0ef36c5b73da68a62b09d1/cc-b4b1bzxkt1uzo-prod/tg/tg/tg.m3u8

#EXTINF:-1 tvg-id="SonyYay.in" tvg-name="Sony Yay" tvg-logo="https://xstreamcp-assets-msp.streamready.in/assets/LIVETV/LIVECHANNEL/LIVETV_LIVETVCHANNEL_SONY_YAY/images/LOGO_HD/image.png" tvg-chno="482" group-title="Kids",Sony Yay
https://drk6xq0vhn.gpcdn.net/live/sony_yay_abr/index.m3u8

#EXTINF:-1 tvg-name="Mr Bean Animated" group-title="Kids",Mr Bean Animated
https://amg00627-amg00627c29-rakuten-it-3989.playouts.now.amagi.tv/playlist/amg00627-banijayfast-mrbeanitcc-rakutenit/playlist.m3u8

#EXTINF:-1 group-title="Kids" tvg-logo="https://iili.io/CjUNsJ1.th.png",Cartoon Network
https://vodzong.mjunoon.tv:8087/streamtest/cartoon-network-87/playlist.m3u8

#EXTINF:-1 group-title="Kids" tvg-logo="https://iili.io/CjUNsJ1.th.png",Sonic
http://live.balajibroadband.com:3500/live/290.m3u8

#EXTINF:-1 group-title="Kids" tvg-logo="https://imglink.cc/cdn/cZxNWhHkaZ.jpg",Oggy and the Cockroaches
https://live20.bozztv.com/giatvplayout7/giatv-210728/tracks-v1a1/mono.ts.m3u8
"""


def build_auth_headers():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
    }
    if API_KEY:
        headers["X-API-Key"] = API_KEY
    if API_AUTH_TOKEN:
        token = API_AUTH_TOKEN if API_AUTH_TOKEN.lower().startswith("bearer ") else f"Bearer {API_AUTH_TOKEN}"
        headers["Authorization"] = token
    return headers


def parse_utc_timestamp(raw_time_str):
    """Converts API startTime into a Unix timestamp for sorting (0.0 if missing/invalid)."""
    if not raw_time_str:
        return 0.0
    try:
        clean_str = raw_time_str.replace("+0000", "").replace("Z", "").replace("T", " ").strip()
        for fmt in ("%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M:%S.%f"):
            try:
                dt_utc = datetime.strptime(clean_str, fmt).replace(tzinfo=timezone.utc)
                return dt_utc.timestamp()
            except ValueError:
                continue
    except Exception:
        pass
    return 0.0


def format_bd_time(raw_time_str):
    """Converts UTC timestamp strings ('2026/12/17 08:15:00 +0000' or ISO) -> '17 Dec 2026 - 02:15 PM BD'."""
    if not raw_time_str:
        return "Time TBA"
    try:
        clean_str = raw_time_str.replace("+0000", "").replace("Z", "").replace("T", " ").strip()
        for fmt in ("%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M:%S.%f"):
            try:
                dt_utc = datetime.strptime(clean_str, fmt).replace(tzinfo=timezone.utc)
                dt_bd = dt_utc.astimezone(timezone(timedelta(hours=6)))
                return dt_bd.strftime("%d %b %Y - %I:%M %p BD")
            except ValueError:
                continue
        return raw_time_str.replace(",", " ")
    except Exception:
        return raw_time_str.replace(",", " ")


def build_channel_entry(ch, match_title="", fallback_logo="", default_group="Sports Live"):
    """Formats a single channel/stream object from the Worker API into (clean_url, m3u_block)."""
    if not isinstance(ch, dict):
        return None

    ch_lower = {str(k).lower(): v for k, v in ch.items()}
    stream_url = str(
        ch_lower.get("link")
        or ch_lower.get("url")
        or ch_lower.get("stream_url")
        or ch_lower.get("stream")
        or ch_lower.get("m3u8")
        or ""
    ).strip()

    if "|" in stream_url and ch_lower.get("link"):
        stream_url = str(ch_lower["link"]).strip()

    stream_url = stream_url.rstrip("?")
    if not stream_url.startswith("http") or stream_url.lower().endswith((".webp", ".jpg", ".jpeg", ".png")):
        return None

    server_name = str(ch_lower.get("title") or ch_lower.get("name") or ch_lower.get("server") or "Live Stream").strip()
    display_name = (
        f"{match_title} - {server_name}"
        if match_title and match_title.lower() not in server_name.lower()
        else server_name
    )
    display_name = display_name.replace(",", " ")
    logo = str(ch_lower.get("logo") or ch_lower.get("image") or fallback_logo or "").strip()
    group = str(ch_lower.get("group") or ch_lower.get("category") or default_group).strip()

    block = [f'#EXTINF:-1 group-title="{group}" tvg-logo="{logo}",{display_name}']

    drm_key = str(ch_lower.get("api") or ch_lower.get("clearkey") or ch_lower.get("key") or "").strip()
    if drm_key and ":" in drm_key and ".mpd" in stream_url.lower():
        block.append("#KODIPROP:inputstream.adaptive.license_type=clearkey")
        block.append(f"#KODIPROP:inputstream.adaptive.license_key={drm_key}")

    hdrs = ch_lower.get("headers") if isinstance(ch_lower.get("headers"), dict) else {}
    hdrs_lower = {str(k).lower(): v for k, v in hdrs.items()}

    user_agent = ch_lower.get("useragent") or ch_lower.get("user_agent") or hdrs_lower.get("user-agent")
    referer = ch_lower.get("referer") or ch_lower.get("referrer") or hdrs_lower.get("referer")
    origin = ch_lower.get("origin") or hdrs_lower.get("origin")
    cookie = ch_lower.get("cookie") or hdrs_lower.get("cookie")

    if user_agent:
        block.append(f"#EXTVLCOPT:http-user-agent={user_agent}")
    if referer:
        block.append(f"#EXTVLCOPT:http-referrer={referer}")

    http_extra = {}
    if origin:
        http_extra["Origin"] = origin
    if cookie:
        http_extra["Cookie"] = cookie
    if http_extra:
        block.append(f"#EXTHTTP:{json.dumps(http_extra)}")

    block.append(stream_url)
    return stream_url, "\n".join(block)


def fetch_worker_api_live_and_upcoming(seen_urls, default_group="Sports Live"):
    """Returns (live_m3u_str, upcoming_m3u_str) from the Worker API, putting recent isHot matches on top."""
    headers = build_auth_headers()
    data = None

    for base_url in (API_PRIMARY_URL, API_ALT_URL):
        url = base_url
        if API_KEY and "apikey=" not in url.lower() and "api_key=" not in url.lower():
            sep = "&" if "?" in url else "?"
            url = f"{url}{sep}apikey={API_KEY}"

        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=20) as response:
                parsed = json.loads(response.read().decode("utf-8", errors="ignore"))
                if isinstance(parsed, dict):
                    data = parsed
                    print(f"Fetched Worker API from {base_url}")
                    break
        except Exception as e:
            print(f"Error fetching Worker API ({base_url}): {e}")

    if not isinstance(data, dict):
        return "", ""

    live_items = []
    upcoming_items = []

    # Lower number = appears higher in tie-breaker
    def get_cat_priority(cat_name):
        c = cat_name.lower()
        if "cricket" in c:
            return 0
        if "football" in c or "soccer" in c:
            return 1
        return 2

    for event in data.get("events", []):
        if not isinstance(event, dict):
            continue
        info = event.get("eventInfo") if isinstance(event.get("eventInfo"), dict) else {}
        status = str(info.get("Status") or "").strip().lower()
        match_title = str(event.get("title") or "").replace(",", " ").strip()
        match_logo = str(event.get("image") or "").strip()
        cat = str(event.get("cat") or "").strip()

        if status == "live":
            is_hot = str(info.get("isHot") or "0").strip() == "1"
            hot_rank = 0 if is_hot else 1
            start_ts = parse_utc_timestamp(str(info.get("startTime") or "").strip())
            priority = get_cat_priority(cat)
            display_title = f"🔥 {match_title}" if is_hot else match_title

            for ch in event.get("channels_data", []):
                parsed = build_channel_entry(
                    ch,
                    match_title=display_title,
                    fallback_logo=match_logo,
                    default_group=default_group,
                )
                if parsed:
                    clean_url, block = parsed
                    if clean_url not in seen_urls:
                        seen_urls.add(clean_url)
                        # Sort by: isHot first -> most recent startTime -> sport priority
                        live_items.append((hot_rank, -start_ts, priority, block))

        elif status == "upcoming":
            league = str(info.get("eventName") or "").replace(",", " ").strip()
            raw_start = str(info.get("startTime") or "").strip()
            bd_time = format_bd_time(raw_start)

            label = match_title
            if league and league.lower() != match_title.lower():
                label += f" [{league}]"
            label += f" ({bd_time})"

            upcoming_items.append((raw_start, match_logo, label))

    # Sort live matches: isHot first -> Most recent startTime -> Cricket (0) / Football (1) / Others (2)
    live_items.sort(key=lambda x: (x[0], x[1], x[2]))
    live_blocks = [block for _, _, _, block in live_items]

    # Sort upcoming matches chronologically by startTime
    upcoming_items.sort(key=lambda x: x[0])

    upcoming_blocks = [
        f'#EXTINF:-1 group-title="{default_group}" tvg-logo="{logo}",⏳ {label}\n{UPCOMING_PLACEHOLDER_URL}'
        for _, logo, label in upcoming_items
    ]

    print(f"Extracted {len(live_blocks)} live streams and {len(upcoming_blocks)} upcoming matches from Worker API.")
    live_str = "\n\n".join(live_blocks) + ("\n\n" if live_blocks else "")
    upcoming_str = "\n\n".join(upcoming_blocks) + ("\n\n" if upcoming_blocks else "")
    return live_str, upcoming_str


def parse_m3u_lines(lines, target_group_title=None, seen_urls=None, skip_first=False):
    """Parses M3U lines while keeping tvg-logo, title, and #KODIPROP / #EXTVLCOPT / #EXTHTTP tags intact."""
    if seen_urls is None:
        seen_urls = set()

    dynamic_m3u = []
    current_channel_block = []
    first_skipped = False

    for line in lines:
        line = line.strip()
        if not line or line == "#EXTM3U":
            continue

        if line.startswith("#EXTINF"):
            if target_group_title:
                if 'group-title="' in line:
                    line = re.sub(r'group-title="[^"]*"', f'group-title="{target_group_title}"', line)
                else:
                    line = re.sub(r'(#EXTINF:[^,]+)', fr'\1 group-title="{target_group_title}"', line, count=1)
            current_channel_block = [line]

        elif line.startswith(("#EXTVLCOPT", "#KODIPROP", "#EXTHTTP")):
            if current_channel_block:
                current_channel_block.append(line)

        elif not line.startswith("#"):
            if current_channel_block:
                clean_url = line.rstrip("?")
                # Filter out invalid placeholders ("ok"), .webp/.png/.jpg image links, and duplicate URLs
                if (
                    clean_url.startswith("http")
                    and not clean_url.lower().endswith((".webp", ".jpg", ".jpeg", ".png"))
                    and clean_url not in seen_urls
                ):
                    seen_urls.add(clean_url)
                    current_channel_block.append(clean_url)
                    if skip_first and not first_skipped:
                        first_skipped = True
                    else:
                        dynamic_m3u.append("\n".join(current_channel_block))
                current_channel_block = []

    return "\n\n".join(dynamic_m3u) + ("\n\n" if dynamic_m3u else "")


def fetch_and_parse_m3u(url, target_group_title=None, seen_urls=None, skip_first=False):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            lines = response.read().decode("utf-8", errors="ignore").splitlines()
    except Exception as e:
        print(f"Error fetching external M3U ({url}): {e}")
        return ""

    return parse_m3u_lines(lines, target_group_title=target_group_title, seen_urls=seen_urls, skip_first=skip_first)


def generate_m3u():
    seen_sports_urls = set()

    if ENABLE_API_LIVE or ENABLE_API_UPCOMING:
        print("1. Fetching Live & Upcoming from Worker API...")
        api_live_data, upcoming_data = fetch_worker_api_live_and_upcoming(seen_sports_urls, "Sports Live")
        if not ENABLE_API_LIVE:
            print("   -> Skipping {DYNAMIC_API_LIVE} (disabled).")
            api_live_data = ""
        if not ENABLE_API_UPCOMING:
            print("   -> Skipping {DYNAMIC_UPCOMING_MATCHES} (disabled).")
            upcoming_data = ""
    else:
        print("1. Skipping Worker API (both live and upcoming disabled).")
        api_live_data, upcoming_data = "", ""

    # Add a visible heading row inside Sports Live when upcoming matches exist
    if upcoming_data:
        upcoming_heading = (
            '#EXTINF:-1 group-title="Sports Live" tvg-logo="",--- UPCOMING MATCHES ---\n'
            f'{UPCOMING_PLACEHOLDER_URL}\n\n'
        )
        upcoming_data = upcoming_heading + upcoming_data

    if ENABLE_SPORTS_M3U:
        print("2. Fetching Live streams from Sports_data.m3u...")
        sports_group = "Sports Live" if OVERRIDE_SPORTS_M3U_GROUP else None
        sports_m3u_data = fetch_and_parse_m3u(SPORTS_M3U_URL, target_group_title=sports_group, seen_urls=seen_sports_urls)
    else:
        print("2. Skipping Sports_data.m3u (disabled).")
        sports_m3u_data = ""

    print("3. Fetching Hindi Movies...")
    movies_data = fetch_and_parse_m3u(HINDI_MOVIES_URL, "Hindi Movies")

    print("4. Fetching Bengali Movies...")
    bengali_movies_data = fetch_and_parse_m3u(BENGALI_MOVIES_URL, "Bengali Movies")

    print("5. Fetching English Movies...")
    english_movies_data = fetch_and_parse_m3u(ENGLISH_MOVIES_URL, "English Movies")

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    final_m3u = PLAYLIST_TEMPLATE.replace("{UPDATE_TIMESTAMP}", timestamp)
    final_m3u = final_m3u.replace("{DYNAMIC_API_LIVE}", api_live_data)
    final_m3u = final_m3u.replace("{DYNAMIC_SPORTS_M3U}", sports_m3u_data)
    final_m3u = final_m3u.replace("{DYNAMIC_UPCOMING_MATCHES}", upcoming_data)
    final_m3u = final_m3u.replace("{DYNAMIC_HINDI_MOVIES}", movies_data)
    final_m3u = final_m3u.replace("{DYNAMIC_BENGALI_MOVIES}", bengali_movies_data)
    final_m3u = final_m3u.replace("{DYNAMIC_ENGLISH_MOVIES}", english_movies_data)
    final_m3u = re.sub(r"\n{3,}", "\n\n", final_m3u)

    with open(M3U_FILE, "w", encoding="utf-8") as f:
        f.write(final_m3u)
        print(f"Successfully updated {M3U_FILE} (Total unique sports streams: {len(seen_sports_urls)})")


if __name__ == "__main__":
    generate_m3u()
