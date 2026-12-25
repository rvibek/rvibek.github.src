Title: Basemap and xkcd() in Matplotlib
Slug: basemap-and-xkcd-in-matplotlib
Date: 2017-09-15 21:25:38
Modified: 2017-09-29 20:25:59
Category: Blog
Tags: python, matplotlib, gis, nepal, tutorial
Author: Vibek Raj Maurya
Lang: EN
Summary: A hand-drawn map of South Asia, made entirely in code. After a weekend of video tutorials, I combined two Matplotlib features to plot the region's capitals in the style of the xkcd web comic. The Python script and an SVG are included.

I have been following [santdex's YouTube](https://www.youtube.com/user/sentdex){:target="_blank"} for Python-related series. Although I have been using  [matplotlib](https://matplotlib.org){:target="_blank"} for super quick charting, I had never paid much attention what goes under the hood and barely used customisations. 

Yet another 'binge' watching - [Matplotlib Tutorial Series - Graphing in Python](https://www.youtube.com/playlist?list=PLQVvvaa0QuDfefDfXb9Yf0la1fPDKluPF){:target="_blank"}. And, for your viewing pleasure [xkcd](https://xkcd.com){:target="_blank"} styled map of South Asia. 

[![xkcd South Asia](https://res.cloudinary.com/rvibek-com-np/image/upload/v1505491453/xkcd_southasia_xkcd_ag53g2.png)](http://res.cloudinary.com/rvibek-com-np/image/upload/v1505491453/xkcd_southasia_xkcd_ag53g2.png){:target="_blank"}

[Download SVG](https://res.cloudinary.com/rvibek-com-np/image/upload/v1505491459/xkcd_southasia_xkcd_fbryap.svg){:target="_blank"}



```python
from mpl_toolkits.basemap import Basemap
import matplotlib.pyplot as plt
import matplotlib
import pandas as pd
import requests

plt.xkcd()


font = {
        'family': 'xkcd',
        'size'   : 4.5}

matplotlib.rc('font', **font)

#get capital cities' coordinates
url = 'https://docs.google.com/spreadsheets/d/e/2PACX-1vQT6XItC-X5LNOYb2Nh7kPk5ANxHkoFLX8wRXBD0ywD8zNDRCdTKCt0V6bw9A3Y4XLCpgs-NDNUr-Qm/pub?gid=1498534080&single=true&output=csv'
df = pd.read_csv(url)


ax1 = plt.subplot(111)

m = Basemap(projection = 'mill', 
            llcrnrlat=2,llcrnrlon=60,urcrnrlat=40, urcrnrlon=98,
            ax = ax1)
m.drawcountries(linewidth=0.5)
m.drawcoastlines(linewidth=0.5)
m.fillcontinents(color="grey")
m.drawmapboundary()


for point in range(len(df)):
    x,y = m(df.Longitude[point], df.Latitude[point])
    ax1.annotate(df.Capital[point], xy=(x,y), xycoords='data',
                textcoords='offset points', xytext=(0,5))
    ax1.plot(x,y, marker='o', color='indianred')

plt.title('xkcd - South Asia', size=16)

#saving file
#plt.savefig('xkcd_southasia.png', format='png', dpi=600)

plt.show()

```

Check out [xkcd showcase in matplotlib site](https://matplotlib.org/xkcd/examples/showcase/xkcd.html"){:target="_blank"} for more
