Title: Population Nepal 1981-2011
Slug: population-nepal-1981-2011
Date: 2012-01-12 10:05:43
Modified: 2012-01-12 10:06:43
Tags: nepal, gis, open-data, population, google-maps
Category: Blog 
Author: Vibek Raj Maurya 
Lang: EN
Summary: Three decades of census figures for Nepal, turned into a map and two charts. They compare how each zone grew between 1981 and 2011, and how the population was split between the mountains, the hills and the Terai plains in the latest count.
Yet another data mashup with fusiontables

Population data extracted from none other than[ Central Bureau of Statistics](http://cbs.gov.np/)

And, finally fiddling around with google charts functions.  
<iframe frameborder="no" height="400" scrolling="no" src="https://www.google.com/fusiontables/embedviz?viz=MAP&q=select+col0%3E%3E1+from+1FIa0InJqH5zvKl-_4oC4luMkPxtxbMMGWMa1W-A&h=false&lat=28.37657075689076&lng=84.35195159909995&z=7&t=1&l=col0%3E%3E1" width="750"></iframe>

**Zone Aggregate 1981-2011**  
<iframe frameborder="no" height="300" scrolling="no" src="https://www.google.com/fusiontables/embedviz?viz=GVIZ&t=BAR&gco_isStacked=false&gco_booleanRole=certainty&gco_hAxis=%7B%22useFormatFromData%22%3Atrue%2C+%22viewWindowMode%22%3A%22pretty%22%2C+%22viewWindow%22%3A%7B%22max%22%3Anull%2C+%22min%22%3Anull%7D%2C+%22minValue%22%3Anull%2C+%22maxValue%22%3Anull%7D&gco_vAxes=%5B%7B%22useFormatFromData%22%3Atrue%2C+%22minValue%22%3Anull%2C+%22maxValue%22%3Anull%2C+%22viewWindow%22%3Anull%2C+%22viewWindowMode%22%3Anull%7D%2C%7B%22useFormatFromData%22%3Atrue%7D%5D&gco_legend=right&gco_series=%7B%220%22%3A%7B%22color%22%3A%22%236aa84f%22%7D%2C+%221%22%3A%7B%22color%22%3A%22%233d85c6%22%7D%2C+%222%22%3A%7B%22color%22%3A%22%23f6b26b%22%7D%2C+%223%22%3A%7B%22color%22%3A%22%2385200c%22%7D%7D&containerId=gviz_canvas&q=select+col8%3E%3E0%2C+SUM(col1%3E%3E0)%2C+SUM(col2%3E%3E0)%2C+SUM(col3%3E%3E0)%2C+SUM(col4%3E%3E0)+from+1FIa0InJqH5zvKl-_4oC4luMkPxtxbMMGWMa1W-A&qrs=+where+col8%3E%3E0+%3E%3D+&qre=+and+col8%3E%3E0+%3C%3D+&qe=+group+by+col8%3E%3E0+limit+14&width=500&height=300" width="500"></iframe>

**Regional Aggregate 2011 (Himal, Pahad and Terai)**  
<iframe frameborder="no" height="300" scrolling="no" src="https://www.google.com/fusiontables/embedviz?viz=GVIZ&t=PIE&gco_is3D=true&gco_pieHole=0&gco_booleanRole=certainty&gco_colors=%5B%22%23f6b26b%22%2C%22%239fc5e8%22%2C%22%236aa84f%22%2C%22%23109618%22%2C%22%23990099%22%2C%22%230099C6%22%2C%22%23DD4477%22%2C%22%2366AA00%22%2C%22%23B82E2E%22%2C%22%23316395%22%2C%22%23994499%22%2C%22%2322AA99%22%2C%22%23AAAA11%22%2C%22%236633CC%22%2C%22%23E67300%22%2C%22%238B0707%22%2C%22%23651067%22%2C%22%23329262%22%2C%22%235574A6%22%2C%22%233B3EAC%22%2C%22%23B77322%22%2C%22%2316D620%22%2C%22%23B91383%22%2C%22%23F4359E%22%2C%22%239C5935%22%2C%22%23A9C413%22%2C%22%232A778D%22%2C%22%23668D1C%22%2C%22%23BEA413%22%2C%22%230C5922%22%2C%22%23743411%22%5D&gco_hAxis=%7B%22useFormatFromData%22%3Atrue%2C+%22viewWindowMode%22%3A%22pretty%22%2C+%22viewWindow%22%3A%7B%22max%22%3Anull%2C+%22min%22%3Anull%7D%2C+%22minValue%22%3Anull%2C+%22maxValue%22%3Anull%7D&gco_vAxes=%5B%7B%22useFormatFromData%22%3Atrue%2C+%22viewWindowMode%22%3A%22pretty%22%2C+%22viewWindow%22%3A%7B%22max%22%3Anull%2C+%22min%22%3Anull%7D%2C+%22minValue%22%3Anull%2C+%22maxValue%22%3Anull%7D%2C%7B%22useFormatFromData%22%3Atrue%2C+%22viewWindowMode%22%3A%22pretty%22%2C+%22viewWindow%22%3A%7B%22max%22%3Anull%2C+%22min%22%3Anull%7D%2C+%22minValue%22%3Anull%2C+%22maxValue%22%3Anull%7D%5D&gco_legend=right&gco_theme=maximized&gco_title=Regional+Distribution+&containerId=gviz_canvas&q=select+col7%3E%3E0%2C+SUM(col4%3E%3E0)+from+1FIa0InJqH5zvKl-_4oC4luMkPxtxbMMGWMa1W-A&qrs=+where+col7%3E%3E0+%3E%3D+&qre=+and+col7%3E%3E0+%3C%3D+&qe=+group+by+col7%3E%3E0+limit+3&width=500&height=300" width="500"></iframe>


