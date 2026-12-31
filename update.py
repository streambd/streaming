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
EXCLUDED_API_CATEGORIES = {"darts"}  # Lowercase category names to skip from the Worker API

# 2. Secondary GitHub Sports M3U Playlist
ENABLE_SPORTS_M3U = False  # Set True to show Sports_data.m3u, False to hide it
SPORTS_M3U_URL = "https://raw.githubusercontent.com/sm-monirulislam/Upcoming-and-Live-Sports-Data/refs/heads/main/Sports_data.m3u"

# Set to True if you want all Sports_data.m3u channels placed under group-title="Sports Live",
# or False to keep their original group-title ("Cricket", "Football", "Others", etc.)
OVERRIDE_SPORTS_M3U_GROUP = True

# 3. Dynamic External Channel & Movie Playlist URLs
ENABLE_BD_TV = True
BD_TV_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/bdtv.m3u"

ENABLE_INDIAN_BANGLA = True
INDIAN_BANGLA_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/indianbangla.m3u"

ENABLE_MUSIC_TV = True
MUSIC_TV_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/music.m3u"

ENABLE_INDIAN_ENTERTAINMENT = True
INDIAN_ENTERTAINMENT_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/indianentertainment"

ENABLE_PAKISTANI = True
PAKISTANI_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/pakistani"

ENABLE_ISLAMIC = True
ISLAMIC_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/islamic.m3u"

ENABLE_INFOTAINMENT = True
INFOTAINMENT_URL = "https://raw.githubusercontent.com/streambd/streaming/refs/heads/main/infotainment"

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



# ==========================================
# ⏳ Upcoming Matches (BD Time)
# ==========================================

{DYNAMIC_UPCOMING_MATCHES}


# ==========================================
# 📺 BD TV
# ==========================================

{DYNAMIC_BD_TV}

# ==========================================
# 📺 INDIAN BANGLA TV
# ==========================================

{DYNAMIC_INDIAN_BANGLA}

# ==========================================
# 📺 MUSIC TV
# ==========================================

{DYNAMIC_MUSIC_TV}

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

{DYNAMIC_INDIAN_ENTERTAINMENT}

# ==========================================
# 📺 Pakistani Channel
# ==========================================

{DYNAMIC_PAKISTANI}

# ==========================================
# 🏆 Islamic
# ==========================================

{DYNAMIC_ISLAMIC}

# ==========================================
# 🏆 Infotainment
# ==========================================

{DYNAMIC_INFOTAINMENT}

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
    """Returns (live_m3u_str, upcoming_m3u_str) sorted by: most channels -> newest startTime -> isHot."""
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

    for event in data.get("events", []):
        if not isinstance(event, dict):
            continue

        event_cat = str(event.get("cat") or "").strip().lower()
        if event_cat in EXCLUDED_API_CATEGORIES:
            continue

        info = event.get("eventInfo") if isinstance(event.get("eventInfo"), dict) else {}
        status = str(info.get("Status") or "").strip().lower()
        match_title = str(event.get("title") or "").replace(",", " ").strip()
        match_logo = str(event.get("image") or "").strip()

        if status == "live":
            is_hot = str(info.get("isHot") or "0").strip() == "1"
            hot_rank = 0 if is_hot else 1
            start_ts = parse_utc_timestamp(str(info.get("startTime") or "").strip())
            display_title = f"🔥 {match_title}" if is_hot else match_title
            channels_data = event.get("channels_data", [])
            channel_count = len(channels_data) if isinstance(channels_data, list) else 0

            for ch in channels_data:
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
                        # Sort by: most channels -> newest startTime -> isHot
                        live_items.append((-channel_count, -start_ts, hot_rank, block))

        elif status == "upcoming":
            league = str(info.get("eventName") or "").replace(",", " ").strip()
            raw_start = str(info.get("startTime") or "").strip()
            bd_time = format_bd_time(raw_start)

            label = match_title
            if league and league.lower() != match_title.lower():
                label += f" [{league}]"
            label += f" ({bd_time})"

            upcoming_items.append((raw_start, match_logo, label))

    # Exact SportsBee sequence: most channels (desc) -> newest startTime (desc) -> isHot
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

    if ENABLE_BD_TV:
        print("3. Fetching BD TV...")
        bd_tv_data = fetch_and_parse_m3u(BD_TV_URL, "BD TV")
    else:
        print("3. Skipping BD TV (disabled).")
        bd_tv_data = ""

    if ENABLE_INDIAN_BANGLA:
        print("4. Fetching Indian Bangla TV...")
        indian_bangla_data = fetch_and_parse_m3u(INDIAN_BANGLA_URL, "Indian Bangla")
    else:
        print("4. Skipping Indian Bangla TV (disabled).")
        indian_bangla_data = ""

    if ENABLE_MUSIC_TV:
        print("5. Fetching Music TV...")
        music_tv_data = fetch_and_parse_m3u(MUSIC_TV_URL, "Indian Music")
    else:
        print("5. Skipping Music TV (disabled).")
        music_tv_data = ""

    if ENABLE_INDIAN_ENTERTAINMENT:
        print("6. Fetching Indian Entertainment...")
        indian_entertainment_data = fetch_and_parse_m3u(INDIAN_ENTERTAINMENT_URL, "Indian Entertainment")
    else:
        print("6. Skipping Indian Entertainment (disabled).")
        indian_entertainment_data = ""

    if ENABLE_PAKISTANI:
        print("7. Fetching Pakistani Channel...")
        pakistani_data = fetch_and_parse_m3u(PAKISTANI_URL, "Pakistani")
    else:
        print("7. Skipping Pakistani Channel (disabled).")
        pakistani_data = ""

    if ENABLE_ISLAMIC:
        print("8. Fetching Islamic...")
        islamic_data = fetch_and_parse_m3u(ISLAMIC_URL, "Islamic")
    else:
        print("8. Skipping Islamic (disabled).")
        islamic_data = ""

    if ENABLE_INFOTAINMENT:
        print("9. Fetching Infotainment...")
        infotainment_data = fetch_and_parse_m3u(INFOTAINMENT_URL, "Documentary & Wildlife")
    else:
        print("9. Skipping Infotainment (disabled).")
        infotainment_data = ""

    print("10. Fetching Hindi Movies...")
    movies_data = fetch_and_parse_m3u(HINDI_MOVIES_URL, "Hindi Movies")

    print("11. Fetching Bengali Movies...")
    bengali_movies_data = fetch_and_parse_m3u(BENGALI_MOVIES_URL, "Bengali Movies")

    print("12. Fetching English Movies...")
    english_movies_data = fetch_and_parse_m3u(ENGLISH_MOVIES_URL, "English Movies")

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    final_m3u = PLAYLIST_TEMPLATE.replace("{UPDATE_TIMESTAMP}", timestamp)
    final_m3u = final_m3u.replace("{DYNAMIC_API_LIVE}", api_live_data)
    final_m3u = final_m3u.replace("{DYNAMIC_SPORTS_M3U}", sports_m3u_data)
    final_m3u = final_m3u.replace("{DYNAMIC_UPCOMING_MATCHES}", upcoming_data)
    final_m3u = final_m3u.replace("{DYNAMIC_BD_TV}", bd_tv_data)
    final_m3u = final_m3u.replace("{DYNAMIC_INDIAN_BANGLA}", indian_bangla_data)
    final_m3u = final_m3u.replace("{DYNAMIC_MUSIC_TV}", music_tv_data)
    final_m3u = final_m3u.replace("{DYNAMIC_INDIAN_ENTERTAINMENT}", indian_entertainment_data)
    final_m3u = final_m3u.replace("{DYNAMIC_PAKISTANI}", pakistani_data)
    final_m3u = final_m3u.replace("{DYNAMIC_ISLAMIC}", islamic_data)
    final_m3u = final_m3u.replace("{DYNAMIC_INFOTAINMENT}", infotainment_data)
    final_m3u = final_m3u.replace("{DYNAMIC_HINDI_MOVIES}", movies_data)
    final_m3u = final_m3u.replace("{DYNAMIC_BENGALI_MOVIES}", bengali_movies_data)
    final_m3u = final_m3u.replace("{DYNAMIC_ENGLISH_MOVIES}", english_movies_data)
    final_m3u = re.sub(r"\n{3,}", "\n\n", final_m3u)

    with open(M3U_FILE, "w", encoding="utf-8") as f:
        f.write(final_m3u)
        print(f"Successfully updated {M3U_FILE} (Total unique sports streams: {len(seen_sports_urls)})")


if __name__ == "__main__":
    generate_m3u()
