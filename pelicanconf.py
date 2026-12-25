#!/usr/bin/env python
# -*- coding: utf-8 -*- #


AUTHOR = u'Vibek Raj Maurya'
SITENAME = u'rvibek'
SITE_TITLE  =  u'rvibek | Vibek Raj Maurya'
SITESUBTITLE = u'...in the making'
SITEURL = 'https://rvibek.com.np'

BIO = "Data analyst & AI enthusiast currently based in Copenhagen. Previously lived in Kathmandu, Pokhara, Geneva, Cairo, Nairobi, Hargeisa. Love urban photography."

PATH = 'content'
THEME = 'themes/hyde'
STATIC_PATHS = ['images', 'static', 'extra/robots.txt']

# Generated from the post list on every build, for search engines and LLMs
DIRECT_TEMPLATES = ['index', 'tags', 'categories', 'authors', 'archives', 'sitemap', 'llms']
SITEMAP_SAVE_AS = 'sitemap.xml'
LLMS_SAVE_AS = 'llms.txt'

# Allow .html files inside STATIC_PATHS (self-contained interactive stories)
# to be copied as-is instead of being parsed as articles.
STATIC_EXCLUDE_SOURCES = False

COVER_IMG_URL = 'https://res.cloudinary.com/rvibek-com-np/image/upload/v1486821421/ghostium800_y3y8pa.jpg'
PROFILE_IMG_URL = 'https://res.cloudinary.com/rvibek-com-np/image/upload/v1486821422/logo_dpmyds.png'
AUTHOR_EMAIL = 'rvibek@gmail.com'

# DISQUS_SITENAME = 'rvibekblog'  # rvibekghost
GOOGLE_ANALYTICS = "G-L604VWR6YF"


TIMEZONE = 'Europe/Copenhagen'
DEFAULT_DATE_FORMAT = '%B %d, %Y' 
COLOR_THEME = '00'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = 'feeds/all.atom.xml'
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
MENUITEMS = (
    ('Home', SITEURL),
    ('About', SITEURL + '/authors.html'),
)

# Social widget
SOCIAL = (
    ('email', 'mailto:contact@rvibek.com.np'),
    # ('flickr', 'https://flickr.com/rvibek'),
    ('github', 'https://github.com/rvibek'),
    ('instagram', 'https://instagram.com/rvibek'),
    ('linkedin', 'https://www.linkedin.com/in/rvibek/'),
    # ('Twitter', 'https://twitter.com/rvibek')

)

DEFAULT_PAGINATION = 8


PAGINATED_TEMPLATES = {'index': None, 'tag': None, 'category': None, 'author': None, 'articles': None}
# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

ARTICLE_EXCLUDES = ('pages', 'authors', 'static')


EXTRA_PATH_METADATA = {
    'extra/robots.txt': {'path': 'robots.txt'},
    'extra/favicon.ico': {'path': 'favicon.ico'}
}

FOOTER_TEXT = '<a href="https://github.com/jvanz/pelican-hyde" target="_blank">pelican-hyde</a>, a theme based on <a href="https://github.com/poole/hyde"  target="_blank">Hyde</a>. Powered by <a href="https://getpelican.com">Pelican</a>'

