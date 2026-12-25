Title: Internet radio fav list
Slug: internet-radio-favlist
Date: 2010-09-10 10:05:43
Modified: 2014-01-14 10:06:43
Tags: music, media, radio, streaming, playlist
Category: Blog 
Author: Vibek Raj Maurya 
Lang: EN
Summary: What I listen to and what I listen on: rock and indie stations, the players I use on Ubuntu, Windows, Android and Mac, and a few standalone radios I was tempted to buy. The full station list is included as an XML file you can reuse.

My favorite internet radio playlist in [XML](https://docs.google.com/leaf?id=0B8IiFn2ckr59Yjk0YThlZDQtYjEwZC00MjY3LTk1ZTctMjc5MWYzM2ExNTJi&sort=name&layout=list&num=50" target="_blank").

I am usually tuned to [Kerrang!](http://www.kerrang.com/) and [SomaFM Indie Pop Rock](http://somafm.com/) most of the time. I use [Radio Screenlet](http://gnome-look.org/content/show.php/Radio+Screenlet?content=63764" target="_blank") on Ubuntu and [Screamer Radio ](http://www.screamer-radio.com/" taget="_blank") on Windows 7. And, [A online Radio ](http://www.androlib.com/android.application.com-leadapps-android-radio-jjBx.aspx)on my Android.

I am thinking about buying an internet radio – might do in a few weeks/months. Under consideration [Philips NP 1100](http://shop.philips.dk/servlet/ControllerServlet?Action=DisplayProductDetailsPage&Locale=da_DK&SiteID=rpeeub2c&productID=128700300&origin=google_3789817_335741246_E&esvcid=S1281191654_ADOGOE_AGI3789817_CRE5781730353_TID335741246_RFDd3d3Lmdvb2dsZS5jb20%3D_RAWUGhpbGlwcyUyME5QJTIwMTEwMA%3D%3D), [Squeeze Box Touch](http://www.logitech.com/da-dk/speakers-audio/wireless-music-systems/devices/5745), [Squeeze Box](http://www.logitech.com/da-dk/speakers-audio/wireless-music-systems/devices/5847)… and adding!

Update: On summer 2011 I discovered [Ties of senses](http://www.musicgoal.com/radio-station/id/1000044803/)….one word, Awesome!! 

Update: June 2013. I have [Radium](https://www.google.com/maps/d/embed?mid=zcYrwVypEEB0.kFyh85jrvpGs&hl" target="_blank") in my Macbook Pro.



**XML File**
```python
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>

<Screamer version="Screamer Radio Favorites">
		
		<Group title="Favs" comment="">
			<Station title="Kerrang! Radio" url="http://kerrangradio.co.uk">
				<source>http://icy-e-01.sharp-stream.com/kerrang.mp3.m3u</source>
			</Station>
			<Station title="SomaFM Indie Pop" url="http://somafm.com">
				<source>http://somafm.com/wma128/indiepop.asx</source>
			</Station>
			<Station title="WJOE Pink Floyd" url="http://www.sunriseradio.com/">
				<Source>http://wjoe.piscitella.com:8000/listen.pls</Source>
			</Station>	
			<Station title="XFM" url="http://www.xfm.co.uk/">
				<source>http://media-ice.musicradio.com/XFMMP3.m3u</source>
			</Station>	
			<Station title="NME Radio" url="http://www.nme.com/radio">
				<source>http://78.129.196.139:8048</source>
			</Station>
			<Station title=".977 The Rock Channel" url="http://www.977music.com/">
				<Source>http://www.977music.com/tunein/web/rock.asx</Source>
			</Station>
			<Station title="Arrow FM" url="http://arrowfm.co.uk">
				<source>http://mediasrv-sov.musicradio.com/Arrow</source>
			</Station>				
			<Station title="Northsound 2" url="http://arrowfm.co.uk">
				<source>http://icy-e-01.sharp-stream.com:80/northsound2.mp3</source>
			</Station>	
			<Station title="Original 106 Aberdeen" url="http://www.originalfm.com/">
				<source>http://sharpflow.sharp-stream.com:8000/original106.mp3</source>
			</Station>	
			<Station title="ampedOut" url="http://ampedout.net/">
				<Source>http://ampedout.net/ampedOut-128k.pls</Source>
			</Station>
			<Station title="DR Rock" url="http://dr.dk/rock/">
						<Source>http://www.dr.dk/netradio/metafiler/asx/DR_Rock_32.asx</Source>
			</Station>

		</Group>	

		<Group title="BBC" comment="">
			<Station title="BBC World Service" url="http://www.bbc.co.uk/worldservice/">
				<Source>http://www.bbc.co.uk/worldservice/meta/tx/nb/live_infent_au_nb.asx</Source>
			</Station>
			<Station title="BBC Scotland" url="http://www.bbc.co.uk/scotland/">
				<Source>http://wmlive.bbc.co.uk/wms/nations/scotland</Source>
			</Station>			
			<Station title="BBC 1Xtra" url="http://www.bbc.co.uk/1xtra/index.shtml?logo">
				<Source>http://www.bbc.co.uk/1xtra/realmedia/1xtra_hi.asx</Source>
				<Source>http://www.bbc.co.uk/1xtra/realmedia/1xtra.asx</Source>
			</Station>
			<Station title="BBC 6 Music" url="http://www.bbc.co.uk/6music/">
				<Source>http://www.bbc.co.uk/6music/ram/6music_hi.asx</Source>
				<Source>http://www.bbc.co.uk/6music/ram/6music.asx</Source>
			</Station>
			<Station title="BBC 7" url="http://www.bbc.co.uk/bbc7/">
				<Source>mms://wmlive.bbc.co.uk/wms/bbc7/hi_s2</Source>
				<Source>http://www.bbc.co.uk/bbc7/realplayer/bbc7.asx</Source>
			</Station>
			<Station title="BBC Asian Network" url="http://www.bbc.co.uk/asiannetwork/index.shtml?logo">
				<Source>http://www.bbc.co.uk/asiannetwork/rams/asiannet_hi.asx</Source>
				<Source>http://www.bbc.co.uk/asiannetwork/rams/asiannet.asx</Source>
			</Station>
			<Station title="BBC Five Live Sports Extra" url="http://www.bbc.co.uk/fivelive/sportsextra/">
				<Source>http://www.bbc.co.uk/fivelive/live/live_sportsextra.asx</Source>
				<Source>http://www.bbc.co.uk/fivelive/live/live_sportsextra_int.asx</Source>
			</Station>
			<Station title="BBC Radio 1" url="http://www.bbc.co.uk/radio1/">
				<Source>http://www.bbc.co.uk/radio1/wm_asx/aod/radio1_hi.asx</Source>
			</Station>
			<Station title="BBC Radio 2" url="http://www.bbc.co.uk/radio2/">
				<Source>http://www.bbc.co.uk/radio2/wm_asx/aod/radio2_hi.asx</Source>
			</Station>
			<Station title="BBC Radio 3" url="http://www.bbc.co.uk/radio3/">
				<Source>http://www.bbc.co.uk/radio3/wm_asx/aod/radio3_hi.asx</Source>
			</Station>
			<Station title="BBC Radio 4" url="http://www.bbc.co.uk/radio4/">
				<Source>http://www.bbc.co.uk/radio4/wm_asx/aod/radio4.asx</Source>
				<Source>http://www.bbc.co.uk/radio4/wm_asx/aod/radio4_lw.asx</Source>
			</Station>
			<Station title="BBC Radio Five Live" url="http://www.bbc.co.uk/fivelive/">
				<Source>http://www.bbc.co.uk/fivelive/live/live_int.asx</Source>
				<Source>http://www.bbc.co.uk/fivelive/live/live.asx</Source>
			</Station>	
		</Group>
		
		<Group title="Denmark" comment="">
			<Station title="Radio 100FM" url="http://radio100fm.dk">
				<source>http://onair.100fmlive.dk/100fm_live.mp3.m3u</source>
			</Station>
			<Station title="The Voice" url="http://screamer-radio.com">
				<source>http://dix.media.webpartner.dk/voice128</source>
			</Station>
			<Station title="DR P1" url="http://dr.dk">
				<source>http://www.dr.dk/netradio/Metafiler/ASX/DR_P1_128.asx</source>
			</Station>	
			
		</Group>	
		
		
		<Group title="Nepali Station" comment="">
			<Station title="Kantipur FM" url="http://kfm961.com/">
				<Source>http://67.202.67.18:8208/</Source>
			</Station>
			<Station title="Ujyaalo FM" url="http://www.unn.com.np/listenlive.php">
				<Source>mms://64.62.166.162/ujyaalofm</Source>
			</Station>			
			<Station title="Nepal FM" url="http://radiosagarmatha.org">
				<Source>mms://64.62.166.162/nepalFM</Source>
			</Station>
			<Station title="Nepali Collection" url="http://nepalicollections.sytes.net">
				<Source>http://nepalicollections.sytes.net:8000</Source>
			</Station>
			<Station title="Hits FM" url="http://hitsfm.com.np">
				<Source>rtsp://64.62.166.162/hitsfm</Source>
			</Station>

			<Station title="Sagarmatha FM" url="http://radiosagarmatha.org">
				<Source>mms://64.62.166.162/sagarmatha_fm</Source>
			</Station>
		</Group>
		
		<Group title="Others" comment="">
			<Station title="Radio TeenTaal" url="http://www.radioteentaal.com/">
					<Source>http://www.radioteentaal.com/masala128.m3u</Source>
			</Station>

			<Station title="Radio Mirchi" url="http://www.radioteentaal.com/">
					<Source>http://www.radiofiji.com.fj/asx/radiomirchi.asx</Source>
			</Station>
	
			
			<Station title="Sunrise Radio (UK)" url="http://www.sunriseradio.com/">
				<Source>mms://venus.radica.com/sunrise</Source>
			</Station>
		</Group>
```
