import yt_dlp
import re

# ==========================================
# 1. 頻道與手動連結配置區
# ==========================================
CATEGORIES = {
    "台灣,#genre#": {
        "台灣地震監視": "https://www.youtube.com/@台灣地震監視/streams",
        "台灣颱風論壇": "https://www.youtube.com/@twtybbs2009/streams",		
        "台視新聞": "https://www.youtube.com/@TTV_NEWS/streams",
        "中視新聞": "https://www.youtube.com/@chinatvnews/streams",
        "中視新聞 HD": "https://www.youtube.com/@twctvnews/streams",
        "華視新聞": "https://www.youtube.com/@CtsTw/streams",
        "民視新聞網": "https://www.youtube.com/@FTV_News/streams",
        "公視": "https://www.youtube.com/@ptslivestream/streams",
        "公視新聞網": "https://www.youtube.com/@PNNPTS/streams",
        "公視台語台": "https://www.youtube.com/@ptstaigitai/streams",
        "TaiwanPlus": "https://www.youtube.com/@TaiwanPlusLive/streams",		
        "大愛電視": "https://www.youtube.com/@DaAiVideo/streams",
        "鏡新聞": "https://www.youtube.com/@mnews-tw/streams",
        "東森新聞": "https://www.youtube.com/@newsebc/streams",
        "三立iNEWS": "https://www.youtube.com/channel/UCoNYj9OFHZn3ACmmeRCPwbA",		
        "三立LIVE新聞": "https://www.youtube.com/@setnews-ch54/streams",
        "中天新聞CtiNews": "https://www.youtube.com/@中天新聞CtiNews/streams",
        "中天電視CtiTv": "https://www.youtube.com/@中天電視CtiTv/streams",
        "中天亞洲台": "https://www.youtube.com/@中天亞洲台CtiAsia/streams",	
        "TVBS NEWS": "https://www.youtube.com/@TVBSNEWS01/streams",
        "TVBS財經": "https://www.youtube.com/@TVBSFinanceLive/streams",		
        "Focus全球新聞": "https://www.youtube.com/@tvbsfocus/streams",	
        "寰宇新聞": "https://www.youtube.com/@globalnewstw/streams",
        "寰宇全視界": "https://www.youtube.com/@globalvisiontalk/streams",		
        "udn video": "https://www.youtube.com/@udn-video/streams",
        "CNEWS匯流新聞網": "https://www.youtube.com/@CNEWS/streams",	
        "新唐人亞太電視台": "https://www.youtube.com/@NTDAPTV/streams",
        "八大民生新聞": "https://www.youtube.com/@gtvnews27/streams",		
        "原視新聞網 TITV News": "https://www.youtube.com/@TITVNews16/streams",
        "飛碟聯播網": "https://www.youtube.com/@飛碟電台uforadio/streams",		
        "三大一台": "https://www.youtube.com/@SDTV55ch/streams",	
        "中天財經頻道": "https://www.youtube.com/@中天財經頻道CtiFinance/streams",	
        "東森財經股市": "https://www.youtube.com/@57ETFN/streams",	
        "寰宇財經新聞": "https://www.youtube.com/@globalmoneytv/streams",
        "非凡電視": "https://www.youtube.com/@ustv/streams",
        "非凡商業台": "https://www.youtube.com/@ustvbiz/streams",	
        "運通財經台": "https://www.youtube.com/@EFTV01/streams",
        "AI主播倪珍Nikki 播新聞": "https://www.youtube.com/@NOWNEWS-AI-Anchor/streams",
        "BNE TV 新西兰中文国际频道": "https://www.youtube.com/@BNETVNZ/streams",	
        "POP Radio聯播網": "https://www.youtube.com/@917POPRadio/streams",
        "LIVE NOW": "https://www.youtube.com/@LiveNow24H/streams",	
        "鳳凰衛視PhoenixTV": "https://www.youtube.com/@phoenixtvglobal/streams",
        "HOY 資訊台 × 有線新聞": "https://www.youtube.com/@hoy78cablenews/streams",		
        "CCTV中文": "https://www.youtube.com/@CCTVCH/featured",
        "八度空间华语新闻": "https://www.youtube.com/@8tvmandarinnews/streams",		
        "8world": "https://www.youtube.com/@8worldSG/streams"
    },
    "綜藝,#genre#": {
        "MIT台灣誌": "https://www.youtube.com/@ctvmit/streams",
        "大陸尋奇": "https://www.youtube.com/@ctvchinatv/streams",	
        "八大電視娛樂百分百": "https://www.youtube.com/@GTV100ENTERTAINMENT/streams",
        "三立娛樂星聞": "https://www.youtube.com/@star_setn/streams",	
        "中視經典綜藝": "https://www.youtube.com/@ctvent_classic/streams",
        "綜藝一級棒": "https://www.youtube.com/@NO1TVSHOW/streams",
        "小姐不熙娣": "https://www.youtube.com/@deegirlstalk/streams",
        "民視 超級冰冰Show": "https://www.youtube.com/@superbingbingshow/streams",
        "民視綜藝娛樂 Formosa TV Entertainments": "https://www.youtube.com/@FTV_Show/streams",
        "民視生活資訊 Formosa TV Life": "https://www.youtube.com/@FTVLifeInfo/streams",			
        "木曜4超玩": "https://www.youtube.com/@Muyao4/streams",	
        "華視綜藝頻道": "https://www.youtube.com/@CTSSHOW/streams",
        "綜藝大熱門": "https://www.youtube.com/@HotDoorNight/streams",
        "一字千金": "https://www.youtube.com/@ptsword/streams",		
        "綜藝玩很大": "https://www.youtube.com/@Mr.Player/streams",	
        "11點熱吵店": "https://www.youtube.com/@chopchopshow/streams",
        "飢餓遊戲": "https://www.youtube.com/@HungerGames123/streams",	
        "豬哥會社": "https://www.youtube.com/@FTV_ZhuGeClub/streams",
        "百變智多星": "https://www.youtube.com/@百變智多星/streams",
        "公視": "https://www.youtube.com/@PTSplus/streams",
        "公視戲劇 PTS Drama": "https://www.youtube.com/@ptsdrama/streams",		
        "東森綜合台": "https://www.youtube.com/@ettv32/streams",
        "中天娛樂頻道": "https://www.youtube.com/user/ctimulti",		
        "57怪奇物語": "https://www.youtube.com/@57StrangerThings/streams",
        "命運好好玩": "https://www.youtube.com/@eravideo004/streams",	
        "TVBS娛樂頭條": "https://www.youtube.com/@tvbsenews/streams",	
        "台灣啟示錄": "https://www.youtube.com/@ebcapocalypse/streams",
        "緯來日本台": "https://www.youtube.com/@VideolandJapan/streams",
        "我愛小明星大跟班": "https://www.youtube.com/@我愛小明星大跟班/streams",
        "明星下班路": "https://www.youtube.com/@gtvstaroad/videos",		
        "204檔案": "https://www.youtube.com/@204/streams",
        "台灣大搜索": "https://www.youtube.com/@台灣大搜索CtiCSI/streams",		
        "WTO姐妹會": "https://www.youtube.com/@WTOSS/streams",
        "好看娛樂": "https://www.youtube.com/@好看娛樂/streams",
        "關鍵時刻": "https://www.youtube.com/@ebcCTime/streams",		
        "超級夜總會": "https://www.youtube.com/@SuperNightClubCH29/videos",	
        "TVBS女人我最大": "https://www.youtube.com/@tvbsqueen/streams",
        "型男大主廚": "https://www.youtube.com/@twcookingshow/videos",
        "娛樂星動線": "https://www.youtube.com/@chinatimesent/streams",		
        "非凡大探索": "https://www.youtube.com/@ustvfoody/streams",
        "你好, 星期六 Hello Saturday Official": "https://www.youtube.com/channel/UC-l7SYmrq9NJtQP3JVr146Q/streams",	
        "BIF相信未來 官方頻道": "https://www.youtube.com/@BelieveinfutureTV/streams",
        "GTV 自由的旅行者": "https://www.youtube.com/@gtvfreedomtravelers/streams",
        "原視 TITV": "https://www.youtube.com/@titv8932/videos",
		"寶島神很大": "https://www.youtube.com/@godBlessBaodao/streams",
        "Taste The World": "https://www.youtube.com/@TasteTheWorld66/videos",
        "現在宅知道": "https://www.youtube.com/@cbotaku/streams",
		"娱综星天地": "https://www.youtube.com/@娱综星天地/streams",
        "靖天電視台": "https://www.youtube.com/@Goldentv_TW/streams",
        "Lemon Films": "https://www.youtube.com/@lemon_films/streams",		
        "靈異錯別字": "https://www.youtube.com/@靈異錯別字ctiwugei/streams",
        "下面一位": "https://www.youtube.com/@ytnextone_1/streams",		
        "公共電視-我們的島": "https://www.youtube.com/@ourislandTAIWAN/streams",
        "WeTV 綜藝經典": "https://www.youtube.com/@WeTV-ClassicVariety/videos",
        "請世界吃桌": "https://www.youtube.com/@HaveASeat168/streams",		
        "爆梗TV": "https://www.youtube.com/@爆梗PunchlineTV/streams",
        "浙江衛視": "https://www.youtube.com/@KeepRunningChina/streams",		
        "STR Network": "https://www.youtube.com/@STRNetworkasia/streams",		
		"緯來新聞網": "https://www.youtube.com/@videolandnews/streams",
        "灿星官方频道": "https://www.youtube.com/@CanxingMediaOfficialChannel/streams",
        "陕西广播电视台官方频道": "https://www.youtube.com/@chinashaanxitvofficialchan2836/videos",
        "KBS世界台": "https://www.youtube.com/@kbsworldtv/streams",
        "真相觀察": "https://www.youtube.com/@%E7%9C%9F%E7%9B%B8%E8%A7%82%E5%AF%9F/streams",
        "综艺挖掘机": "https://www.youtube.com/@ChineseVarietyShow/streams",
        "下饭小剧场": "https://www.youtube.com/@Nom-Nom-Stories/streams",
        "歡樂APM": "https://www.youtube.com/@Happy_APM/streams",		
        "北京廣播電視台生活頻道": "https://www.youtube.com/@Brtvofficialchannel/streams"		
        
    },
    "影劇,#genre#": {	
        "戲說台灣": "https://www.youtube.com/@TWStoryTV/streams",	
	    "CCTV纪录": "https://www.youtube.com/@CCTVDocumentary/streams",
	    "大愛劇場 DaAiDrama": "https://www.youtube.com/@DaAiDrama/streams",	
        "台視時光機": "https://www.youtube.com/@TTVClassic/streams",
        "台視台語台": "https://www.youtube.com/@TTVTaigi/streams",			
        "中視經典戲劇": "https://www.youtube.com/@ctvdrama_classic/streams",
        "中天快點看劇": "https://www.youtube.com/@CtiDrama/streams",		
        "華視戲劇頻道": "https://www.youtube.com/@cts_drama/streams",
        "民視戲劇館": "https://www.youtube.com/@FTVDRAMA/streams",
        "四季線上4gTV": "https://www.youtube.com/@4gTV_online/streams",		
        "三立電視 SET TV": "https://www.youtube.com/@SETTV/streams",
        "三立華劇 SET Drama": "https://www.youtube.com/@SETdrama/streams",	
        "三立台劇 SET Drama": "https://www.youtube.com/@setdramatw/streams",	
        "終極系列": "https://www.youtube.com/@KOONERETURN/streams",
        "TVBS劇在一起": "https://www.youtube.com/@tvbsdrama/streams",
        "TVBS戲劇 女兵日記 女力報到": "https://www.youtube.com/@tvbs-1587/streams",	
        "八大劇樂部": "https://www.youtube.com/@gtv-drama/streams",
        "GTV DRAMA English": "https://www.youtube.com/@gtvdramaenglish/streams",
        "萌萌愛追劇": "https://www.youtube.com/@mengmengaizhuijuminidrama/streams",	
        "龍華電視": "https://www.youtube.com/@ltv_tw/streams",
        "Studio886": "https://www.youtube.com/@Studio886tw/streams",
        "GaragePlay 車庫娛樂": "https://www.youtube.com/@GaragePlay/streams",		
        "Vidol TV": "https://www.youtube.com/channel/UCTQ-gSOpuLtgQarXw3XVmyQ/streams",		
        "緯來戲劇台": "https://www.youtube.com/@Vldrama43/streams",
        "緯來育樂台": "https://www.youtube.com/@maxtv71/videos",		
        "愛爾達綜合台": "https://www.youtube.com/@ELTAWORLD/streams",
        "愛爾達影劇台": "https://www.youtube.com/@eltadrama/streams",
        "VBL Series": "https://www.youtube.com/@variety_between_love/streams",
        "影视剧汇踪": "https://www.youtube.com/@影视剧汇踪/streams",		
        "精选大剧": "https://www.youtube.com/@精选大剧/videos",		
        "百纳经典独播剧场": "https://www.youtube.com/@BainationTVSeriesOfficial/streams",
        "华录百納熱播劇場": "https://www.youtube.com/@Baination/streams",
        "iQIYI TW": "https://www.youtube.com/@iQIYITW/streams",			
        "iQIYI 爱奇艺": "https://www.youtube.com/@iQIYIofficial/streams",
        "iQIYI Vietnam": "https://www.youtube.com/@iQIYIVietnam/streams",		
        "iQIYI Indonesia": "https://www.youtube.com/@iQIYIIndonesia/streams",
        "爱奇艺大电影": "https://www.youtube.com/@iQIYIMOVIETHEATER/streams",
        "iQIYI 慢綜藝": "https://www.youtube.com/@iQIYILifeShow/streams",		
        "iQIYI 潮綜藝": "https://www.youtube.com/@iQIYISuperShow/streams",
        "iQIYI 爆笑宇宙": "https://www.youtube.com/@iQIYIHappyWorld/streams",		
        "MangoTV Shorts": "https://www.youtube.com/@MangoTVShorts/videos",
        "MangoTV English": "https://www.youtube.com/@MangoTVEnglishOfficial/videos",
        "MangoTV Malaysia": "https://www.youtube.com/@MangoTVMalaysia/streams",		
        "芒果TV古裝劇場": "https://www.youtube.com/@TVMangoTVCostume-yw1hj/videos",	
        "芒果TV青春剧场": "https://www.youtube.com/@MangoTVDramaOfficial/streams",	
        "芒果TV季风频道": "https://www.youtube.com/@MangoMonsoon/streams",	
        "芒果TV推理宇宙": "https://www.youtube.com/channel/UCKm7iuaBY41nzqIk6J8eX0g/streams",
        "芒果TV大電影劇場": "https://www.youtube.com/@MangoC-TheatreChannel/streams",
        "芒果TV心动": "https://www.youtube.com/@MangoTVSparkle/streams",	
        "CCTV电视剧": "https://www.youtube.com/@CCTVDrama/streams",
        "中国达人秀": "https://www.youtube.com/@ChinasGotTalent/streams",		
        "SMG上海电视台官方频道": "https://www.youtube.com/@SMG-Official/streams",
        "SMG上海东方卫视欢乐频道": "https://www.youtube.com/@SMG-Comedy/streams",
        "SMG电视剧": "https://www.youtube.com/@SMGDrama/streams",
        "老广一起睇": "https://www.youtube.com/@老广一起睇/streams",
        "GC影視": "https://www.youtube.com/@gctv99/streams",		
        "安徽衛視官方頻道": "https://www.youtube.com/@chinaanhuitvofficialchanne8354/streams",	
        "中国东方卫视官方频道": "https://www.youtube.com/@SMGDragonTV/streams",
        "北京广播电视台官方频道": "https://www.youtube.com/@Brtvofficialchannel/streams",
        "贵州卫视官方频道": "https://www.youtube.com/@gztvofficial/streams",
        "笑点爆炸机": "https://www.youtube.com/@ComedyBlast-c7e/streams",
        "China Zone 古裝劇場": "https://www.youtube.com/@ChinaZoneCostume/streams",
        "China Zone 剧乐部": "https://www.youtube.com/@ChinaZoneDrama/streams",
        "China Zone 流金岁月": "https://www.youtube.com/@ChinaZone-ClassicDrama/streams",
        "China Zone梦想剧场": "https://www.youtube.com/@ChinaZone-DreamDrama/streams",		
        "欢娱影视官方频道": "https://www.youtube.com/@chinahuanyuent.officialchannel/streams",
        "乐视视频官方频道": "https://www.youtube.com/@letvdramas/streams",		
        "正午阳光官方频道": "https://www.youtube.com/@DaylightEntertainmentDrama/streams",		
        "超級影迷 正版電影免費看": "https://www.youtube.com/@MegaFilmLovers/streams",
        "電影想飛 正版電影免費看": "https://www.youtube.com/@moviesintheair/streams",
        "MadHouse 免費電影": "https://www.youtube.com/@MadHouseFreeMovie/streams",
        "FAST 免費電影": "https://www.youtube.com/@FASTMOVIE168/streams",		
        "SMG音乐频道": "https://www.youtube.com/@SMGMusic/streams"				
    },
    "少兒,#genre#": {
        "YOYOTV": "https://www.youtube.com/@yoyotvebc/streams",
        "momokids親子台": "https://www.youtube.com/@momokidsYT/streams",
        "Bebefinn 繁體中文 兒歌": "https://www.youtube.com/@Bebefinn繁體中文/streams",
        "寶貝多米 兒歌童謠-卡通動畫-經典故事": "https://www.youtube.com/@Domikids_CN/streams",
        "會說話的湯姆貓家族": "https://www.youtube.com/@会说话的汤姆猫家族/streams",
        "瑪莎與熊": "https://www.youtube.com/@MashaBearTAIWAN/streams",	
        "碰碰狐 鯊魚寶寶": "https://www.youtube.com/@Pinkfong繁體中文/streams",
        "碰碰狐 Pinkfong Baby Shark 儿歌·故事": "https://www.youtube.com/channel/UC8iy9jYvsQsqgWMO8SSwxWw/streams",	
        "寶寶巴士": "https://www.youtube.com/@BabyBusTC/streams",
        "Miliki Family 繁體中文 兒歌": "https://www.youtube.com/@MilikiFamily_Chinese/streams",	
        "貝樂虎-幼兒動畫-早教启蒙": "https://www.youtube.com/@BarryTiger_Education_CN/streams",	
        "貝樂虎兒歌-童謠歌曲": "https://www.youtube.com/@barrytiger_kidssongs/streams",
        "貝樂虎-兒歌童謠 卡通動畫經典故事": "https://www.youtube.com/@barrytiger_zh/streams",
        "小猪佩奇": "https://www.youtube.com/@PeppaPigChineseOfficial/streams",
        "Kids Songs Giligilis": "https://www.youtube.com/@KidsSongs6868/streams",
        "ACTION漫客": "https://www.youtube.com/@10-kr3cr/streams",		
        "超級汽車 卡通動畫": "https://www.youtube.com/@Supercar_Cartoon/streams",	
        "神奇鸡仔": "https://www.youtube.com/@como_cn/streams",
        "Yameme閻小妹": "https://www.youtube.com/@yameme511/streams",		
        "朱妮托尼 动画儿歌": "https://www.youtube.com/@JunyTonyCN/streams",	
        "Muse木棉花 TW": "https://www.youtube.com/@MuseTW/streams",	
        "Muse木棉花 闔家歡": "https://www.youtube.com/@Muse_Family/streams",
        "Ani One中文官方動畫頻道": "https://www.youtube.com/@AniOneAnime/streams",
        "Lv 99 Animation Club": "https://www.youtube.com/@Lv.99AnimationClub/streams",
        "嗶哩嗶哩動畫Anime Made By Bilibili": "https://www.youtube.com/@MadeByBilibili/streams",
        "Ani-Mi動漫迷動畫頻道": "https://www.youtube.com/@AnimiforAnime/streams",		
        "回歸線娛樂": "https://www.youtube.com/@tropicsanime/streams",
        "嗶哩嗶哩動畫Anime Made By Bilibili": "https://www.youtube.com/@MadeByBilibili/streams",		
        "愛奇藝國漫": "https://www.youtube.com/@iQIYIAnimation/streams",
        "Disney Channel": "https://www.youtube.com/@disneychannel/streams",		
        "超人官方 YouTube 粵語頻道": "https://www.youtube.com/@ultraman_cantonese_official/streams"				
    },
    "體育,#genre#": {
        "愛爾達體育家族": "https://www.youtube.com/@ELTASPORTSHD/streams",
        "緯來體育台": "https://www.youtube.com/@vlsports/streams",
        "漁夫大玩攝影": "https://www.youtube.com/@%E6%BC%81%E5%A4%AB%E5%A4%A7%E7%8E%A9%E6%94%9D%E5%BD%B1/streams",		
	    "公視體育": "https://www.youtube.com/@pts_sports/streams",
	    "BE HEROES": "https://www.youtube.com/@BEHEROES/streams",		
	    "getwin_sport": "https://www.youtube.com/@GetWinSport/streams",		
        "庫泊運動賽事": "https://www.youtube.com/@coopersport-live/streams",	
        "智林體育台": "https://www.youtube.com/@oursport_tv1/streams",
        "博斯體育台": "https://www.youtube.com/@Sportcasttw/streams",	
        "HOP Sports": "https://www.youtube.com/@HOPSports/streams",
        "DAZN 台灣": "https://www.youtube.com/@DAZNTaiwanDAZN/streams",	
        "運動部Taiwan sports 2台": "https://www.youtube.com/@%E9%81%8B%E5%8B%95%E9%83%A8taiwansports2/streams",
        "GoHoops": "https://www.youtube.com/@GoHoops/streams",
        "P LEAGUE+": "https://www.youtube.com/@PLEAGUEofficial/streams",
        "TPBL": "https://www.youtube.com/@TPBL.Basketball/streams",		
        "CPBL 中華職棒": "https://www.youtube.com/@CPBL/streams",
        "CBC籃球聯盟": "https://www.youtube.com/@cbc726/streams",
        "MAX籃球聯盟": "https://www.youtube.com/@MAX-mv8mr/streams",		
        "TPVL 台灣職業排球聯盟": "https://www.youtube.com/@tpvl.official/streams",
        "籃海運動": "https://www.youtube.com/@pbe1772/streams",		
        "Body Sports  名衍行銷運動頻道": "https://www.youtube.com/@bodysports9644/streams",		
        "日本B聯盟": "https://www.youtube.com/@b.leagueinternational/streams",
        "GAORA SPORTS": "https://www.youtube.com/@GAORATV/streams",		
        "MotoGP": "https://www.youtube.com/@motogp/streams",
        "The Savannah Bananas": "https://www.youtube.com/@TheSavannahBananas/streams",
        "WCW": "https://www.youtube.com/@WCW/streams",		
        "BattleBots": "https://www.youtube.com/@BattleBots/streams",
        "WWE": "https://www.youtube.com/@WWE/streams",
	    "WWE Vault": "https://www.youtube.com/@WWEVault/streams"   
    },
	"音樂,#genre#": {
	    "4kTQ-music": "https://www.youtube.com/@4kTQ-music/streams",	
	    "心动 Radio": "https://www.youtube.com/@%E5%BF%83%E5%8A%A8Radio/streams",
	    "福建音樂Melody TG": "https://www.youtube.com/@%E7%A6%8F%E5%BB%BA%E9%9F%B3%E6%A8%82MelodyTG/streams",		
	    "Eight无限": "https://www.youtube.com/channel/UCXKqVoc7khb8cg3ugfrih4g/streams",
	    "相信音樂BinMusic": "https://www.youtube.com/@binmusictaipei/streams",
	    "周杰倫 Jay Chou": "https://www.youtube.com/@jaychou/streams",
	    "JL Music Channel": "https://www.youtube.com/@junlongchen5784/streams",
	    "忧伤的回忆": "https://www.youtube.com/@%E5%BF%A7%E4%BC%A4%E7%9A%84%E5%9B%9E%E5%BF%86/streams",			
	    "Sony Music Entertainment Hong Kong": "https://www.youtube.com/@sonymusichk/streams",		
	    "Hot TV": "https://www.youtube.com/@hotfm976/streams",
	    "时间节拍 Melody": "https://www.youtube.com/@%E6%97%B6%E9%97%B4%E8%8A%82%E6%8B%8DMelody/streams",
	    "孤心旋律": "https://www.youtube.com/@GuXinXuanlu68/streams",		
	    "KKBOX 华语新歌周榜": "https://www.youtube.com/@KKBOX-baidu6868/streams",
	    "生活乐章": "https://www.youtube.com/@生活乐章/streams",	    
	    "抖音音樂台": "https://www.youtube.com/@抖音音樂台official/streams",
	    "水月琴音": "https://www.youtube.com/@Shuiyueqinyin/streams",	    
	    "Cherry 葵": "https://www.youtube.com/@Cherriexin/streams",
	    "CYNHN Official": "https://www.youtube.com/@cynhn/streams",		
	    "Coachella": "https://www.youtube.com/@Coachella/streams",		
	    "Kanata Ch  天音かなた": "https://www.youtube.com/@AmaneKanata/streams",		
	    "CMIX - Chill Mix": "https://www.youtube.com/@ChillMix-CMIX/streams",		
	    "FOR FUN RADIO TIME Music channel": "https://www.youtube.com/@FORFUNRADIOTIME-Relax/streams",		
	    "Mellowbeat Seeker": "https://www.youtube.com/@mellowbeatseeker/streams",
	    "The Good Life Radio x Sensual Musique": "https://www.youtube.com/@TheGoodLiferadio/streams",	
        "Rock FM": "https://www.youtube.com/@rockfm1/streams",
        "Radio Mix": "https://www.youtube.com/@liveradiomix/streams",
        "Too Music": "https://www.youtube.com/@toomusicc/streams",		
	    "Radio Hits Music": "https://www.youtube.com/@LiveMusicRadio/streams",
	    "Dark City Sounds": "https://www.youtube.com/@darkcitysounds/streams",
	    "Tokyo Sound Rank": "https://www.youtube.com/@TokyoSoundRank98/streams",
	    "MEET48 Global": "https://www.youtube.com/@MEET48Global/streams",		
	    "KING AMUSEMENT CREATIVE": "https://www.youtube.com/@KAC_official/streams"		
    },


    "國際,#genre#": {
        "日本朝日ANN新聞": "https://www.youtube.com/@ANNnewsCH/streams",
        "日本電視台新聞": "https://www.youtube.com/@ntv_news/streams",
        "名古屋電視台新聞": "https://www.youtube.com/@NagoyaTVnewsCH/streams",
        "廣島HOME電視台新聞": "https://www.youtube.com/@home-news/streams",
        "NHK世界台": "https://www.youtube.com/@NHKWORLDJAPAN/streams",
        "TBS新聞": "https://www.youtube.com/@tbsnewsdig/streams",
        "日本富士新聞": "https://www.youtube.com/@FNNnewsCH/streams",
        "東京電視台財經": "https://www.youtube.com/@tvtokyobiz/streams",
        "天氣新聞Weathernews": "https://www.youtube.com/@weathernews/streams",
        "北海道電視台新聞": "https://www.youtube.com/@HTBnews/streams",
        "札幌電視台新聞": "https://www.youtube.com/@stv9721/streams",
        "朝日放送電視台新聞": "https://www.youtube.com/@abc6ch/streams",
        "RKB每日放送新聞": "https://www.youtube.com/@RKBNEWS/streams",
        "朝日新聞": "https://www.youtube.com/@asahicom/streams",
        "讀賣新聞": "https://www.youtube.com/@YomiuriShimbun/streams",
        "每日新聞": "https://www.youtube.com/@videomainichi/streams",
        "共同通信": "https://www.youtube.com/@kyodonews/streams",
        "產經新聞": "https://www.youtube.com/@SankeiNews/streams",
        "日經CNBC": "https://www.youtube.com/@NikkeiCNBC/streams",
        "ABEMA新聞討論": "https://www.youtube.com/@prime_abema/streams",
        "hololive官方": "https://www.youtube.com/@hololive/streams",
        "彩虹社": "https://www.youtube.com/@nijisanji/streams",
        "東寶動畫": "https://www.youtube.com/@TOHOanimation/streams",
        "Aniplex動畫": "https://www.youtube.com/@Aniplex/streams",
        "萬代南夢宮娛樂": "https://www.youtube.com/@BandaiNamcoEntertainment/streams",
        "Lantis動畫音樂": "https://www.youtube.com/@Lantis/streams",
        "吉本興業": "https://www.youtube.com/@YoshimotoKogyo/streams",
        "PONY CANYON音樂": "https://www.youtube.com/@ponycanyon/streams",
        "avex音樂": "https://www.youtube.com/@avexofficial/streams",
        "KING唱片": "https://www.youtube.com/@kingrecords/streams",
        "環球音樂日本": "https://www.youtube.com/@UNIVERSALMUSICJAPAN/streams",
        "華納音樂日本": "https://www.youtube.com/@WarnerMusicJapan/streams",
        "東京MX電視台": "https://www.youtube.com/@TOKYOMX/streams",
        "京都放送KBS": "https://www.youtube.com/@KBSKyoto/streams",
        "中京電視台": "https://www.youtube.com/@ChukyoTV/streams",
        "KBS世界台": "https://www.youtube.com/@kbsworldtv/streams",
        "韓國YTN新聞": "https://www.youtube.com/@ytnnews24/streams",
        "韓國聯合新聞台": "https://www.youtube.com/@yonhapnewstv23/streams",
        "JTBC新聞": "https://www.youtube.com/@jtbc_news/streams",
        "阿里郎電視台": "https://www.youtube.com/@KOREAarirangTV/streams",
        "韓國KBS新聞": "https://www.youtube.com/@newskbs/streams",
        "MBC新聞": "https://www.youtube.com/@MBCNEWS11/streams",
        "SBS新聞": "https://www.youtube.com/@sbsnews8/streams",
        "ChannelA新聞": "https://www.youtube.com/@channelA-news/streams",
        "TV朝鮮新聞": "https://www.youtube.com/@tvchosunnews/streams",
        "MBN新聞": "https://www.youtube.com/@mbn/streams",
        "韓國國會電視": "https://www.youtube.com/@natv_korea/streams",
        "KTV國民放送": "https://www.youtube.com/@KTV_korea/streams",
        "OBS京仁電視": "https://www.youtube.com/@obskyungin/streams",
        "首爾TBS市民放送": "https://www.youtube.com/@seoultbs/streams",
        "韓國經濟電視": "https://www.youtube.com/@hkwowtv/streams",
        "YTN廣播": "https://www.youtube.com/@ytnradio/streams",
        "tvN綜藝": "https://www.youtube.com/@tvndent/streams",
        "SBSRunningMan": "https://www.youtube.com/@sbsrunningman/streams",
        "JTBC綜藝頻道": "https://www.youtube.com/@jtbcvoyage/streams",
        "Diggle經典綜藝": "https://www.youtube.com/@DiggleClassic/streams",
        "TV朝鮮綜藝": "https://www.youtube.com/@tvchosunjoy/streams",
        "CNA": "https://www.youtube.com/@channelnewsasia/streams",
        "TVB Sitcom 處境喜劇": "https://www.youtube.com/@TVBSitcom/streams",
        "歡樂APM": "https://www.youtube.com/@Happy_APM/streams"
    },
	
    "政論,#genre#": {
        "壹電視NEXT TV": "https://www.youtube.com/@壹電視NEXTTV/streams",
        "台灣ON AIR": "https://www.youtube.com/@%E5%8F%B0%E7%81%A3ONAIR/streams",		
        "庶民大頭家": "https://www.youtube.com/@新庶民大頭家/streams",
        "TVBS 優選頻道": "https://www.youtube.com/@tvbschannel/streams",
        "街頭麥克風": "https://www.youtube.com/@street-mic/streams",
        "全球大視野": "https://www.youtube.com/@全球大視野Global_Vision/streams",
        "鄉民監察院": "https://www.youtube.com/@FTControlYuan/streams",		
        "民視讚夯": "https://www.youtube.com/@FTV_Forum/streams",
        "新台派上線": "https://www.youtube.com/@新台派上線/streams",	
        "94要客訴": "https://www.youtube.com/@94politics/streams",	
        "大新聞大爆卦": "https://www.youtube.com/@大新聞大爆卦HotNewsTalk/streams",	
        "新聞大白話": "https://www.youtube.com/@tvbstalk/streams",
        "國民大會": "https://www.youtube.com/@tvbscitizenclub/streams",	
        "中時新聞網": "https://www.youtube.com/@ChinaTimes/streams",
        "中天深喉嚨": "https://www.youtube.com/@ctitalkshow/streams",		
        "新聞挖挖哇！": "https://www.youtube.com/@newswawawa/streams",	
        "前進新台灣": "https://www.youtube.com/@前進新台灣/streams",
        "哏傳媒": "https://www.youtube.com/@funseeTW/streams",
        "董事長開講": "https://www.youtube.com/@dongsshow/streams",
        "政經關不了": "https://www.youtube.com/@truevoiceoftaiwan/streams",			
        "57爆新聞": "https://www.youtube.com/@57BreakingNews/streams",
        "關鍵時刻": "https://www.youtube.com/@ebcCTime/streams",
        "東森世界日報": "https://www.youtube.com/@InternationalNewsEBC/streams",		
		"郭正亮頻道": "https://www.youtube.com/@郭正亮頻道/streams",
		"朱學恒的萬事通事務所": "https://www.youtube.com/@sciencewillwin/streams",		
        "新聞龍捲風": "https://www.youtube.com/@新聞龍捲風NewsTornado/streams",		
        "頭條開講": "https://www.youtube.com/@頭條開講HeadlinesTalk/streams",		
	    "少康戰情室": "https://www.youtube.com/@tvbssituationroom/streams",
        "文茜的世界周報": "https://www.youtube.com/@tvbssisysworldnews/streams",		
        "品觀點": "https://www.youtube.com/@pinviewmedia/streams",
        "52新聞聚樂部 ": "https://www.youtube.com/@52newsclub/streams",		
        "觀點": "https://www.youtube.com/@%E8%A7%80%E9%BB%9E/streams",		
        "TVBS財經": "https://www.youtube.com/@TVBSFinanceLive/streams"		
    },	
	"購物,#genre#": {
        "海豚多媒體": "https://www.youtube.com/@24811001/streams",
        "玉麟網路電視台": "https://www.youtube.com/@YuLinNetworkTelevision/streams",		
        "寶島文化台": "https://www.youtube.com/@bdtvbest/streams",
        "三聖電視台": "https://www.youtube.com/@tsimtv-01/streams",		
        "桐瑛台中電視臺": "https://www.youtube.com/@%E6%A1%90%E7%91%9B%E5%8F%B0%E4%B8%AD%E9%9B%BB%E8%A6%96%E8%87%BA/streams",
        "桐瑛虎尾電視臺": "https://www.youtube.com/@%E6%A1%90%E7%91%9B%E8%99%8E%E5%B0%BE%E9%9B%BB%E8%A6%96%E8%87%BA/streams",
        "桐瑛台南電視臺": "https://www.youtube.com/@%E6%A1%90%E7%91%9B%E5%8F%B0%E5%8D%97%E9%9B%BB%E8%A6%96%E8%87%BA/streams",		
        "momo購物一台": "https://www.youtube.com/@momoch4812/streams",
	    "momo購物二台": "https://www.youtube.com/@momoch3571/streams",
	    "信吉衛視": "https://www.youtube.com/@SJTV82/streams",		
	    "ViVa TV美好家庭購物": "https://www.youtube.com/@ViVaTVtw/streams",
	    "Live東森購物台": "https://www.youtube.com/@HotsaleTV/streams"		
    },
    "國會,#genre#": {
        "國會頻道": "https://www.youtube.com/@parliamentarytv/streams"
    },
    "宗教,#genre#": {
        "淨土宗": "https://www.youtube.com/@plbtp/streams",
        "中華傳統文化教育中心": "https://www.youtube.com/@520wtv/streams",
        "修心時刻": "https://www.youtube.com/@Practicetime7/streams",
        "華藏衛視直播2台": "https://www.youtube.com/@hztv2212/streams",		
        "佛光山梵唄讚頌團": "https://www.youtube.com/@VG_MUSICAL/streams",
        "生命電視台": "https://www.youtube.com/@LIFETV_HaiTao/streams",		
        "遠東良友": "https://www.youtube.com/@febc/streams"		
    },
    "教育,#genre#": {	
        "龍騰高中聲": "https://www.youtube.com/@LTeduForStudent/streams",
        "BBB Learning English": "https://www.youtube.com/@bbblearningenglish/streams",		
        "Oziter茅": "https://www.youtube.com/@oziter/streams",		
        "ABC Learning English": "https://www.youtube.com/@ABCLearningEnglish/streams",		
        "學習粵語": "https://www.youtube.com/@CantoneseClass101/streams",
        "南非荷蘭語": "https://www.youtube.com/@AfrikaansPod101/streams",
        "學習印地語": "https://www.youtube.com/@hindipod101/streams",
        "學習菲律賓語": "https://www.youtube.com/@FilipinoPod101/streams",
        "學習烏爾都語": "https://www.youtube.com/@UrduPod101/streams",
        "學習德語": "https://www.youtube.com/@Germanpod101/streams",
        "學習土耳其語": "https://www.youtube.com/@TurkishClass101/streams",
        "學習阿拉伯語": "https://www.youtube.com/@ArabicPod101/streams",
        "學習瑞典語": "https://www.youtube.com/@SwedishPod101/streams",
        "學習挪威語": "https://www.youtube.com/@NorwegianClass101/streams",
        "學習希伯來語": "https://www.youtube.com/@HebrewPod101/streams",
        "學習希臘語": "https://www.youtube.com/@GreekPod101/streams",
        "學習波蘭語": "https://www.youtube.com/@PolishPod101/streams",
        "學習日文": "https://www.youtube.com/@JapanesePod101/streams",
        "學習中文": "https://www.youtube.com/@ChineseClass101/streams",
        "學習匈牙利語": "https://www.youtube.com/@HungarianPod101/streams",
        "學習芬蘭語": "https://www.youtube.com/@FinnishPod101/streams",
        "學習荷蘭語": "https://www.youtube.com/@DutchPod101/streams",
        "學習韓語": "https://www.youtube.com/@KoreanClass101/streams",
        "學習法語": "https://www.youtube.com/@frenchpod101/streams",		
        "學習波斯語": "https://www.youtube.com/@PersianPod101/streams"		
    },		
    "風景,#genre#": {
        "TW Live Cam": "https://www.youtube.com/@DanjiangBridge/streams",	
        "和平島公園即時影像": "https://www.youtube.com/@和平島公園即時影像/streams",
		"台北觀光即時影像": "https://www.youtube.com/@taipeitravelofficial/streams",
		"陽明山國家公園": "https://www.youtube.com/@ymsnpinfo/streams",
		"大新店有線電視": "https://www.youtube.com/@CGNEWS8888/streams",
		"新北旅客 New Taipei Tour": "https://www.youtube.com/@ntctour/streams",
		"紅樹林有線電視": "https://www.youtube.com/@紅樹林有線電視-h7k/streams",
		"necoast nsa": "https://www.youtube.com/@necoastnsa2903/streams",
		"野柳即時影像": "https://www.youtube.com/@野柳即時影像/streams",
		"遊桃園 Taoyuan Travel": "https://www.youtube.com/@TaoyuanTravel/streams",
		"雪霸國家公園 Shei-Pa National Park": "https://www.youtube.com/@spnp852/streams",
		"交通部觀光署 參山風管處": "https://www.youtube.com/@trimtnsa/streams",
		"大玩台中 臺中觀光旅遊局": "https://www.youtube.com/@大玩台中-臺中觀光旅/streams",
		"台灣即時影像監視器": "https://www.youtube.com/@twipcam/streams",
		"Amos YANG": "https://www.youtube.com/@feng52/streams",
		"國家森林遊樂區即時影像": "https://www.youtube.com/@fancarecreation/streams",
		"阿里山國家風景區管理處": "https://www.youtube.com/@Alishannsa/streams",
		"大台南新聞": "https://www.youtube.com/@大台南新聞南天地方新/streams",
		"內政部國家公園署台江國家公園管理處": "https://www.youtube.com/@taijiangnationalpark/streams",
		"高雄旅遊網": "https://www.youtube.com/@travelkhh/streams",
		"茂林國家風景區": "https://www.youtube.com/@茂林國家風景區/streams",
		"南喃夕語": "https://www.youtube.com/@thesouth.2022/streams",
		"ktnpworld": "https://www.youtube.com/@ktnpworld/streams",
		"斯爾本科技有限公司": "https://www.youtube.com/@Suburban-Security/streams",
		"花蓮縣政府觀光處七星潭風景區": "https://www.youtube.com/@花蓮縣政府觀光處七星/streams",
		"東部海岸國家風景管理處": "https://www.youtube.com/@eastcoastnsa0501/streams",
		"Amazing Taitung 台東就醬玩": "https://www.youtube.com/@taitungamazing7249/streams",
		"ervnsa": "https://www.youtube.com/@ervnsa/streams",
		"交通部觀光署澎湖國家風景區管理處": "https://www.youtube.com/@交通部觀光署澎湖國家/streams",		
		"樂遊金門": "https://www.youtube.com/@kinmentravel/streams",
		"馬祖國家風景區": "https://www.youtube.com/@matsunationalscenicarea9539/streams"		
    }
}

# 若某些頻道在美國伺服器 100% 報 404，請在此手動填入連結保底
MANUAL_LINKS = {
    "台灣,#genre#": [
        "【TTV LIVE 台視直播】台視,https://www.youtube.com/watch?v=uDqQo8a7Xmk&rco=1&ab_channel=TTVLIVE%E5%8F%B0%E8%A6%96%E7%9B%B4%E6%92%AD",
        "【非凡電視】非凡電視直播,https://www.youtube.com/watch?v=wAUx3pywTt8"
    ],
    "綜藝,#genre#": [
        "【台灣大搜索】社會Z檔案,https://www.youtube.com/watch?v=Q0jusAya5s4",
        "【公視主題之夜SHOW】24H線上聊天室,https://www.youtube.com/watch?v=s14jQBFoGCE"
    ],
    "政論,#genre#": [
        "【中天深喉嚨】24小時不斷電直播,https://www.youtube.com/watch?v=-Bk_tdwVDPQ",
        "【94要客訴】政論24小時不斷電,https://www.youtube.com/watch?v=X0BOVVeUKDw"
    ],
	"音樂,#genre#": [
        "【周杰倫】音樂時光機,https://www.youtube.com/watch?v=q8hw5oKCDp4",
	    "【派偉俊】音樂全天候派送,https://www.youtube.com/watch?v=fnowh-gCdd4",
        "【告五人】唱出你的人生BGM,https://www.youtube.com/watch?v=B7EliniYUrQ",		
		"【五月天】不間斷霸佔你耳朵,https://www.youtube.com/live/R62E7cFWX6o",
		"【FM S.H.E】S.H.E 25週年,https://www.youtube.com/watch?v=7v2P7HqsSI8",
		"【張國榮】聽哥哥經典金曲,https://www.youtube.com/watch?v=gxlQnxI_6Vs",
		"【頑童MJ116】音樂電台,https://www.youtube.com/watch?v=Frv79U8_pn0",		
		"【寰亞音樂】精選歌單,https://www.youtube.com/watch?v=xjZqJrMwIvE",
		"【環球音樂】六、七年級生最愛回憶殺24小時循環播放,https://www.youtube.com/watch?v=WPTL0FfSvgM",
		"【環球音樂】2000s西洋金曲電台,https://www.youtube.com/watch?v=JFA5hM2-Fm8",
		"【華研國際】FM OST影劇歌曲精選,https://www.youtube.com/watch?v=wCVGVaeVfm4",		
		"【Michael Jackson】The Station,https://www.youtube.com/watch?v=-OfA04BD4GA",		
		"【滾石唱片】ROCK Radio,https://www.youtube.com/watch?v=inNs_XHIOo8",
        "【滾石唱片】金韻民歌,https://www.youtube.com/watch?v=-RWvpt8MWVA",
		"【Timeless Music Hong Kong天碟】廣東歌超經典,https://www.youtube.com/watch?v=burJYQlLb5A",		
		"【LiSA 】STATION,https://www.youtube.com/watch?v=uKtCNMUSNZ8"
    ],
    "少兒,#genre#": [
        "【Muse木棉花】進擊的巨人,https://www.youtube.com/watch?v=57R1vLDl6TE",
        "【Muse木棉花】家庭教師,https://www.youtube.com/watch?v=IOANZL3Srmg",
        "【Muse木棉花】葬送的芙莉蓮,https://www.youtube.com/watch?v=8bEMj5DOujQ",
        "【Muse木棉花】新哆啦A夢,https://www.youtube.com/watch?v=xTYgMy0ZMuo",
        "【Muse木棉花】蠟筆小新劇場版,https://www.youtube.com/watch?v=jAX6TIKSPio",
        "【Muse木棉花】蠟筆小新TV版,https://www.youtube.com/watch?v=kle4Kb3avS4",
        "【Muse木棉花】中華一番,https://www.youtube.com/watch?v=M9NCwwyUPpQ",
        "【Muse木棉花】我們這一家,https://www.youtube.com/watch?v=g4pN3pK1XvY",
        "【Muse木棉花】鋼之鍊金術師 BROTHERHOOD,https://www.youtube.com/watch?v=BDd2Itz91kY",
        "【Ani-One】咒術迴戰,https://www.youtube.com/watch?v=oAJjkXkKwuo",
        "【Ani-One】我的英雄學院,https://www.youtube.com/watch?v=l619XLDtUJc",
        "【Ani-One】機動戰士鋼彈00,https://www.youtube.com/watch?v=Bf81D93D9xc",
        "【Ani-Mi動漫迷】天官賜福,https://www.youtube.com/watch?v=w8ZxSg3Io2Q",
        "【回歸線娛樂】死亡筆記本,https://www.youtube.com/watch?v=nDJEMUUFZTo",
        "【回歸線娛樂】碧藍之海,https://www.youtube.com/watch?v=Q3VHYt6JjEI",
        "【回歸線娛樂】真珠美人魚,https://www.youtube.com/watch?v=UxazZiVH1gk",
        "【Ani-One】小市民系列,https://www.youtube.com/watch?v=FDvvXn-q2eo",
        "【Ani-One】貓與龍,https://www.youtube.com/watch?v=dpO0bF8DSRI",
        "【Muse木棉花】一拳超人,https://www.youtube.com/watch?v=nrL84p1rYTE",
        "【Muse木棉花】香格里拉・開拓異境,https://www.youtube.com/watch?v=k1tuiuWf25Q",
        "【Ani-Mi動漫迷】時光代理人,https://www.youtube.com/watch?v=8mGmWfzD5Ok",
        "【Muse木棉花】入間同學入魔了,https://www.youtube.com/watch?v=Q_1msWtfn3o",
        "【Ani-One】遊戲王怪獸之決鬥,https://www.youtube.com/watch?v=fVWAmxD1r5k"
    ],
    "影劇,#genre#": [
        "【台視台語台】天上聖母媽祖,https://www.youtube.com/watch?v=muzKo2VjSAY",
        "【台視台語台】楊麗花歌仔戲,https://www.youtube.com/watch?v=HEYnMz9zGhY",
        "【Vidol TV】兩個爸爸,https://www.youtube.com/watch?v=awdQC4qTRdE",
        "【Vidol TV】真愛趁現在+真愛黑白配,https://www.youtube.com/watch?v=Z0Nz1cAAUIY",
        "【Vidol TV】命中注定我愛你,https://www.youtube.com/watch?v=LbA6ncKcUX0",
        "【八大劇樂部】微微一笑很傾城,https://www.youtube.com/watch?v=cqIqvb-E_yw",
        "【八大劇樂部】我們不能是朋友,https://www.youtube.com/watch?v=OyVa5xhqOAc",
        "【八大劇樂部】琅琊榜,https://www.youtube.com/watch?v=18ypxNBbMYY",
        "【八大劇樂部】知否知否應是綠肥紅瘦,https://www.youtube.com/watch?v=dgnnYeyqbRU",
        "【愛爾達綜合台】倚天屠龍記,https://www.youtube.com/watch?v=W1x4qb3f6XQ",
        "【愛爾達綜合台】這一秒過火,https://www.youtube.com/watch?v=vDy8_g0rmnE",
        "【愛爾達綜合台】神鵰俠侶,https://www.youtube.com/watch?v=OyTd6lXP32Y",
        "【愛爾達綜合台】光芒,https://www.youtube.com/watch?v=Wsz2YuQ422g",
        "【愛爾達綜合台】九重紫,https://www.youtube.com/watch?v=ESCvRS78MBk",
        "【四季線上4gTV】李小龍電影馬拉松,https://www.youtube.com/watch?v=ijG_cAH14Dw",
        "【四季線上4gTV】夜市人生,https://www.youtube.com/watch?v=CUmdyNBtuCw",
        "【四季線上4gTV】豬哥亮豬哥秀,https://www.youtube.com/watch?v=DFqBPb7EW5g",
        "【四季線上4gTV】親戚不計較,https://www.youtube.com/watch?v=GjXBXz5dl6E",
        "【中天快點看劇】錦繡南歌,https://www.youtube.com/live/lLJdt9I2JEA",
        "【中天快點看劇】這一秒過火,https://www.youtube.com/live/b3YONRF5LUI",
        "【中天快點看劇】香蜜沉沉燼如霜,https://www.youtube.com/live/iP7T4Om1T-w?si=rFcmgvWjvFntMMxR",
        "【華視懷舊頻道】阿滿,https://www.youtube.com/watch?v=vVSA0tF0t0g",
        "【龍華電視】三國,https://www.youtube.com/watch?v=jbbfCE_BspI",
        "【FAST免費電影】聖誕跨年電影馬拉松,https://www.youtube.com/watch?v=BmBjCx8_1vg",
        "【MadHouse免費電影】聖誕跨年電影馬拉松,https://www.youtube.com/watch?v=MONizcS5dJI",
        "【愛爾達影劇台】去有風的地方,https://www.youtube.com/watch?v=eHe-Sf016R0",
        "【龍華電視】軍師聯盟,https://www.youtube.com/watch?v=qTzpAHtNGtU",
        "【緯來育樂台】盛唐奇案,https://www.youtube.com/watch?v=vvA64l6k7hQ",
        "【緯來戲劇台】錦繡未央,https://www.youtube.com/watch?v=hUkYUMWbk2U"
    ],
    "體育,#genre#": [
        "【TPBL】TPBL例行賽G043福爾摩沙夢想家vs新北中信特攻,https://www.youtube.com/watch?v=kJEfi34VR-Y"
    ],
    "風景,#genre#": [
        "【遊桃園】桃園國際機場即時影像,https://www.youtube.com/watch?v=91PfFoqvuUk",
        "【遊桃園】永安漁港即時影像,https://www.youtube.com/watch?v=tD_a03trUvE"
    ]
}

# ==========================================
# 2. 地標優化與翻譯邏輯
# ==========================================
LANDMARK_MAP = {
    "Shoushan Lovers": "壽山情人觀景台", "Lianchihtan": "蓮池潭", "Lotus Pond": "蓮池潭",
    "Cijin": "旗津", "Baling": "巴陵大橋", "Shihmen Reservoir": "石門水庫",
    "Fenqihu": "奮起湖", "Eryanping": "二延平", "Sanxiantai": "三仙台", "Chaikou": "綠島柴口"
}

# 固定新聞/財經台：標題直接用頻道名+直播，不串原始長標題（2026-12-20 使用者要求美化）
FIXED_NEWS_DISPLAY = {
    "台視新聞": "台視新聞", "中視新聞": "中視新聞", "中視新聞 HD": "中視新聞HD",
    "華視新聞": "華視新聞", "民視新聞網": "民視新聞", "公視": "公視",
    "公視新聞網": "公視新聞", "公視台語台": "公視台語台", "TaiwanPlus": "TaiwanPlus",
    "大愛電視": "大愛電視", "鏡新聞": "鏡新聞", "東森新聞": "東森新聞",
    "三立iNEWS": "三立iNEWS", "三立LIVE新聞": "三立新聞",
    "中天新聞CtiNews": "中天新聞", "中天電視CtiTv": "中天新聞", "中天亞洲台": "中天亞洲台",
    "TVBS NEWS": "TVBS新聞", "TVBS財經": "TVBS財經", "Focus全球新聞": "Focus全球新聞",
    "寰宇新聞": "寰宇新聞", "寰宇全視界": "寰宇全視界", "udn video": "udn新聞",
    "CNEWS匯流新聞網": "匯流新聞", "新唐人亞太電視台": "新唐人亞太台",
    "八大民生新聞": "八大民生新聞", "原視新聞網 TITV News": "原視新聞",
    "飛碟聯播網": "飛碟聯播網", "三大一台": "三大一台", "中天財經頻道": "中天財經",
    "東森財經股市": "東森財經", "寰宇財經新聞": "寰宇財經", "非凡電視": "非凡電視",
    "非凡商業台": "非凡商業台", "運通財經台": "運通財經台",
    "AI主播倪珍Nikki 播新聞": "AI主播倪珍", "BNE TV 新西兰中文国际频道": "BNE TV",
    "POP Radio聯播網": "POP Radio", "鳳凰衛視PhoenixTV": "鳳凰衛視",
    "HOY 資訊台 × 有線新聞": "HOY資訊台", "CCTV中文": "CCTV中文",
    "八度空间华语新闻": "八度空间华语新闻", "8world": "8world新聞",
}
# 同頻道多條直播時保留的區別字（依優先順序取第一個命中的）
FIXED_NEWS_QUALIFIERS = ["海外版", "亞洲版", "美洲版", "歐洲版", "一臺", "二臺", "一台", "二台",
                         "地震", "氣象", "攝影棚", "會員", "網路獨家", "台灣台", "台語", "財經", "全球"]

def clean_topic(topic):
    # 臨時新聞主題清理:英文單字夾在中文中間先剝掉(如苗栗耶誕城CHILL TONIGHT今晚回聽中),
    # 「－」後面的中文主題(如金曲之夜)要保留併入,截斷不可切一半英文單字
    raw = re.sub(r"^\d{4}", "", topic.strip())
    # 「現正直播中」這類籠統直播標記不是事件主題(如中天曾顯示臨時新聞-現正直播中,
    # 原始標題事件主題被標記蓋掉):開頭標記剝掉保留後面主題,只剩頻道名+標記時回空,
    # 讓呼叫端只標臨時新聞、不帶籠統主題
    raw = re.sub(r"^(現正直播中|正在直播中?|即時直播中?|直播中)[：:，、\s]*", "", raw)
    if re.fullmatch(r"[\u4e00-\u9fa5A-Za-z]{0,8}?(現正直播中|正在直播中?|即時直播中?|直播中)", raw.strip()):
        return ""
    t = re.sub(r"\s+", "", raw)
    t = re.sub(r"(?<=[\u4e00-\u9fa5])[A-Za-z]+(?=[\u4e00-\u9fa5])", "", t)
    # 英數之間的連字號(如F-35)不是主題尾段分隔,不要拆
    parts = re.split(r"[－—]|(?<![A-Za-z0-9])-(?![0-9])", t)
    dash_tail = False
    if len(parts) > 1 and re.search(r"[\u4e00-\u9fa5]", parts[-1]):
        dash_tail = True
        head = re.sub(r"[A-Za-z]+", "", parts[0]) if re.search(r"[\u4e00-\u9fa5]", parts[0]) else parts[0]
        head = re.sub(r"\d{1,2}/\d{1,2}", "", head)
        tail = re.sub(r"@.*$", "", parts[-1])
        # 主題尾段(如金曲之夜)優先保留,太長就截前段不要截掉尾段
        t = head[:max(0, 14 - len(tail))] + tail
    # 開頭引號/書名號要保留(如「SPARK 101 跨年光雕」),剝掉會讓斷句位置錯位、主題被切在引號內
    t = re.sub(r"^[^\w\u4e00-\u9fa5「『《]+", "", t)
    # 原始主題的自然斷句(空白/句讀)在8-16字之間時優先在此斷,避免14字硬截切半句
    # (如藍民調42.6%支持換黨做做看 盧秀燕…、風暴中心! 美國開打了!川普宣布…、
    #  柯文哲電子手環將到期 高院審酌…);空白先被移除會失去斷句位置,故用raw找
    # 引號/括號內的空白與句讀不是斷句(如「SPARK 101 跨年光雕」不可斷在101後)
    boundary = False
    if not dash_tail:
        b = re.sub(r"^[^\w\u4e00-\u9fa5「『《]+", "", raw)
        b = re.sub(r"(?<=[\u4e00-\u9fa5])[A-Za-z]+(?=[\u4e00-\u9fa5])", "", b)
        idx = 0
        depth = 0
        for ch in b:
            if ch in "「『《（(":
                depth += 1
                idx += 1
                continue
            if ch in "」』》）)":
                depth = max(0, depth - 1)
                idx += 1
                continue
            if depth > 0:
                if not ch.isspace():
                    idx += 1
                continue
            if ch.isspace() or ch in "!！:：;；?？":
                # 斷句放寬到20字:如「美軍突襲古巴 川普宣布摧毀哈瓦那軍事設施」第二段斷句在19字,
                # 上限16會落入14字硬截、切成「…摧毀哈瓦」半個地名
                # 空白前段以出席/參加/主持等需受詞的動詞結尾時不可在此斷句,
                # 如「行政院長卓榮泰出席 2026商業領袖座談會」斷在出席後主題不完整,繼續往後找斷句
                # 開頭是引號標語(如「旋向新程共織高雄」賴瑞隆就任後首出席元旦升旗)時
                # 標語本身佔約10字,斷句上限放寬到24,否則14字硬截切成「…賴瑞隆就」半句
                _blim = 24 if b[:1] in "「『《" else 20
                if 8 <= idx <= _blim and not (ch.isspace() and t[:idx].endswith(("出席", "參加", "主持", "拜會", "會見"))):
                    t = t[:idx]
                    boundary = True
                    break
                if idx > _blim:
                    break
                if not ch.isspace():
                    idx += 1
            else:
                idx += 1
    # 主題中段出現句讀分隔(!/:/;)且前段已夠長時在此斷句,避免截斷切在半句或留懸空標點
    # (如美國太空人搶救現場!冷卻泵故障、42.6%想換黨做藍民調:"從北到中");逐個看,不只第一個
    if not boundary:
        for msep in re.finditer(r"[!！:：;；]", t):
            if 8 <= msep.start() <= 14:
                t = t[:msep.start()]
                break
    # 15-20字主題整句保留不硬截:14字會切半詞(如卓榮泰出席2026商業領袖座談會切成…座、
    # 台中市長何欣純上任後首次市政會議切成…市政);超過20字才截斷,
    # 開頭帶短標籤句讀者(如反廢死！王世堅揪受害者家屬代表赴司法院…、
    # 賴拜安倍晉三？台江國家公園變月球廢土…)放寬到18字,
    # 14字會切成「…家屬代」「…公園變」半個詞,其餘維持14字
    if len(t) > 20 and not boundary:
        cap = 18 if re.search(r"[!！:：?？]", t[:8]) else 14
        full = t
        t = t[:cap]
        # 截斷點落在成對引號/括號內時延伸到收尾符號,不要切在引號內留半句
        # (如民眾黨「徵召吳皇昇、賴銀柱參選立委補選」記者會切成…賴銀柱參)
        for _o, _c in (('「', '」'), ('『', '』'), ('《', '》'), ('（', '）')):
            if t.count(_o) > t.count(_c):
                end = full.find(_c, cap)
                if 0 < end <= 24:
                    t = full[:end + 1]
                elif t.rfind(_o) >= 8:
                    # 引號內容太長延伸不完時退回引號前斷句,不要留半截引文
                    # (如新北人倫悲劇!47歲男子情緒失控「活活打死84歲老父親」
                    #  切成…情緒失控活)
                    t = t[:t.rfind(_o)]
                break
        # 截斷點落在數字串中間就延伸到數字串結尾,不要切半截數字(如閃耀新北1314切成131)
        if len(t) == cap and t[-1:].isdigit() and len(full) > cap and full[cap].isdigit():
            end = cap
            while end < len(full) and full[end].isdigit() and end - cap < 4:
                end += 1
            t = full[:end]
        # 截斷落在數字後、單位前時帶上單位,不要留懸空數字
        # (如大笨鐘響!倫敦眼映照泰唔士河放煙火12分鐘切成…放煙火12)
        if t[-1:].isdigit() and full[len(t):len(t)+2] in ("分鐘", "小時", "秒鐘", "公里", "公尺"):
            t = full[:len(t)+2]
        # 截斷點落在英文單字中間就退到單字開頭,不要留半截
        if re.search(r"[A-Za-z]$", t):
            t = re.sub(r"[A-Za-z]+$", "", t)
    # 結尾懸空標點一律剝除,不要留 :" 之類尾巴;成對括號/引號的收尾符號要保留
    # (如羅智強號召「給盧秀燕秀秀」斷句後」在結尾,不可剝成只剩「)
    t = t.rstrip(' :：!！?？。.,，、"\'#')
    # 引號/括號不成對時剝掉殘留符號(如羅智強來給盧秀燕"秀秀"斷句後只剩開引號)
    if t.count('"') % 2 == 1:
        t = t.replace('"', '')
    for _open, _close in (('「', '」'), ('『', '』'), ('《', '》'), ('(', ')'), ('（', '）')):
        if t.count(_open) > t.count(_close):
            t = t.replace(_open, '', t.count(_open) - t.count(_close))
        elif t.count(_close) > t.count(_open):
            t = t.replace(_close, '', t.count(_close) - t.count(_open))
    return t

# 日韓頻道中文顯示(2027-01-02 使用者要求):標題直接用中文頻道名,不串日韓原文標題
JPKR_DISPLAY = {
    "日本朝日ANN新聞": "日本朝日ANN新聞",
    "日本電視台新聞": "日本電視台新聞",
    "名古屋電視台新聞": "名古屋電視台新聞",
    "廣島HOME電視台新聞": "廣島HOME電視台新聞",
    "NHK世界台": "NHK世界台",
    "TBS新聞": "TBS新聞",
    "日本富士新聞": "日本富士新聞",
    "東京電視台財經": "東京電視台財經",
    "天氣新聞Weathernews": "天氣新聞Weathernews",
    "北海道電視台新聞": "北海道電視台新聞",
    "札幌電視台新聞": "札幌電視台新聞",
    "朝日放送電視台新聞": "朝日放送電視台新聞",
    "RKB每日放送新聞": "RKB每日放送新聞",
    "朝日新聞": "朝日新聞",
    "讀賣新聞": "讀賣新聞",
    "每日新聞": "每日新聞",
    "共同通信": "共同通信",
    "產經新聞": "產經新聞",
    "日經CNBC": "日經CNBC",
    "ABEMA新聞討論": "ABEMA新聞討論",
    "hololive官方": "hololive官方",
    "彩虹社": "彩虹社",
    "東寶動畫": "東寶動畫",
    "Aniplex動畫": "Aniplex動畫",
    "萬代南夢宮娛樂": "萬代南夢宮娛樂",
    "Lantis動畫音樂": "Lantis動畫音樂",
    "吉本興業": "吉本興業",
    "PONY CANYON音樂": "PONY CANYON音樂",
    "avex音樂": "avex音樂",
    "KING唱片": "KING唱片",
    "環球音樂日本": "環球音樂日本",
    "華納音樂日本": "華納音樂日本",
    "東京MX電視台": "東京MX電視台",
    "京都放送KBS": "京都放送KBS",
    "中京電視台": "中京電視台",
    "KBS世界台": "KBS世界台",
    "韓國YTN新聞": "韓國YTN新聞",
    "韓國聯合新聞台": "韓國聯合新聞台",
    "JTBC新聞": "JTBC新聞",
    "阿里郎電視台": "阿里郎電視台",
    "韓國KBS新聞": "韓國KBS新聞",
    "MBC新聞": "MBC新聞",
    "SBS新聞": "SBS新聞",
    "ChannelA新聞": "ChannelA新聞",
    "TV朝鮮新聞": "TV朝鮮新聞",
    "MBN新聞": "MBN新聞",
    "韓國國會電視": "韓國國會電視",
    "KTV國民放送": "KTV國民放送",
    "OBS京仁電視": "OBS京仁電視",
    "首爾TBS市民放送": "首爾TBS市民放送",
    "韓國經濟電視": "韓國經濟電視",
    "YTN廣播": "YTN廣播",
    "tvN綜藝": "tvN綜藝",
    "SBSRunningMan": "SBSRunningMan",
    "JTBC綜藝頻道": "JTBC綜藝頻道",
    "Diggle經典綜藝": "Diggle經典綜藝",
    "TV朝鮮綜藝": "TV朝鮮綜藝",
}

def extract_best_title(v_title, nickname):
    # 日韓頻道中文顯示:【中文名】中文名,同台多條由外層編號區別
    if nickname in JPKR_DISPLAY:
        display = JPKR_DISPLAY[nickname]
        return f"【{display}】{display}"
    # 固定新聞台美化：【頻道名】區別字直播
    if nickname in FIXED_NEWS_DISPLAY:
        display = FIXED_NEWS_DISPLAY[nickname]
        # 24小時連播標記可能寫成「24 小時」(如東森【古巴宣布與美斷交】東森新聞 51 頻道 24 小時直播),
        # 先正規化再判斷,否則事件標籤會把24小時連播改成事件名、本名消失
        v_title = re.sub(r"24\s+小時", "24小時", v_title)
        # 臨時節目型直播按標題命名：如民視晚間新聞、東森午間新聞
        for prog in ["晚間整點新聞", "晚間重點新聞", "午間整點新聞", "整點新聞", "重點新聞", "晚間新聞", "晚安新聞", "午間新聞", "午安新聞", "晨間新聞", "早安新聞", "夜間新聞", "深夜新聞", "夜線新聞", "十點不一樣", "辣晚報", "私房話", "全視界", "環球大戰線", "有話鏡來講", "賺錢鏡來講", "大選鏡來講", "攏總鏡來講", "下班鏡來講", "新庶民大頭家", "庶民大頭家", "新聞大白話", "少康戰情室", "頭條開講", "新聞龍捲風", "台灣最前線", "年代向錢看", "關鍵時刻", "57爆新聞", "一琪晚餐"]:
            if prog in v_title:
                base = display[:-2] if display.endswith("新聞") else display
                # 同台一臺/二臺等版別區別字要保留，否則同播同一節目會撞名編號（如大愛一臺/二臺同播午安新聞）
                chan_qual = next((q for q in ("一臺", "二臺", "一台", "二台", "海外版") if q in v_title), "")
                # 節目名已含頻道字（如有話鏡來講）就直接用節目名，避免「鏡有話鏡來講」
                if (base and base in prog) or prog in ("新庶民大頭家", "庶民大頭家", "新聞大白話", "少康戰情室", "頭條開講", "新聞龍捲風", "台灣最前線", "年代向錢看", "關鍵時刻", "57爆新聞", "一琪晚餐"):
                    return f"【{display}】{prog}{chan_qual}"
                return f"【{display}】{base}{prog}{chan_qual}"
        # 鏡新聞「XX鏡來講」通則：標題含鏡來講就用節目名，不逐個列名單
        m2 = re.search(r"([\u4e00-\u9fa5]{1,4}鏡來講)", v_title)
        if m2:
            return f"【{display}】{m2.group(1)}"
        # 日報/晚報/晨報型節目通則（如東森世界日報）
        m4 = re.search(r"([\u4e00-\u9fa5]{2,6}(?:日報|晚報|晨報))", v_title)
        if m4 and "24小時" not in v_title:
            prog = m4.group(1)
            base = display[:-2] if display.endswith("新聞") else display
            return f"【{display}】{prog}" if base in prog else f"【{display}】{base}{prog}"
        # 《節目名》型節目通則（如 2026-12-24《POP撞新聞》謝寒冰評論時事）：
        # 用書名號內節目名命名，不可落入臨時新聞-日期截斷主題；24小時連播不套用
        m6 = re.search(r"《([^《》]{2,12})》", v_title)
        if m6 and "24小時" not in v_title and "," not in m6.group(1):
            tag6 = m6.group(1).strip()
            base6 = display[:-2] if display.endswith("新聞") else display
            # 《民視》這類書名號內是頻道本名/台名、不是節目名,不可顯示成【民視新聞】民視,
            # 改用書名號後的主題標臨時新聞(如《民視》主播劉方慈出線)
            if tag6 == base6 or tag6 == display or display.startswith(tag6):
                topic = v_title[m6.end():]
                topic = re.split(r"[｜|／/!！]", topic)[0].strip(" ！!？?。")
                topic = clean_topic(topic)
                return f"【{display}】{base6}臨時新聞-{topic}" if topic else f"【{display}】{base6}臨時新聞"
            return f"【{display}】{tag6}"
        # 中天朋友圈開講節目：【中天朋友圈｜董事長開講】用節目名
        m3 = re.search(r"中天朋友圈[｜|]([^】\s]+)", v_title)
        if m3:
            return f"【{display}】{m3.group(1)}"
        # 非新聞類型分開標示：風景即時、喪禮事件等不要跟新聞直播混在一起
        if any(k in v_title for k in ("合歡山", "積雪", "雪景", "即時影像")):
            return f"【{display}】{display}風景"
        if any(k in v_title for k in ("喪禮", "弔唁", "追思", "告別式")):
            return f"【{display}】{display}喪禮"
        # 全程跟播/完整公開型事件直播標臨時新聞-主題，不可佔新聞台本名、不可只用標籤名撞名編號
        if any(k in v_title for k in ("全程跟播", "完整公開")) and "24小時" not in v_title:
            base = display[:-2] if display.endswith("新聞") else display
            topic = re.sub(r"【[^】]*】", "", v_title)
            topic = re.sub(r"^[🔴🟢\sA-Za-z]*?(LIVE|Live|直播)\s*[／/]?\s*", "", topic.strip())
            topic = re.split(r"[｜|／/!！]", topic)[0].strip(" ！!？?。")
            topic = clean_topic(topic)
            return f"【{display}】{base}臨時新聞-{topic}" if topic else f"【{display}】{base}臨時新聞"
        # 事件/討論型直播用標題開頭的節目標籤命名，避免跟24小時新聞台混淆
        # 例：【問題在晶片】...寰宇新聞台 -> 【寰宇新聞】寰宇問題在晶片
        # 標籤前可能有🔴LIVE等標記，先剝掉；標題自帶24小時的是新聞連播，不套節目標籤
        # Live／【標籤】事件型直播維持臨時新聞-主題；但標題帶英文24h時臨時規則不套用，
        # 節目（如寰宇【國際眾點】...24h live news）會佔本名把24小時連播擠成編號，故此時改按節目標籤命名
        had_live_slash = bool(re.match(r"^(🔴|🟢)?\s*(LIVE|Live|直播)\s*[／/]", v_title.strip()))
        # 標籤前也可能有 #LIVE（如 #LIVE【54陪審團】...），# 要一併剝掉才認得到節目標籤
        stripped = re.sub(r"^(🔴|🟢)?\s*#?\s*(LIVE|Live|直播)?\s*[／/]?\s*", "", v_title.strip())
        # 節目標籤前可能有日期（如 2026-12-24【POP撞新聞】...），先剝掉再認標籤
        stripped = re.sub(r"^\d{4}[-/]\d{1,2}[-/]\d{1,2}\s*", "", stripped)
        # 標籤內是「LIVE‧節目名」型(如TVBS【LIVE‧世界翻轉中 】)也要認節目名,
        # 不可因標籤超過10字認不到而佔本名、把24小時連播擠成編號
        m = re.match(r'^[【\[]((?:LIVE|Live|live)[‧·・\s][^】\]]{2,12}|[^】\]]{2,10})[】\]]', stripped)
        if m:
            # 【#PLive】這類標籤只是直播標記、不是節目名，剝掉Live只剩單一字母(如P)不可當節目名，
            # 標臨時新聞-主題(如公視【#PLive】跨年夜冷氣團報到…曾顯示成「公視P」)
            # 【#跨年直播LIVE】這類以直播/LIVE結尾的事件標籤也不是節目名，標臨時新聞-主題，
            # 不可佔本名把24小時連播擠成編號(如三立跨年事件曾佔三立新聞、連播變三立新聞3)
            if (re.fullmatch(r'#?[A-Za-z]{0,2}(LIVE|Live|live)', m.group(1).strip()) or re.fullmatch(r'#?(跨年|煙火|升旗|倒數|現場|即時|特別|專題).{0,4}(直播|LIVE|Live|live)', m.group(1).strip())) and "24小時" not in v_title:
                base = display[:-2] if display.endswith("新聞") else display
                topic = re.sub(r"【[^】]*】", "", v_title)
                # 標籤前有「Live／」時先剝掉,否則切段只剩Live當主題(如寰宇🔴Live／【跨年特別直播】2027跨年不間斷)
                topic = re.sub(r"^(🔴|🟢)?\s*(LIVE|Live|live|直播)\s*[／/]\s*", "", topic.strip())
                topic = re.split(r"[｜|／]|(?<!\d)/(?!\d)", topic)[0].strip(" ！!？?。")
                topic = clean_topic(topic)
                return f"【{display}】{base}臨時新聞-{topic}" if topic else f"【{display}】{base}臨時新聞"
            tag = re.sub(r"\s*#?\s*(LIVE|Live|live|直播)\s*$", "", m.group(1).strip().lstrip('#')).strip().strip('#').strip()  # 【全球大爆卦#LIVE】剝LIVE後不可留尾巴#
            tag = re.sub(r"^(LIVE|Live|live)[‧·・\s]+", "", tag).strip()  # 【LIVE‧世界翻轉中】剝LIVE前綴留節目名
            # 標題自帶24小時的是新聞連播維持本名；但看盤不中斷/不間斷是財經節目品牌，即使自帶24小時也按節目命名，避免兩條24小時撞名編號。英文24h後綴不算連播標記（事件標題常帶）
            if "24小時" in v_title and tag not in ("看盤不中斷", "看盤不間斷"):
                pass
            elif len(tag) >= 2 and not any(k in tag for k in ("24", "不斷電", "直播", "LIVE", "Live", "新聞台", "完整版")) and tag not in display and (not had_live_slash or "24h" in v_title.lower()):
                base = display[:-2] if display.endswith("新聞") else display
                # 節目名已含頻道字（如 POP撞新聞）就直接用節目名，避免「POP RadioPOP撞新聞」
                if base in tag or tag.startswith(base.split()[0]):
                    return f"【{display}】{tag}"
                return f"【{display}】{base}{tag}"
        # 臨時新聞事件直播（標題自帶24小時的才是新聞連播，維持本名；事件型標臨時新聞）
        # 「🔴LIVE 主題」型（LIVE後接空白、非LIVE／）也是事件直播，如TVBS「🔴LIVE 2026最後一天！迎接2027跨年倒數」，
        # 不可佔本名把24小時連播擠成編號；帶新聞台/不斷電字樣者視為連播不套用
        # LIVE 直接接年份數字(如TVBS「🔴LIVE2027跨年盛典」無空白)也是事件直播
        _live_space = (v_title.strip().lstrip("🔴🟢 ").startswith(("LIVE ", "Live ", "live ")) or bool(re.match(r"(LIVE|Live|live)(?=[0-9])", v_title.strip().lstrip("🔴🟢 ")))) and "新聞台" not in v_title and "不斷電" not in v_title
        if (any(k in v_title for k in ("直播完整版", "LIVE直播", "直播中", "中天直播")) or _live_space or v_title.strip().lstrip("🔴🟢 ").startswith(("直播／", "Live／", "LIVE／", "【LIVE】", "【Live】", "[LIVE]", "【直播】"))) and "24小時" not in v_title and "24h" not in v_title.lower():
            base = display[:-2] if display.endswith("新聞") else display
            topic = re.sub(r"【[^】]*】", "", v_title)
            topic = re.sub(r"^(🔴|🟢)?\s*(LIVE|Live|live|直播)(?:[／/]\s*|\s+|(?=[0-9]))", "", topic.strip())
            # 年份後接空白才是日期前綴可剝；「2026最後一天」這類年份是主題的一部分要保留
            topic = re.sub(r"^\d{4}\s+", "", topic)
            topic = re.split(r"[｜|／]|(?<!\d)/(?!\d)", topic)[0].strip(" ！!？?。")
            topic = clean_topic(topic)
            return f"【{display}】{base}臨時新聞-{topic}" if topic else f"【{display}】{base}臨時新聞"
        # 開匯類談話節目按節目命名（如匯流中午來開匯），不可佔新聞台本名
        m5 = re.search(r"([\u4e00-\u9fa5]{2,6}開匯)", v_title)
        if m5 and "24小時" not in v_title:
            return f"【{display}】{m5.group(1)}"
        # 立法院會議等事件直播標臨時新聞-主題，不可佔本名把其他直播擠成編號（24小時連播除外）
        if any(k in v_title for k in ("立法院", "立院")) and "24小時" not in v_title:
            base = display[:-2] if display.endswith("新聞") else display
            topic = re.sub(r"【[^】]*】", "", v_title)
            topic = re.split(r"[｜|／]|(?<!\d)/(?!\d)", topic)[0].strip(" ！!？?。")
            topic = clean_topic(topic)
            return f"【{display}】{base}臨時新聞-{topic}" if topic else f"【{display}】{base}臨時新聞"
        # 原音呈現型事件直播（如美股開盤原音呈現LIVE）標臨時新聞-主題，不可佔本名把24小時連播擠成編號
        if "原音呈現" in v_title and "24小時" not in v_title:
            base = display[:-2] if display.endswith("新聞") else display
            topic = re.sub(r"【[^】]*】", "", v_title)
            # 主題不可在第一個空白就切掉(如「東京證券交易所 舉行2026年交易收市儀式」
            # 只剩地點),先取｜前整段、剝掉尾巴的原音呈現標記再清理
            topic = re.split(r"[｜|／/]", topic.strip())[0].strip(" ！!？?。")
            topic = re.sub(r"\s*原音呈現.*$", "", topic).strip()
            topic = clean_topic(topic)
            return f"【{display}】{base}臨時新聞-{topic}" if topic else f"【{display}】{base}臨時新聞"
        # 事件直播標題以｜LIVE結尾（如國安基金...財委會審修法草案｜LIVE）標臨時新聞-主題，
        # 不可佔本名把24小時連播擠成編號；標題自帶24小時/24H的連播不套用
        if re.search(r"[｜|]\s*(LIVE|Live|live)\s*$", v_title.strip()) and "24小時" not in v_title and "24H" not in v_title and "24h" not in v_title:
            base = display[:-2] if display.endswith("新聞") else display
            topic = re.sub(r"【[^】]*】", "", v_title)
            topic = re.split(r"[｜|／]|(?<!\d)/(?!\d)", topic)[0].strip(" ！!？?。")
            topic = clean_topic(topic)
            if len(topic) >= 4:
                return f"【{display}】{base}臨時新聞-{topic}"
        # 節目/主題型直播通則：原始標題完全沒有24小時/直播/LIVE等連播標記、也沒寫頻道名，
        # 多半是節目或主題直播（如TVBS財經股市主題句），標臨時新聞-主題，不可佔本名把24小時連播擠成編號
        if not any(k in v_title for k in ("24小時", "24 小時", "24H", "24h", "直播", "LIVE", "Live", "live", "不斷電", "線上看", "新聞台")):
            base = display[:-2] if display.endswith("新聞") else display
            # 台名只出現在尾段署名(如「迎接2027！直擊跨年台北街頭… I TVBS NEWS」)不算連播,
            # 只看首段有沒有台名,否則事件直播會佔本名把24小時連播擠成編號
            _head = re.split(r"[｜|／]|(?<!\d)/(?!\d)|\sI\s", re.sub(r"【[^】]*】", "", v_title).strip())[0]
            if base not in _head and display not in _head:
                topic = re.sub(r"【[^】]*】", "", v_title)
                # 首段太短（如「台股 輝達...」首段僅2字）時併入後續段落湊主題，避免落回本名擠編號
                topic = re.split(r"[｜|／]|(?<!\d)/(?!\d)|\sI\s", topic.strip())[0].strip(" ！!？?。")
                topic = clean_topic(topic)
                if len(topic) >= 4:
                    return f"【{display}】{base}臨時新聞-{topic}"
        # 東森兩條24小時連播：一條標題以EBC開頭，標EBC東森新聞區分
        if display == "東森新聞" and v_title.strip().lstrip("🔴🟢 ").startswith("EBC"):
            return "【東森新聞】EBC東森新聞"
        qualifier = ""
        for q in FIXED_NEWS_QUALIFIERS:
            if q == "全球" and "全球股市" in v_title:
                continue
            if q in v_title and q not in display:
                qualifier = q
                break
        return f"【{display}】{display}{qualifier}"

    # 國會特殊處理
    if "國會頻道" in nickname:
        segments = re.split(r'[\|\-\—\–]', v_title)
        return f"【國會頻道】{segments[0].strip()}" if len(segments) > 1 else f"【國會頻道】{v_title}"

    # 風景品牌標準化
    brand = nickname
    for b in ["高雄", "台北", "桃園", "新北", "阿里山", "東部海岸", "MangoTV"]:
        if b in nickname: brand = b; break

    # 地區版別（美洲/亞洲/歐洲等）要保留，否則同頻道多條直播標題會撞名
    region = ""
    m = re.search(r'[（(](美洲|亞洲|亚洲|歐洲|欧洲|非洲|大洋洲|北美|南美)[）)]', v_title)
    if m:
        region = m.group(1).replace("亚洲", "亞洲").replace("欧洲", "歐洲")

    # 清理地標名稱
    clean_title = re.sub(r'[【\[\(].*?[】\]\)]', '', v_title).strip()
    
    # 嘗試從標題提取中文核心
    chinese_parts = "".join(re.findall(r'[\u4e00-\u9fa5]+', clean_title))
    # 只移除品牌本身與贅字；城市名若不是品牌要保留（例如非凡大探索的台北/高雄美食篇）
    for n in ["即時影像", "直播", "官方", brand]:
        chinese_parts = chinese_parts.replace(n, "")
        
    landmark = chinese_parts if len(chinese_parts) >= 2 else ""
    
    # 英文翻譯救援
    if not landmark:
        for eng, chi in LANDMARK_MAP.items():
            if eng.lower() in v_title.lower(): landmark = chi; break
            
    return f"【{brand}】{region}{landmark if landmark else clean_title[:15]}"

# ==========================================
# 3. 核心抓取邏輯 (只抓正在直播 + 以影片 ID 去重)
# ==========================================
VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


def extract_video_id_from_url(url):
    """從 watch / live / youtu.be 網址取出影片 ID，供手動連結去重。"""
    match = re.search(r"(?:[?&]v=|/live/|youtu\.be/)([A-Za-z0-9_-]{11})", url or "")
    return match.group(1) if match else None


def normalize_channel_base(url):
    """去掉頻道網址尾端的分頁路徑，避免變成 /streams/streams。"""
    base = (url or "").split("?")[0].rstrip("/")
    for suffix in ("/streams", "/videos", "/featured", "/live"):
        if base.endswith(suffix):
            base = base[: -len(suffix)]
            break
    return base


def channel_search_paths(base_url):
    base = normalize_channel_base(base_url)
    if "youtube.com" in base:
        # /streams 列出該頻道目前與過去的直播；失敗時才退回 /live 與首頁
        return [f"{base}/streams", f"{base}/live", base]
    return [base_url]


def iter_entries(info):
    """攤平 yt-dlp 回傳的 entries（含巢狀清單）。"""
    if not isinstance(info, dict):
        return
    entries = info.get("entries")
    if entries:
        for entry in entries:
            yield from iter_entries(entry)
    elif info.get("id"):
        yield info


def is_confirmed_live(entry, verify_ydl, verified_cache):
    """
    只認 live_status == "is_live"（正在直播）。
    is_upcoming（預告）、was_live / post_live（已結束）一律排除。
    狀態不明但 is_live 為真時，逐支開啟影片頁再驗證一次。
    """
    # 會員專屬直播排除（2026-12-20 使用者要求）：availability 或標題標示會員專屬都不收
    if entry.get("availability") in ("subscriber_only", "premium_only", "needs_auth"):
        return False
    title = entry.get("title") or ""
    if any(k in title for k in ("會員專屬", "會員限定", "Members only", "members only", "メン限", "メンバー限定", "멤버십 전용")):
        return False
    live_status = entry.get("live_status")
    if live_status == "is_live":
        return True
    if live_status in ("is_upcoming", "was_live", "post_live", "not_live"):
        return False
    if entry.get("is_live") is not True:
        return False

    video_id = entry.get("id")
    if video_id in verified_cache:
        return verified_cache[video_id]
    confirmed = False
    try:
        info = verify_ydl.extract_info(
            f"https://www.youtube.com/watch?v={video_id}", download=False
        )
        confirmed = bool(info) and info.get("live_status") == "is_live" and info.get("availability") not in ("subscriber_only", "premium_only", "needs_auth")
    except Exception:
        confirmed = False
    verified_cache[video_id] = confirmed
    return confirmed


def get_live_info():
    common_opts = {
        'quiet': True,
        'skip_download': True,
        'ignoreerrors': True,  # 報錯不中斷
        'no_warnings': True,
        'socket_timeout': 15,
        'extra_headers': {
            'Accept-Language': 'zh-TW,zh;q=0.9',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    }
    ydl_opts = {
        **common_opts,
        'extract_flat': True,
        'playlist_items': '1-20',
    }
    verify_opts = {
        **common_opts,
        'extract_flat': False,
    }

    final_output = []
    used_titles = set()
    all_seen_video_ids = set()
    all_seen_urls = set()
    auto_live_count = 0
    verified_cache = {}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl, yt_dlp.YoutubeDL(verify_opts) as verify_ydl:
        for genre, channels in CATEGORIES.items():
            genre_list = []

            # A. 加入手動保底連結（以影片 ID 去重，同一支只留一條）
            if genre in MANUAL_LINKS:
                for item in MANUAL_LINKS[genre]:
                    url = item.split(',')[-1].strip()
                    video_id = extract_video_id_from_url(url)
                    if video_id:
                        if video_id in all_seen_video_ids:
                            continue
                        all_seen_video_ids.add(video_id)
                    elif url in all_seen_urls:
                        continue
                    all_seen_urls.add(url)
                    genre_list.append(item)

            # B. 自動抓取正在直播的 watch 連結
            print(f">>> 正在掃描分類: {genre}")
            for nickname, base_url in channels.items():
                for path in channel_search_paths(base_url):
                    try:
                        info = ydl.extract_info(path, download=False)
                    except Exception as exc:
                        print(f"    略過 {nickname}（{path}）：{exc}")
                        continue
                    if not info:
                        continue

                    entries = list(iter_entries(info))
                    if not entries:
                        continue

                    for entry in entries:
                        video_id = entry.get('id')
                        if not video_id or not VIDEO_ID_RE.match(str(video_id)):
                            continue
                        if video_id in all_seen_video_ids:
                            continue
                        if not is_confirmed_live(entry, verify_ydl, verified_cache):
                            continue

                        video_url = f"https://www.youtube.com/watch?v={video_id}"
                        final_title = extract_best_title(entry.get('title', ''), nickname)
                        final_title = " ".join(final_title.replace(",", "").split())
                        if final_title in used_titles:
                            n = 2
                            while f"{final_title}{n}" in used_titles:
                                n += 1
                            final_title = f"{final_title}{n}"
                        used_titles.add(final_title)
                        genre_list.append(f"{final_title},{video_url}")
                        all_seen_video_ids.add(video_id)
                        all_seen_urls.add(video_url)
                        auto_live_count += 1

                    # /streams 已成功讀取就不再試其他路徑，避免重複與誤抓
                    break

            if genre_list:
                final_output.append(genre)
                final_output.extend(genre_list)
                final_output.append("")

    if auto_live_count == 0:
        raise SystemExit("沒有抓到任何正在直播的影片，保留舊的 live_list.txt，不覆寫。")

    print(f"共抓到 {auto_live_count} 條正在直播的連結（已去重）。")
    return final_output


def write_playlist_m3u(results):
    """把 live_list 內容轉成 playlist.m3u（原 TWJK01/YouTubetp 的功能，2026-12-20 併入本 repo，一次產出兩個檔案）"""
    from datetime import datetime
    update_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    m3u = f"#EXTM3U\n# Last Update: {update_time}\n"
    current_group = "其他"
    count = 0
    for line in results:
        line = line.strip()
        if not line:
            continue
        if ",#genre#" in line:
            current_group = line.split(",")[0].strip()
            continue
        if "," in line and "http" in line:
            title, url = line.rsplit(",", 1)
            title, url = title.strip(), url.strip()
            video_id = extract_video_id_from_url(url)
            if video_id:
                logo = f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg"
                m3u += f'#EXTINF:-1 tvg-logo="{logo}" group-title="{current_group}",{title}\n'
            else:
                m3u += f'#EXTINF:-1 group-title="{current_group}",{title}\n'
            m3u += f"{url}\n"
            count += 1
    with open("playlist.m3u", "w", encoding="utf-8") as f:
        f.write(m3u)
    print(f"playlist.m3u 產出成功，共 {count} 個頻道。")


if __name__ == "__main__":
    results = get_live_info()
    with open("live_list.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(results).strip() + "\n")
    write_playlist_m3u(results)
    print("\n✅ 清單產出成功，請檢查 live_list.txt 與 playlist.m3u")
