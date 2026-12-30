# Long-form guide articles (pillar content). Body is trusted HTML written by us.
# Placeholders: {toc} {areas} {faq}. Image markers expanded at the bottom:
#   [[fig file | alt | caption]]  and  [[gal file|alt ;; file|alt ;; ...]]
import re

ARTICLES = []

def _fig(m):
    f, alt, cap = ([x.strip() for x in m.group(1).split('|')] + ['', ''])[:3]
    cls = 'post-fig'
    fc = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="{cls}"><img src="/images/{f}" alt="{alt}" loading="lazy">{fc}</figure>'

def _gal(m):
    items = [x.strip().split('|') for x in m.group(1).split(';;')]
    cls = 'post-gallery three' if len(items) == 3 else 'post-gallery'
    out = ''.join(f'<figure class="post-fig"><img src="/images/{f.strip()}" alt="{a.strip()}" loading="lazy"></figure>' for f, a in items)
    return f'<div class="{cls}">{out}</div>'

def expand(body):
    body = re.sub(r'\[\[fig ([^\]]+)\]\]', _fig, body)
    body = re.sub(r'\[\[gal ([^\]]+)\]\]', _gal, body)
    return body

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='media-wall-cost-wesley-chapel',
 title="How Much Does a Media Wall Cost in Florida? 2026 Price Guide",
 h1="How much does a <em>media wall</em> cost in Florida?",
 desc="Real 2026 media wall prices in Wesley Chapel and Tampa Bay: accent walls from $1,500, full media walls $3,500 to $4,000, large builds $6,000 to $10,000+. What changes the price, plus materials, fireplaces, lighting and how to get an exact quote.",
 lead="Accent walls start from $1,500. A full media wall is typically $3,500 to $4,000, and large custom builds run $6,000 to $10,000 or more. Here is what drives those numbers.",
 date='2026-11-15',
 hero='white-shiplap-media-wall-wood-mantel-soundbar-electric-wesley-chapel.jpg',
 hero_alt='White shiplap media wall with wood mantel, soundbar and electric fireplace in Wesley Chapel',
 service='media-accent-walls',
 toc=[('short','The short answer'),('types','Three kinds of projects'),('factors','What changes the price'),('materials','Materials'),('fireplace','Fireplace and lighting'),('florida','Florida things to know'),('budget','Keeping it on budget'),('quote','How to get an exact quote'),('faq','FAQ')],
 faq=[
  ("How much does a media wall cost?","An accent wall with a TV mount and a mantel starts from $1,500. A full media wall with built-in shelves or cabinets is typically $3,500 to $4,000, and large custom projects run $6,000 to $10,000 or more. The exact price depends on wall size, design and materials."),
  ("What is the difference between an accent wall and a media wall?","An accent wall is a decorative feature wall, usually panels, slats or shiplap. A media wall is built around the TV and can include shelves, cabinets, a mantel and a fireplace. Many projects combine both."),
  ("How long does it take to build a media wall?","A simple accent wall is often a day or two. A full media wall usually takes several days, and a large custom build can take longer. I give you a timeline with the estimate."),
  ("Do I need an electrician for a fireplace or lighting?","If the design needs a new outlet or any new electrical wiring, a licensed electrician must do that part. I do not do electrical wiring, but I build the wall around it and plan the layout so the electrician knows exactly what is needed."),
  ("Is a media wall cheaper than buying a built-in entertainment center?","Often it is more cost-effective for a whole wall, because it is built to fit your exact space with no gaps. Ready-made units are cheaper for small spaces, but they rarely look built-in."),
  ("Can you match my existing colors and furniture?","Yes. Walls can be painted or stained to match your floors, furniture and trim. Send a photo of the room and I will suggest options."),
  ("What do you need to give me a price?","The width and height of the wall, a few photos of the room and, if you have one, a photo of a wall you like. You can send everything through the estimate form on the media wall page or text it to (656) 231-1836."),
 ],
 body='''
<p class="post-lead">I build media walls and accent walls in Wesley Chapel and across Tampa Bay, and the first question is always the same: how much will it cost? The honest answer is that it depends, but not as much as you might think. Most projects fall into a few clear price ranges, and once you know which one you are in, the number stops being a mystery.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="short">The short answer</h2>
<p>An accent wall with a TV mounted on it and a mantel underneath starts from <b>$1,500</b>. A full media wall, where the whole TV wall is designed and built with shelves or cabinets and maybe a fireplace, is typically <b>$3,500 to $4,000</b>. Large custom projects, the kind that run floor to ceiling with built-ins on both sides, go from <b>$6,000 to $10,000 or more</b>. Those are starting points for typical projects, not fixed prices, because every wall is a little different.</p>
<p>For a sense of the market, national cost guides put ready-made built-in entertainment centers at <a href="https://www.fixr.com/costs/built-in-entertainment-center" target="_blank" rel="noopener">$5,000 to $15,000</a>, with the average around $9,000. A media wall made from panels and trim usually lands lower, because most of the work is framing, paneling and finishing rather than building furniture from scratch.</p>

[[fig white-shiplap-tv-wall-mounted-tv-mantel-linear-wesley-chapel.jpg | White shiplap TV wall with a mounted TV, mantel and linear fireplace in Wesley Chapel | A white shiplap TV wall with a mantel and a linear fireplace, one of the most requested looks.]]

<h2 id="types">Three kinds of projects</h2>
<p>The smallest job is the accent wall. One wall gets wood slats, paneling or shiplap, the TV is mounted level, and a mantel finishes the look. It reads as a designer touch, it is a simple build, and it is often done in a day or two. This is where the $1,500 starting price lives.</p>
<p>The next step up is the full media wall, which is what most people picture when they say they want a media wall. The whole TV wall is designed and built: floating shelves or lower cabinets, a mantel, and quite often an electric fireplace and some lighting. I frame it, finish it, and paint or stain it to match the room. This is the most popular option in the newer homes around Wesley Chapel, where the TV wall is usually the largest bare wall in the living room.</p>
<p>Then there are the large custom builds, with floor-to-ceiling walls, full built-ins on both sides of the TV, workspaces, detailed millwork and integrated lighting. They take more design time and more days on site, and the quality of the finishing shows most here.</p>

[[gal floor-to-ceiling-dark-wood-media-wall-tv-wesley-chapel.jpg|Floor-to-ceiling dark wood media wall with a TV ;; wood-panel-tv-wall-floating-shelves-mantel-linear-wesley-chapel.jpg|Wood panel TV wall with floating shelves, a mantel and a linear fireplace]]

<h2 id="factors">What changes the price</h2>
<p>The biggest factor is simply the size of the wall. More width and height means more material and more hours, and it moves the price more than any other choice. Right behind size comes the complexity of the design. A straight run of panels is much simpler than shelves at different depths, niches or corners, and floating shelves are lighter work than lower cabinets with doors and drawers.</p>
[[fig white-shiplap-media-wall-wood-mantel-soundbar-electric-wesley-chapel.jpg | White shiplap media wall with a wood mantel, soundbar and electric fireplace in Wesley Chapel | The same TV wall can be built plain or with a mantel, soundbar and fireplace, and each addition changes the price.]]
<p>The finish matters too, since painted boards, plywood, solid wood and stained wood are all priced differently. A fireplace feature adds framing, finishing and sometimes electrical work, and lighting adds materials and detail work. The condition of the wall also counts: a flat drywall wall is easy, while a block wall, an uneven surface or something that needs repairs first takes more time. If an old unit, mantel or TV mount has to come off before we start, that is extra work as well.</p>
<p>That is why I ask for the wall's width and height and a couple of photos. Those two numbers plus a picture explain most of the price.</p>

<h2 id="materials">Materials</h2>
<p>For painted walls I mostly use MDF and paint-grade boards, which are smooth, consistent and cost-effective, and they take white, black or any color well. Plywood makes a strong base for shelves and built-ins. If you want the look of real wood grain, like the dark stained wall below, solid wood or real wood veneer is the way to go, and it costs more. Vertical slat panels sit somewhere in the middle and can be painted or stained in dark, light or natural tones.</p>
<p>I choose the material together with you, based on the look you want and how the wall will be used. A clean white or black wall gives the best value with painted boards, and a rich stained wall is worth paying extra for real wood.</p>

[[fig dark-stained-wood-plank-tv-wall-mantel-electric-wesley-chapel.jpg | Dark stained wood plank TV wall with mantel and electric fireplace in Wesley Chapel | Solid wood planks with a dark stain, a mantel and an electric fireplace. Real wood costs more than painted boards, and it shows.]]

<h2 id="fireplace">Fireplace and lighting</h2>
<p>A fireplace gives the room a warm focal point, and it is one of the most requested upgrades. Most of the walls I build use an electric or linear electric fireplace. It is built into the wall and looks like a real feature, and it needs no chimney or gas line. It does need an outlet nearby, though. If there is none in the right spot, a licensed electrician has to add one. I do not do electrical wiring, but I plan the layout so the electrician knows exactly where the outlet must go, and I build around it. If you plan to hang the TV above a fireplace, always check the manufacturer's clearances, because heat can damage a TV.</p>
<p>Warm LED lighting under shelves or behind panels is a small addition that changes how the whole wall feels in the evening. Most LED strips plug into a standard outlet, so they do not need new wiring.</p>

<h2 id="florida">Florida things to know</h2>
<p>Florida air is humid, and unsealed MDF can swell, so I seal the edges and use good paint, and I choose moisture-friendly materials where it matters. Many homes here also have concrete block exterior walls. Mounting on block takes masonry anchors, and for a feature wall I often frame the wall out first so the panels have a flat, solid surface. Bright rooms with big windows are common too, so it is worth thinking about glare before deciding where the TV goes. In new communities like Epperson, Wiregrass Ranch and Meadow Pointe, a media wall is one of the most popular ways to personalize a house that came with plain white walls.</p>

<h2 id="budget">Keeping it on budget</h2>
<p>If the budget is tight, start with what changes the room the most: the wall finish, the TV and the mantel. Shelves, cabinets and lighting can be added in stages later. Painted boards instead of solid wood save real money wherever the wall will be painted anyway. Decide on the fireplace early, because adding it afterward is more work than building it in from the start. And plan the outlets and wiring before the wall is built, since changes after the fact cost the most. A reference photo of a wall you like also saves a lot of back and forth.</p>

<h2 id="quote">How to get an exact quote</h2>
<p>Send me the width and height of the wall, two or three photos of the room, a reference photo of a wall you like, and your TV size. You can do it with the estimate form on the <a href="/services/media-accent-walls/#estimate">media wall page</a> or text it to <a href="sms:+16562311836">(656) 231-1836</a>. I get back to you with a clear price and a timeline before any work starts, and the estimate is free. I build in Wesley Chapel and across Tampa Bay, including {areas}, Dade City and the neighborhoods around them.</p>
<p><a class="btn-cta" href="/services/media-accent-walls/#estimate">Get my price</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text photos</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='how-to-mount-a-tv-height-wall-types',
 title="How to Mount a TV: Height, Wall Types, Cables and Mistakes to Avoid (Florida Guide)",
 h1="How to mount a TV: <em>height, wall types and cables</em>",
 desc="How high to mount a TV, which mount to use, how to handle drywall, block, brick and tile walls, how to hide cables and the mistakes to avoid. A Florida-specific guide from a local handyman in Wesley Chapel.",
 lead="The right height, the right mount and the right anchors for your wall, with the Florida details most guides miss: block walls, lanais and bright rooms.",
 date='2026-11-15',
 hero='tv-mounted-drywall-wall-above-wood-media-console-wesley-chapel.jpg',
 hero_alt='TV mounted on a drywall wall above a wood media console in Wesley Chapel',
 service='tv-shelf-mounting',
 toc=[('height','How high to mount a TV'),('size','TV size and distance'),('mount','Which mount to use'),('walls','Your wall type'),('fireplace','Over a fireplace'),('cables','Hiding the cables'),('florida','Florida things to know'),('mistakes','Common mistakes'),('diy','DIY or hire someone'),('faq','FAQ')],
 faq=[
  ("How high should I mount my TV?","As a starting point, the center of the screen should be at about eye level when you are seated, which is roughly 40 to 42 inches from the floor for most living rooms. In a bedroom, where you often watch lying down, mount it a bit higher."),
  ("Can I mount a TV on a drywall wall without a stud?","For anything but a very small TV, no. The mount should go into studs or into solid blocking behind the drywall. If studs are not where you want the TV, blocking can be added inside the wall, or a mount that spreads across two studs can be used."),
  ("How do you mount a TV on a block or concrete wall?","With masonry anchors and a hammer drill, drilling into the solid block and not the hollow joints. Many Florida homes have block exterior walls, so this is common, and it needs the right anchors and care."),
  ("Can you hide the cables?","Yes. The tidy options are a paintable cord cover on the wall or, where the wall allows it, in-wall rated cables. A power outlet behind the TV is a licensed electrician's job, and I can plan the mounting around it."),
  ("Can I mount a TV above a fireplace?","Only if the fireplace gives off little heat and the manufacturer's clearance allows it. Always check the TV and fireplace manuals. A TV mounted too high above a fireplace is also uncomfortable to watch."),
  ("What size TV should I get for my room?","A common rule is to divide your viewing distance in inches by about 1.6 for a comfortable size. For example, sitting 8 feet (96 inches) away points to roughly a 60 inch TV."),
  ("Do you mount TVs on lanais and outdoors?","Yes, on the wall. Outdoor TVs should be outdoor-rated for heat, humidity and moisture, and the mount needs to be suitable for outdoor use. A covered lanai is the best location."),
 ],
 body='''
<p class="post-lead">Mounting a TV looks easy until you are standing in front of the wall with a drill and no idea whether the mount is going to hold. I mount TVs for homeowners in Wesley Chapel and across Tampa Bay every week, on drywall, block, brick, tile and lanai walls, so this is the guide I would give a friend: how high to hang it, which mount to buy, what to do about your wall, and how to deal with the cables.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="height">How high to mount a TV</h2>
<p>The rule that works for most living rooms is to put the <b>center of the screen at eye level when you are seated</b>. For most sofas that means about <b>40 to 42 inches from the floor to the center of the TV</b>. Measure to the center of the screen and not the top, because TVs have different frames. The easiest way to find the spot is to sit where you normally sit and have someone put a piece of painter's tape on the wall at your eye level. That tape is your center line.</p>
<p>Bedrooms are different, since you often watch lying down, so mount the TV higher there, around 50 inches to the center, or use a tilting mount. Leave a few inches between the bottom of the TV and any console below it. A TV that is mounted too high makes your neck do the work, and if you cannot avoid a high position, a tilting mount lets the screen face down toward you.</p>

[[fig tv-mounted-drywall-wall-above-wood-media-console-wesley-chapel.jpg | TV mounted on a drywall wall above a wood media console in Wesley Chapel | A TV at a comfortable height above a console, mounted into the studs of a drywall wall.]]

<h2 id="size">TV size and distance</h2>
<p>A simple way to pick the size is to divide your seating distance in inches by about 1.6. Sitting five or six feet away, a 43 to 50 inch TV is comfortable. From six to eight feet, think 55 to 65 inches. At eight to ten feet, 65 to 75 inches works, and above ten feet you can go to 75 inches and bigger. The viewing angle matters as well. If you sit far off to the side, many TVs look worse, and a swivel mount can turn the screen toward you.</p>

<h2 id="mount">Which mount to use</h2>
<p>A fixed mount is the slimmest and cheapest, and it keeps the TV flat against the wall, so it is right when the TV is at the correct height and you do not need to move it. A tilting mount lets the screen angle down, which helps when the TV sits a bit higher than ideal, for example over a console, or in a room with glare. A full-motion mount pulls the TV out, swivels it and tilts it, which is great for corners and open rooms, but it is heavier and needs a solid anchor, so I always mount those into studs or solid backing.</p>
<p>Before buying, check three things on the mount's box and on your TV's spec sheet: the mount supports your TV's weight, it fits the VESA pattern (the hole spacing on the back of the TV), and it is rated for your TV's size.</p>

<h2 id="walls">Your wall type</h2>
<p>Most interior walls are <b>drywall over wood studs</b>, and the mount has to go into the studs, usually spaced 16 inches apart, not just into the drywall. A stud finder tells you where they are. Drywall alone cannot hold a large TV, even with heavy-duty anchors. If the studs are not where you want the TV, there are two good answers: a wide mount plate that spans two studs, or blocking added inside the wall.</p>
<p><b>Concrete block</b> is very common in Florida, especially on exterior walls and in garages. It needs a hammer drill, masonry bits and masonry anchors set into the solid block, not the hollow joints, and once it is done right it is a very solid base. Brick and stone work the same way, with extra care about where the mortar joints fall. <b>Tile</b> means drilling through it without cracking it, with the right bit, a slow speed and a careful layout so the holes land in the middle of a tile, not on an edge. Older plaster and stucco walls are treated like masonry, depending on what is behind them.</p>

[[gal wall-mounted-display-case-mounted-large-tile-wall-wesley-chapel.jpg|Display case mounted on a large format tile wall ;; tv-mounted-level-lanai-wall-level-top-wesley-chapel.jpg|TV mounted level on a lanai wall]]

<h2 id="fireplace">Over a fireplace</h2>
<p>A TV over the fireplace is a popular look, but it is not always a good idea. The first question is heat. A wood-burning or gas fireplace can damage a TV, so always follow the manufacturer's clearances. An electric fireplace gives off much less heat, but check both manuals anyway. The second question is height, because a TV over a mantel often ends up too high for comfortable viewing. A tilting mount helps, and so does a custom <a href="/services/media-accent-walls/">media wall</a> that sets the TV lower and puts the fireplace beneath it.</p>
[[fig white-shiplap-tv-wall-mounted-tv-mantel-linear-wesley-chapel.jpg | Wall-mounted TV above a wood mantel and linear electric fireplace on a white shiplap wall | A TV over an electric fireplace, mounted above a mantel.]]

<h2 id="cables">Hiding the cables</h2>
<p>Dangling cables spoil a clean mount. The quickest tidy fix is a paintable cord cover, a slim channel that sticks to the wall and runs down to the console, painted to match. Where the wall has an open path, low-voltage cables such as HDMI can run inside the wall, as long as they are rated for in-wall use. Power is a different matter: cords must not be extended inside the wall, and an outlet behind the TV is a job for a licensed electrician. I do not do electrical wiring, but I plan the mounting around it. Not every wall allows a hidden run, for example when there is block behind the surface, and in that case the cord cover is the clean solution.</p>

<h2 id="florida">Florida things to know</h2>
<p>Block exterior walls are everywhere here, and they need masonry anchors, never drywall anchors. Bright rooms with big windows can wash out the picture, so a tilting or swivel mount helps you aim the screen away from the glare, and it is worth deciding the TV position before drilling. A TV outdoors, on a lanai or patio, has to be outdoor-rated for heat, humidity and moisture, with a mount that is suitable for outdoor use, and a covered lanai is the best place. In humid spots I use stainless or coated hardware, because ordinary hardware rusts.</p>

[[fig wall-mounted-tv-screened-lanai-florida-wesley-chapel.jpg | Wall-mounted TV on a screened lanai in Florida | A TV on a screened lanai wall. Outdoor spaces need outdoor-rated TVs and the right hardware.]]

<h2 id="mistakes">Common mistakes</h2>
<p>The most frequent mistake is mounting the TV too high, especially over a console or a fireplace. Close behind is missing the studs and relying on drywall alone, which can pull out of the wall. People also use the wrong anchor for the wall, such as drywall anchors in block, or buy a fixed mount where they need a tilt, or a mount rated below the TV's weight. Many forget to plan the cables and power until the end, which gives a messy result after all the work. And skipping the level check before the final tightening leaves a TV that is a degree off and looks wrong every day.</p>

<h2 id="diy">DIY or hire someone</h2>
<p>A small TV on a drywall wall, with studs where you want them, is a fair DIY job if you have a stud finder, a level and a second pair of hands. I would hire someone when the TV is large and heavy, the wall is block, brick or tile, you want the cables hidden, or you simply want it done once and done right. I mount TVs from 43 to 98 inches on drywall, block, brick, stone and lanai walls, in Wesley Chapel and around it, including {areas}, Dade City and nearby neighborhoods. See the <a href="/services/tv-shelf-mounting/">TV mounting page</a> or send me a photo of your wall for a free estimate.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the wall</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='accent-wall-ideas-slat-shiplap-panels-florida',
 title="Accent Wall Ideas: Slat, Shiplap and Panel Walls (Florida Guide)",
 h1="Accent wall ideas: <em>slats, shiplap and panels</em>",
 desc="How to choose an accent wall: wood slats, shiplap, picture-frame molding or board and batten. Colors, rooms, TV walls, humidity in Florida, what it costs to start and common mistakes, from a Wesley Chapel handyman.",
 lead="Slats, shiplap or panels? Which room, which color, and what holds up in Florida's humidity. A practical guide with real walls from Wesley Chapel homes.",
 date='2026-11-16',
 hero='dark-stained-wood-plank-tv-wall-mantel-electric-wesley-chapel.jpg',
 hero_alt='Dark stained wood plank accent wall behind a TV with mantel and electric fireplace in Wesley Chapel',
 service='media-accent-walls',
 toc=[('why','Why an accent wall works'),('types','Five popular styles'),('where','Which wall, which room'),('color','Colors and finishes'),('tv','Behind a TV'),('florida','Florida things to know'),('cost','What it costs'),('mistakes','Common mistakes'),('process','How the job goes'),('faq','FAQ')],
 faq=[
  ("What is the most popular accent wall style right now?","Vertical wood slats and white shiplap are the two I build most. Slats give a modern, warm look. Shiplap is clean and fits almost any home. Board and batten and picture-frame molding are popular in dining rooms and bedrooms."),
  ("How much does an accent wall cost?","Accent walls with a TV mount and a mantel start from $1,500. The final price depends on the wall size, the style and the finish. Send the wall width, height and a photo for an exact price."),
  ("Which wall should be the accent wall?","Usually the wall you see first when you walk into the room, or the wall behind the TV or the bed. Avoid walls with many doors and windows, because the pattern gets broken up."),
  ("Is it better to paint or stain a wood accent wall?","Stain shows the real wood grain and gives a rich, warm look. Paint gives a solid color and hides the grain. Stain looks best on solid wood or real wood veneer, and paint is the better value on MDF boards."),
  ("Will an accent wall work on a block wall?","Yes. On a concrete block wall the panels are fixed to a frame, which also makes the surface flat. It adds a little depth, so outlets and switches are moved forward with the wall."),
  ("How long does it take?","A simple accent wall is often one or two days. Walls with shelves, a fireplace or detailed finishing take longer. I give a timeline with the estimate."),
  ("Can you add lighting to an accent wall?","Yes. Plug-in LED strips behind shelves or along the panels work well. Any new wiring must be done by a licensed electrician, and I plan the wall around it."),
 ],
 body='''
<p class="post-lead">An accent wall is the fastest way to change how a room feels without touching the furniture. One wall gets texture, color or pattern, and suddenly the whole room looks designed. I build slat walls, shiplap walls and panel walls across Wesley Chapel and Tampa Bay, and people keep asking the same things: which style, which color, which wall, and what actually holds up in Florida.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="why">Why an accent wall works</h2>
<p>New homes in Wesley Chapel come with plain white walls and big open living rooms. A feature wall gives the eye a place to land and adds a texture that paint alone cannot, and the room looks finished. It also costs far less than redoing the whole room, and it is one of the few upgrades that changes the look of a house in a day or two.</p>

[[fig white-shiplap-tv-wall-mounted-tv-mantel-linear-wesley-chapel.jpg | White shiplap accent wall with a mounted TV, mantel and linear fireplace in Wesley Chapel | White shiplap behind the TV, with a mantel and a linear fireplace. A clean look that goes with almost any room.]]

<h2 id="types">Five popular styles</h2>
<p><b>Vertical wood slats</b> are narrow boards with small gaps between them, stained to show the wood or painted. They draw the eye upward, so ceilings feel taller, and they give that modern, warm look you see in newer homes. They are the most popular choice behind TVs and beds. <b>Shiplap</b> is the horizontal version, with a thin shadow line between boards. Painted white, it is bright and clean and goes with almost any style, which makes it a safe choice if you may change furniture or colors later.</p>
<p><b>Board and batten</b> is a flat panel with tall vertical strips on top. It is traditional and tidy, popular in dining rooms, entryways and bedrooms, and it looks best in a deeper color. <b>Picture-frame molding</b> is rectangles of trim painted one color, and it gives a classic, formal feel, especially in dining rooms and hallways. The fifth option is a <b>solid wood plank wall</b>, wide planks usually stained dark, which makes a strong statement behind a fireplace and a TV, like the wall at the top of this page.</p>

[[gal wood-panel-tv-wall-floating-shelves-mantel-linear-wesley-chapel.jpg|Wood panel accent wall with floating shelves, a mantel and a linear fireplace ;; floor-to-ceiling-dark-wood-media-wall-tv-wesley-chapel.jpg|Floor-to-ceiling dark wood accent wall behind a TV]]

<h2 id="where">Which wall, which room</h2>
<p>In the living room, it is almost always the wall behind the TV or the fireplace, because it is where everyone looks anyway. In a bedroom it is the wall behind the bed, and slats or board and batten look great there. In a dining room I like the wall opposite the entrance with picture-frame molding, in a home office the wall behind the desk that your video calls show, and in an entryway a short wall with a bench or hooks, since it is the first impression of the house. Whatever the room, choose a wall with few interruptions. A wall full of doors and windows breaks the pattern, and a plain wall shows it best.</p>

<h2 id="color">Colors and finishes</h2>
<p>White or a light color is bright and clean, ideal for smaller rooms and rooms with less light. Black or charcoal is dramatic and modern, and it makes a TV blend into the wall. A natural or light stain feels calm and warm with light floors, and a dark stain is rich and bold next to dark furniture. Muted green, navy and gray-blue are popular for bedrooms and dining rooms. The thing to keep in mind is your floors, your furniture and the light in the room. A dark wall in a dim room feels heavy, and a very light wall in a bright room can look washed out. Send me a photo of the room and I will suggest options.</p>

<h2 id="tv">Behind a TV</h2>
<p>This is the most common request, and a few things make it work. Plan the TV position first, at a comfortable eye level (the <a href="/guides/how-to-mount-a-tv-height-wall-types/">TV mounting guide</a> covers heights). Add a mantel or shelves under the TV so the wall looks finished and has a place for decor. Think about the cables before the wall goes up, because hidden runs are far easier at that stage. And if you want a fireplace feature or a full wall with shelves, the <a href="/guides/media-wall-cost-wesley-chapel/">media wall cost guide</a> walks through what that involves.</p>

[[fig white-shiplap-media-wall-wood-mantel-soundbar-electric-wesley-chapel.jpg | White shiplap media wall with wood mantel, soundbar and electric fireplace | Shiplap, a rustic wood mantel and an electric fireplace under the TV.]]

<h2 id="florida">Florida things to know</h2>
<p>Humidity is the big one. Unsealed MDF can swell in Florida air, so edges and cut ends need proper sealing and good paint, and I pay extra attention to walls near the lanai door. Many homes here have concrete block exterior walls, and a feature wall on block is framed out first, which gives a flat, solid base. A paneled wall also adds thickness, so outlets and switches have to be brought forward. Moving the wiring itself is a job for a licensed electrician. Finally, large windows and strong sun change how colors look through the day, so check your color in the morning and in the evening.</p>

<h2 id="cost">What it costs</h2>
<p>An accent wall with a TV mount and a mantel starts from <b>$1,500</b>. Larger walls, shelves, cabinets, a fireplace and lighting move the price up, and the <a href="/guides/media-wall-cost-wesley-chapel/">media wall cost guide</a> has the full breakdown. For an exact number, send me the wall width, height and a photo.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>The first is doing too many accent walls. One feature wall is a feature, and three are a clash. The second is choosing the color from a tiny sample, so try a larger sample on the wall and look at it at different times of day. People also forget about outlets and switches, which need to move forward and are easiest to plan before the panels go up, and they skip the TV plan, when the mount height and cables should be decided first. In Florida the costly one is using unsealed boards, which is what leads to swelling and peeling. And visible nails or rough corners make an expensive wall look cheap, because the finishing is what people notice.</p>

<h2 id="process">How the job goes</h2>
<p>You send photos, the wall size and the style you like, and I come back with a clear price and timeline before anything starts. Then I measure the wall and protect or move the furniture, build any framing that is needed, fix the panels or slats in place, and install the TV mount and mantel. The last part is the finish: filling, sanding, painting or staining, and cleanup. You can see more real walls on the <a href="/services/media-accent-walls/">Media &amp; Accent Walls</a> page and ask for an estimate with the form there. I build in Wesley Chapel and around it, including {areas}, Dade City and nearby neighborhoods.</p>
<p><a class="btn-cta" href="/services/media-accent-walls/#estimate">Get my price</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text photos</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='deck-repair-or-replace-florida',
 title="Deck Repair or Replace? What to Check Before You Decide (Florida Guide)",
 h1="Deck repair or replace: <em>what to check first</em>",
 desc="How to tell if your Florida deck or porch needs repair or replacement: soft boards, rotted posts, loose railings, ledger and stairs. A checklist, what is a handyman job, and when to call a licensed contractor.",
 lead="Soft boards, loose railings and rotted posts: what is a simple repair, what means replacement, and what a Florida deck needs that others do not.",
 date='2026-11-16',
 hero='porch-new-pressure-treated-deck-boards-posts-wesley-chapel.jpg',
 hero_alt='Porch with new pressure-treated deck boards and posts in Wesley Chapel',
 service='deck-repair',
 toc=[('why','Why Florida decks wear out'),('check','The 10-minute inspection'),('repair','What can be repaired'),('replace','When to replace'),('materials','Materials'),('permit','Permits and HOA'),('mistakes','Common mistakes'),('maintain','How to make it last'),('faq','FAQ')],
 faq=[
  ("How do I know if my deck needs repair or replacement?","If the problems are limited to a few boards, a loose railing or worn stairs, repair is usually enough. If the posts, joists or the connection to the house are soft or rotted, or the damage is widespread, the structure may need replacing and a licensed contractor should look at it."),
  ("How can I check for wood rot?","Push a screwdriver into the wood in several places, especially near the ground, at post bases, board ends and where the deck meets the house. If it sinks in easily or the wood crumbles, it is rotted."),
  ("Is a loose deck railing dangerous?","Yes. A railing must hold a person's weight. If it moves or wobbles, do not lean on it and get it fixed. Loose railings are common and often a simple repair."),
  ("Can you replace only some deck boards?","Yes. Damaged boards can be replaced one by one, and the new boards weather to match over time. If the framing underneath is damaged, that needs to be fixed at the same time."),
  ("Do I need a permit for deck repair?","Replacing boards and railings is usually not a permit job, but rules differ by location and by HOA. Rebuilding the structure or building a new deck usually requires a permit. Check with your county and your HOA."),
  ("What wood is best for a deck in Florida?","Pressure-treated lumber is the most common and cost-effective. Composite lasts longer with less maintenance but costs more at the start. Whatever you choose, use fasteners rated for outdoor use."),
  ("How long does deck repair take?","Many repairs are done in a day. Larger repairs with posts or stairs take longer. I give a timeline with the estimate."),
 ],
 body='''
<p class="post-lead">Florida is hard on wood. Sun, rain, humidity, termites and a long season of heat break down decks, porches, stairs and railings faster than in most states. I repair decks and porches around Wesley Chapel, and the question I hear most is whether something can be repaired or has to be replaced. This guide gives you a check you can do in ten minutes, and tells you plainly where a repair ends and a job for a licensed contractor begins.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="why">Why Florida decks wear out</h2>
<p>Moisture is the main enemy. Daily rain in summer and constant humidity keep wood damp, especially near the ground and at joints. The sun dries out and cracks boards and strips stain and paint, termites and other insects go for soft or damaged wood, and cheap screws and nails rust and lose their grip. Add hurricane season, when wind and water loosen railings and posts, and you can see why a deck that looked fine last year can feel different this year.</p>

[[fig porch-new-pressure-treated-deck-boards-posts-wesley-chapel.jpg | Porch with new pressure-treated deck boards and posts in Wesley Chapel | A porch after the boards and posts were replaced with new pressure-treated lumber.]]

<h2 id="check">The 10-minute inspection</h2>
<p>Grab a flat screwdriver, a flashlight and a level. Start with the boards and look for cracks, splits, soft spots, nails or screws popping up, and boards that bounce when you walk on them. Then do the screwdriver test: press the tip into the boards, the post bases, the stair stringers and the rim joists. Good wood resists, and rotted wood gives way or crumbles. Check the bottom of every post, where it meets the ground or the concrete, because that is where rot starts.</p>
<p>Push on the railings. They should not move at all, and the balusters, the spindles between the posts, should be tight with none missing. On the stairs, each tread should be solid and level and the stairs should not shake. Then look at where the deck attaches to the house, which should be solid with no gaps, rust or water stains. If you see rot there, stop and get a professional opinion. Finally, look at the joists and beams from underneath for rot, termite tubes, sagging and rusted hardware, and lay a level on the surface, because a slope or a sag is a sign of structural trouble.</p>

[[gal front-view-porch-new-deck-boards-railing-wesley-chapel.jpg|Front view of a porch with new deck boards and a new railing ;; porch-platform-new-railing-posts-balusters-wesley-chapel.jpg|Porch platform with new railing posts and balusters]]

<h2 id="repair">What can be repaired</h2>
<p>Most of the jobs I do on decks and porches are repairs: replacing individual damaged boards, replacing rotted stair treads, fixing wobbly stairs, and tightening, rebuilding or replacing railings and balusters. I also replace rotted trim, fascia and small sections of framing, swap rusted screws and hardware for the right ones, and finish with cleaning, sanding and staining or painting. The rule of thumb is that if the structure underneath is sound, repairs are usually the better value. The <a href="/services/deck-repair/">deck repair page</a> has more examples, and the <a href="/services/wood-rot-repair/">wood rot repair page</a> covers other damaged wood around the house.</p>

[[fig wood-deck-stairs-painted-treads-black-railings-wesley-chapel.jpg | Wood deck stairs with painted treads and black railings in Wesley Chapel | Stairs with painted treads and black railings after the repair.]]

<h2 id="replace">When to replace</h2>
<p>Replacement is the right call when the posts, beams or joists are soft or rotted and it is not just a single board, when the deck sags, slopes or bounces noticeably, or when the connection to the house is damaged. It is also the better choice when the rot or termite damage is so widespread that you would be replacing most of the deck anyway, or when the deck is old and the repairs cost more each year.</p>
[[fig deck-repair-wesley-chapel.jpg | Before and after of a porch deck railing replaced in Wesley Chapel | Before and after: a worn-out porch railing replaced with new posts and balusters.]]
<p>I am a handyman, not a licensed general contractor. Structural rebuilds, new decks and anything that needs a permit or an engineer's opinion should go to a licensed contractor. I will tell you honestly when that is the case, and what I can do in the meantime to keep the deck safe. Until then, keep people off a deck with soft posts, a sagging frame or a damaged connection to the house, do not lean on a loose railing, and fix wobbly stairs quickly, because falls happen there.</p>

<h2 id="materials">Materials</h2>
<p>Pressure-treated lumber is the most common choice and the most cost-effective, though it needs sealing or staining and can crack and warp over time. Cedar and other woods look natural but cost more and need more upkeep. Composite boards last longer with little maintenance, but they cost more at the start and get hot in the Florida sun. Whichever board you pick, use screws and hardware rated for outdoor and treated-wood use, because that is what prevents rust streaks and loose boards.</p>

<h2 id="permit">Permits and HOA</h2>
<p>Replacing boards, railings and trim is usually not a permit job, but rules vary by county and city, and new decks and structural rebuilds normally need a permit. If you live in an HOA community, check the rules on colors, materials and changes to the outside of your home before you start. When in doubt, call your county building department and your HOA.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>The worst one is painting over rot. It hides the problem for a few months and makes it worse. Replacing boards on a damaged frame is the same kind of mistake, because new boards will not hold on rotted joists. Indoor screws and nails rust and fail outside, a loose railing is the part that protects people and should never be ignored, and waiting is expensive, since small repairs cost far less than rebuilding after a year of water damage.</p>

<h2 id="maintain">How to make it last</h2>
<p>Clean the deck once or twice a year and clear the leaves and debris out of the gaps. Re-seal or re-stain on schedule, which in Florida sun is more often than the can says. Keep plants, soil and mulch away from the wood, check the posts and stairs after storms, and fix loose hardware early. If you want me to look at yours, send photos of the deck, the damage and the stairs, and I will give you a clear price before any work starts. I repair decks, porches and railings in Wesley Chapel and around it, including {areas}, Dade City and nearby neighborhoods.</p>
[[fig front-porch-steps-teal-painted-wood-railings-wesley-chapel.jpg | Front porch steps with teal painted wood railings in Wesley Chapel | Painted railings and steps hold up longer when they are re-sealed on schedule.]]
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text photos of the deck</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='paint-or-replace-kitchen-cabinets',
 title="Paint or Replace Kitchen Cabinets? How to Decide (Florida Guide)",
 h1="Paint or replace kitchen cabinets: <em>how to decide</em>",
 desc="Should you paint your kitchen cabinets or replace them? When painting is enough, when replacement is better, how the process works, how long it takes, and what to check, from a Wesley Chapel handyman.",
 lead="When a fresh coat of paint transforms a kitchen, and when new cabinets are the better choice. The decision, the painting process, and Florida humidity.",
 date='2026-11-16',
 hero='white-shaker-cabinets-granite-countertop-subway-tile-backsplash-wesley-chapel.jpg',
 hero_alt='White shaker kitchen cabinets with granite countertop and subway tile backsplash in Wesley Chapel',
 service='cabinet-painting-renovation',
 toc=[('short','The short answer'),('paint','When painting is enough'),('replace','When to replace'),('process','How cabinet painting is done'),('colors','Colors and hardware'),('time','How long it takes'),('florida','Florida things to know'),('mistakes','Common mistakes'),('faq','FAQ')],
 faq=[
  ("Is it worth painting kitchen cabinets?","If the boxes are solid and the layout works for you, yes. Painting changes the whole look of a kitchen for a fraction of the cost and time of new cabinets."),
  ("How long does a painted cabinet finish last?","A properly prepped and well-applied finish with good products lasts for years. Prep is what decides it: cleaning, sanding, primer and the right paint."),
  ("Can any cabinet be painted?","Most wood and MDF cabinets can. Cabinets with water damage, swollen boards, or peeling laminate or thermofoil need a closer look and sometimes repair first."),
  ("Should I paint or replace the doors only?","If the boxes are in good shape and you want a new style, new doors and drawer fronts on the existing boxes can be a good middle option, painted or stained to match."),
  ("How long is the kitchen out of use?","Painting usually means several days to a week or more, depending on the size of the kitchen and the drying time between coats. I give a schedule in the estimate so you can plan."),
  ("Do you also install new kitchens?","Yes. I install new kitchens, including cabinets, and handle the finishing. Plumbing, electrical and gas connections go to licensed trades."),
  ("What do you need for an estimate?","Photos of the kitchen from a few angles, the number of doors and drawers if you know it, and what you want: a color, a style, or a new look. You can text them to (656) 231-1836."),
 ],
 body='''
<p class="post-lead">The kitchen is the room people most want to change, and the cabinets are the biggest part of it. New cabinets can transform the space, but they are also the biggest expense and the longest disruption. Painting the cabinets you already have can give a very similar result for far less. I paint and renovate kitchen cabinets around Wesley Chapel, and this is how I help people decide.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="short">The short answer</h2>
<p><b>Paint</b> if the cabinet boxes are solid, the layout works, and the real problem is the color and the dated look. <b>Replace</b> if the boxes are damaged or swollen, the layout does not work for you, or you are redoing the whole kitchen anyway. There is also a <b>middle option</b>: new doors and drawer fronts on the existing boxes, which fits when the boxes are good but you want a different style.</p>

[[fig white-kitchen-cabinets-granite-counters-island-wesley-chapel.jpg | White kitchen cabinets with granite counters and an island in a Wesley Chapel home | White cabinets, granite counters and an island. Fresh paint on solid boxes does most of this transformation.]]

<h2 id="paint">When painting is enough</h2>
<p>Painting is the right answer when the boxes are solid, with no swelling, soft spots or broken parts, and the layout works for you, so you do not need more storage or a different arrangement. It also fits when you like the door style, say shaker, but not the color or the worn finish, when the budget or timeline does not allow a full remodel, or when you plan to sell or refresh the home and want the biggest visual change for the money. Many builder-grade kitchens in Wesley Chapel have solid wood or MDF cabinets in oak, honey or dark tones, and white, soft gray, navy or green paint takes them from dated to current.</p>

<h2 id="replace">When to replace</h2>
<p>Replace when the boxes are swollen, warped or crumbling, which often happens from water damage near the sink or the dishwasher, or when the layout simply does not work, with too little storage, poor use of corners or the wrong sizes. It also makes sense if you are changing the counters, the appliances or the room layout at the same time, or if the cabinets are laminate or thermofoil that is peeling and cannot be painted well. If you are replacing the whole kitchen, my <a href="/services/new-kitchen-installation/">new kitchen installation</a> page shows what that looks like.</p>

[[gal new-kitchen-installed-by-andrew-handyman-services-wesley-chapel.jpg|New kitchen installed by Andrew Handyman Services in Wesley Chapel ;; kitchen-cabinet-renovation-wesley-chapel.jpg|Kitchen cabinet renovation in Wesley Chapel]]

<p>The middle option, new doors and drawer fronts on the existing boxes, changes the style and is usually quicker and cheaper than all-new cabinets. It works well when the boxes are in good condition, and the new doors can bring a modern look and soft-close hardware at the same time.</p>

<h2 id="process">How cabinet painting is done</h2>
<p>The prep decides how long the paint lasts, so that is where the time goes. The doors, drawers and hardware come off and get labeled. Everything is deeply cleaned, because cooking grease is invisible and paint will not stick to it. Then I repair dents, holes and damaged edges, fill the old hardware holes if the hardware changes, and sand the surfaces so the paint has something to grip. A primer that suits the surface goes on next, which matters most on glossy finishes and on dark wood that bleeds tannins. After that come two or more thin coats of cabinet-grade paint with proper drying time in between, and finally the doors and drawers go back on, the hinges are adjusted, and any new hardware is installed. The floors, counters and appliances are covered the whole time.</p>

<h2 id="colors">Colors and hardware</h2>
<p>White and off-white are timeless and make a kitchen look bigger. Gray and greige are soft and modern and easy to match with counters. Navy, green and black are bolder choices that often go on an island or on the lower cabinets, with white uppers, and a two-tone kitchen gives it depth. New handles and pulls make a big difference too. Pick the hardware finish, whether black, brass or nickel, before you choose the paint, so they work together, and look at the color next to your counters, backsplash and floor. Send me a photo and I will suggest options.</p>

<h2 id="time">How long it takes</h2>
<p>A typical cabinet painting job takes several days to a bit over a week, depending on the number of doors and drawers and the drying time between coats. We agree on the method and the schedule in advance so you know when the kitchen is back in use. Installing new cabinets takes longer, because it depends on the delivery of the cabinets.</p>

<h2 id="florida">Florida things to know</h2>
<p>High humidity slows drying and can affect adhesion, so ventilation, the right products and enough drying time before the doors go back on all matter. Before painting I always check under the sink and around the dishwasher, because swollen boxes need repair or replacement first, and the grease near the stove has to come off completely. Cabinets next to a bright window fade in the sun, so a quality finish helps there too.</p>

<h2 id="mistakes">Common mistakes</h2>
<p>Skipping the cleaning and sanding is the number one reason paint peels. Painting over water damage is the second, because the damage keeps spreading under the paint. Wall paint is not a substitute for a durable cabinet finish, hanging the doors back before the paint has cured causes sticking and marks, and choosing a color without looking at the counters, backsplash and floor leads to a kitchen where nothing matches.</p>
<p>If you are not sure whether to paint or replace, send me photos of the kitchen and I will give you an honest opinion along with a free estimate. I work in Wesley Chapel and around it, including {areas}, Dade City and nearby neighborhoods, and you can see more on the <a href="/services/cabinet-painting-renovation/">cabinet painting and renovation page</a>.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text photos of the kitchen</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

# ---------------------------------------------------------------------------------------------
ARTICLES.append(dict(
 slug='attic-ladder-installation-florida',
 title="Attic Ladder Installation: Sizes, Trusses, Steps and Safety (Florida Guide)",
 h1="Attic ladder installation: <em>what to know before you cut</em>",
 desc="How a folding attic ladder is installed: measuring ceiling height and clearance, the rough opening, Florida trusses, the main steps, trimming the legs and safety. When it is a DIY job and when to call a pro. Wesley Chapel handyman guide.",
 lead="Ceiling height, the opening, trusses and the order of the work. What a folding attic ladder really needs, and where a handyman job ends and a call to an engineer begins.",
 date='2026-11-18',
 hero='blog/attic-ladder-clearance-diagram.svg',
 hero_alt='Diagram of the ceiling height and floor space a folding attic ladder needs',
 service='drywall-repair',
 toc=[('need','Do you need one'),('measure','Measure before you buy'),('opening','The rough opening'),('trusses','Florida trusses'),('steps','How the installation goes'),('legs','Trimming the legs'),('safety','Safety'),('hire','DIY or hire a pro'),('faq','FAQ')],
 faq=[
  ("How much ceiling height does a folding attic ladder need?","Most aluminum folding ladders fit ceilings from about 7'8\" to 10'3\", and the legs are trimmed to your exact height. Check the range printed for your model before you buy."),
  ("How big is the opening for an attic ladder?","A common size is 22.5 by 54 inches, which fits between joists that are 24 inches apart. Some models use a wider opening, such as 25.5 by 54 inches. Always use the size from your ladder's manual."),
  ("Can I put an attic ladder in a ceiling with trusses?","Many Florida homes have roof trusses. The bottom chord of a truss must not be cut without an engineer's approval. If your opening fits between trusses without cutting anything, it can work. If framing has to be cut, call a licensed contractor or an engineer first."),
  ("Do I need two people to install an attic ladder?","Yes. One person works from below and one from the attic, and the ladder is heavy and awkward to lift into the opening. Do not try it alone."),
  ("Why do the legs have to be trimmed?","Folding ladders come longer than most ceilings. The legs are cut to your ceiling height so the ladder sits flat on the floor and the sections close tight at the joints. A gap at a joint means the ladder is not safe to use."),
  ("How long does the job take?","With a clear attic and a ready opening, usually a few hours. Making a new opening, framing and finishing the trim takes longer."),
  ("Do you install attic ladders?","I install folding attic ladders in existing openings and help with the finishing work around them. If the job needs cutting trusses or structural changes, I will tell you and send you to a licensed contractor."),
 ],
 body='''
<p class="post-lead">A folding attic ladder turns a hard-to-reach attic into usable storage, and it is a job people often try on their own. It can go well, but it is easy to get wrong: a ladder that is not fastened into the framing, or legs trimmed to the wrong length, is a fall waiting to happen. This guide explains how the installation works, what to measure first, the Florida detail that catches many people, and when to hand the job to someone else.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="need">Do you need one</h2>
<p>If you store things in the attic, or need to get to the A/C air handler, the water heater, wiring or insulation, a proper ladder is far safer than a stepladder balanced next to a shelf of boxes. If you only go up once a year, a stepladder and a small access hatch may be enough, but anyone who uses the attic regularly will be glad to have a real ladder.</p>

<h2 id="measure">Measure before you buy</h2>
<p>Three numbers decide whether a ladder fits your house. The first is the ceiling height next to the opening, measured from the floor. Most aluminum folding ladders cover about 7'8" to 10'3", and the legs are trimmed to fit. The second is the clear floor space from the opening to the foot of the ladder, about 67" for a common size, with no door swing or wall in the way. The third is the space the sections need while they unfold, around 74". Your model's manual gives its exact numbers.</p>
[[fig blog/attic-ladder-clearance-diagram.svg | Diagram of the ceiling height and floor space a folding attic ladder needs | The room a typical folding ladder needs. Your model's numbers are in its manual.]]
<p>Think about the attic side too. The space above the opening needs to be clear, with room to step off, and the ladder should not land where it blocks a hallway or a door.</p>

<h2 id="opening">The rough opening</h2>
<p>The opening is the framed hole in the ceiling. A common size is <b>22.5" by 54"</b>, which fits between joists spaced 24" apart, so nothing has to be cut. Some models are a little wider. It runs along the joists, with a header closing each end, and it has to be square: the two diagonals should match within 1/8", or the ladder will bind and the lid will not close properly.</p>
[[fig blog/attic-ladder-rough-opening-diagram.svg | Top view of an attic ladder rough opening between two ceiling joists with headers at each end and equal diagonals | The opening seen from above: between two joists, with a header at each end.]]

<h2 id="trusses">Florida trusses</h2>
<p>Most newer Florida homes, including the ones in Wesley Chapel, are built with roof trusses and not with separate ceiling joists. The bottom chord of a truss is part of the structure holding the roof together, and <b>it must not be cut</b> without an engineer's approval. If the opening fits between two trusses without cutting anything, the ladder can usually go there. If the only way is to cut a chord, stop, because that is a job for a licensed contractor and an engineer and not for a handyman. The same goes for old-style joists: if one has to be removed, it needs temporary support, doubled headers and a proper structural fix first, never a casual cut. When I look at an attic ladder job, finding out what is above the ceiling is the first thing I do.</p>
[[fig blog/attic-roof-truss-bottom-chord-diagram.svg | Diagram of a roof truss showing the bottom chord that must not be cut for an attic ladder opening | A simplified truss. The bottom chord is also your ceiling framing.]]

<h2 id="steps">How the installation goes</h2>
<p>These are the main stages. Follow your own model's manual for the exact order, hole sizes and hardware, because they differ. The work always needs two people, one below and one in the attic, since the ladder is heavy and awkward to lift into the opening, and the person in the attic cannot come down until the ladder is fastened, so the tools and a flashlight go up first.</p>
<p>It starts on the floor, where the ladder gets its bushings and metal straps, and the lid and sections stay closed and tied, because the lid is under spring tension. Boards screwed into the joists form temporary supports, and the ladder is lifted into the opening and set on them with the hinge side tight against the header and centered. Shims go in on both sides, and now the diagonals are measured and the lid is checked to sit in the frame without catching. Then the frame is fastened with the lag screws supplied with the ladder, never with drywall or deck screws, into the framing as the manual shows. After that the temporary supports come off, the lid is tested several times with the pull cord in place, and the metal straps are cut. Only then is the ladder unfolded and the legs trimmed. The finish is cutting the extra shims, adding casing around the opening and tightening the hardware after the first few days of use.</p>

<h2 id="legs">Trimming the legs</h2>
<p>This is the step people worry about, with good reason. The ladder is made longer than most ceilings need, and the legs are cut to fit your height. Your manual has a chart that matches your ceiling height to where to cut the side rails and whether the adjustable feet need trimming. Measure the ceiling height at the opening, write it down, and read the chart twice before cutting. Cut one side rail, compare it with the other, then cut the second the same, and take off the burrs. The adjustable feet go on so that the whole rubber heel sits flat on the floor. Then check the joints: the sections must close tightly, and both feet must touch the floor. A gap at a joint, whether the ladder is too short or too long, makes it unsafe, and it has to be fixed before anyone climbs.</p>

<h2 id="safety">Safety</h2>
<p>Do not open the lid or cut the straps on the sections until the manual says so, because the spring tension is strong. Do not climb the ladder until every lag screw is in and the legs are trimmed. Do not over-tighten the hardware either, since an aluminum frame can bend and then the lid will not close. Keep the lid free of anything resting on it and the floor below clear, check the hardware again after the first few days, and keep to the load rating printed on the ladder. A little silicone spray on the hinges and arms now and then keeps it working smoothly.</p>

<h2 id="hire">DIY or hire a pro</h2>
<p>Installing a ladder into an existing, correctly framed opening is a reasonable job for two handy people who read the manual carefully. I would call someone when you want it done quickly and cleanly, when the ceiling is high, when the attic access is awkward, or when you are not sure what is above the ceiling. I install folding attic ladders and do the finishing work around them. I do not cut trusses or make structural changes, and if the job needs that I will tell you honestly and point you to a licensed contractor. I work in Wesley Chapel and around it, including {areas}, Dade City and nearby neighborhoods.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the ceiling</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

ARTICLES.append(dict(
 slug='rotted-window-sill-siding-trim-repair-tampa-bay',
 title="Rotted Window Sill, Siding and Trim: Repair or Replace? (Tampa Bay Guide)",
 h1="Rotted window sill, siding and trim: <em>repair or replace</em>",
 desc="How to tell soft, rotted wood from termite damage, what can be repaired with epoxy or a patch, what has to be replaced, and what stops it from coming back. A Wesley Chapel handyman guide for Tampa Bay homes.",
 lead="Soft window sills, bubbling siding and crumbling trim: how to check how far the rot goes, what a handyman can repair, and when a licensed contractor or pest company has to be called.",
 date='2026-11-23',
 hero='porch-platform-new-railing-posts-balusters-wesley-chapel.jpg',
 hero_alt='Porch platform with new railing posts and balusters replacing rotted wood in Wesley Chapel',
 service='wood-rot-repair',
 toc=[('why','Why wood rots so fast here'),('test','How to check it'),('termites','Rot or termites'),('sill','Window sills'),('siding','Siding and trim'),('repair','Repair or replace'),('stop','What stops it coming back'),('limits','What I do and what I do not'),('faq','FAQ')],
 faq=[
  ("How do I know if a window sill is rotted?","Press a screwdriver or a key into the sill, especially at the corners and under the window. Sound wood pushes back. Rotted wood is soft, crumbles or sinks in, and the paint above it often bubbles or peels."),
  ("Can a rotted window sill be repaired without replacing it?","If the rot is shallow and the wood around it is still solid, the soft part can be cut out and rebuilt with wood hardener and exterior filler, then sealed and painted. If the rot runs through the sill or into the window frame, the piece needs to be replaced."),
  ("What is the difference between wood rot and termite damage?","Rot comes from moisture and the wood feels soft and spongy, often with dark staining. Termites leave tunnels, mud tubes or fine sawdust, and the wood can sound hollow. Termites need a licensed pest control company, and I will tell you if I see signs."),
  ("Can you repair rotted siding?","I replace damaged boards and sections of siding and trim and repair small areas, then seal and paint them. If water has reached the framing or the wall behind the siding, that has to be dealt with first, and large siding jobs may need a licensed contractor."),
  ("Why does wood keep rotting in the same spot?","Almost always because water keeps getting there: a missing caulk line, a sprinkler hitting the wall, a gutter that overflows, or bare end grain. Fix the water source or the repair will fail too."),
  ("Is it worth repairing, or should I replace everything?","If the damage is limited to a sill, a few boards or a section of trim, repair or partial replacement costs far less than replacing everything. If the rot is widespread or has reached the structure, replacement is the honest answer."),
  ("Do you work in Tampa, Lutz and Land O' Lakes?","Yes. I am based in Wesley Chapel and cover the northern Tampa Bay area, including Tampa, New Tampa, Carrollwood, Lutz, Odessa, Land O' Lakes and Zephyrhills. Send photos for a free estimate."),
 ],
 body='''
<p class="post-lead">Soft wood around a window is one of the most common things I am called for in Tampa Bay homes. A sill that crumbles under a thumb, siding that bubbles at the bottom, trim that has gone dark and spongy: all of it is usually water, and all of it gets worse the longer it waits. This guide shows how to check how far the damage goes, what can be repaired, what has to be replaced, and how to make sure the new wood does not rot the same way.</p>
<p>Need it fixed? See my <a href="/services/siding-repair/">rotten siding repair</a> and <a href="/services/wood-rot-repair/">wood rot repair</a> pages, including rotted window sill repair in Tampa and across Tampa Bay.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="why">Why wood rots so fast here</h2>
<p>Wood rots when it stays wet, and Florida keeps it wet. Summer rain arrives almost every afternoon, humidity stays high for months, and the sun that dries a surface also cracks the paint and opens the gaps where water gets in. Window sills, the bottom of siding, door and window trim and fascia boards are the first to go, because water sits on them or runs down behind them. A small failure, such as a dried-out caulk line or a bare cut end, lets moisture into the wood, and from there the damage spreads quietly under the paint.</p>

[[fig old-weathered-wood-fence-before-replacement-wesley-chapel.jpg | Old weathered wood fence boards before replacement in Wesley Chapel | Weathered wood that has been wet and dry for years, before it was replaced. Florida sun and rain do this to every exposed board.]]

<h2 id="test">How to check it</h2>
<p>You do not need tools to find out how far it goes. Take a flat screwdriver and press the tip into the wood in several places, at the corners of the window, under the sill, at the bottom of the siding and at the ends of the trim boards. Good wood pushes back and leaves a small dent. Rotted wood gives way, crumbles or lets the screwdriver sink in, and you can often feel the soft area spreading further than the paint shows. Look for paint that bubbles, peels or cracks, dark stains, caulk that has pulled away, and gaps where the wall meets the window. Then check from the inside: stains or soft drywall under the window mean the water has already gone past the outside surface.</p>

<h2 id="termites">Rot or termites</h2>
<p>The two look alike from a distance, and the repair is different. Rot is a moisture problem: the wood is soft and spongy, and it is usually dark or stained. Termite damage often leaves thin tunnels or mud tubes, small piles of fine sawdust or tiny wings near a window, and the wood can sound hollow when you tap it. Rot repair is my job. Termite treatment is not, and it needs a licensed pest control company. If I see signs of termites while I am working, I stop, tell you and show you what I found, because new wood on top of an active infestation is wasted money.</p>

<h2 id="sill">Window sills</h2>
<p>The sill is the shelf at the bottom of a window, and it takes more water than any other part of the opening. When the rot is shallow, I cut out the soft wood, treat what is left with a wood hardener, rebuild the shape with exterior-grade filler, sand it, prime it and paint it, and finish by sealing every joint so water cannot get back in. When the rot goes all the way through, or has reached the window frame, filler is only a patch. In that case the sill is replaced with new wood cut to fit, set so that it slopes slightly away from the window, and sealed on all sides. I look at the lower corners of the frame at the same time, since that is where the damage usually continues.</p>

[[fig deck-repair-wesley-chapel.jpg | Before and after of a rotted porch railing replaced in Wesley Chapel | Before and after: rotted boards and posts replaced with new wood instead of being painted over.]]

<h2 id="siding">Siding and trim</h2>
<p>Siding and trim fail from the bottom up, because that is where splashing rain and sprinkler water land. A single damaged board can be cut out and replaced with a new one that is primed on every side, including the cut ends, which is where moisture enters first. Fascia, door casings and corner boards are handled the same way. Vinyl siding and trim do not rot, but they crack and come loose, and the wall behind them can still get wet, so a damaged piece is worth fixing before water gets behind it. If I open a wall and find that the sheathing or framing behind the siding is soft, the job changes, and I tell you before going further.</p>

<h2 id="repair">Repair or replace</h2>
<p>The honest rule is simple. Repair when the damage is shallow and the wood around it is solid, and replace when the rot runs through the piece, spreads along the board, or keeps coming back in the same place. Epoxy and filler are good for a small area, but they are not a cure for a board that is soft all the way along. Replacing a single sill or a few boards costs far less than a full replacement, so a partial replacement is often the sensible middle. The one thing I do not do is paint over soft wood. It hides the problem for a season and lets the rot continue underneath.</p>

<h2 id="stop">What stops it coming back</h2>
<p>New wood rots just like the old wood when the cause is still there, so the cause matters more than the repair. I check where the water is coming from: caulk that has dried and split, a gutter that overflows onto the wall, a sprinkler head that sprays the siding, soil or mulch piled against the wood, or cut ends that were never sealed. Then I fix those, prime every surface of the new wood including the back and the ends, caulk the joints with an exterior sealant, and paint with an exterior paint. Inspecting caulk lines once a year and repainting on schedule is cheap compared with replacing a sill.</p>

[[fig front-porch-steps-teal-painted-wood-railings-wesley-chapel.jpg | Front porch steps with teal painted wood railings in Wesley Chapel | Painted and sealed wood lasts far longer in Florida weather than bare or neglected wood.]]

<h2 id="limits">What I do and what I do not</h2>
<p>I am a handyman, not a licensed general contractor. I repair and replace rotted trim, sills, fascia, door and window casings, porch posts and railings, and damaged sections of siding, and I paint them so the repair is protected. Structural work, such as rotted framing, a damaged wall behind the siding, or a large siding replacement, belongs to a licensed contractor, and termite treatment belongs to a licensed pest control company. I will tell you honestly which of these your house needs, and I will not take a job I should not do.</p>

<p>If you are not sure how bad it is, send me photos. Take one close-up of the soft spot, one from a few feet back that shows the whole window or wall, and one from the inside if there are stains. I will tell you what I see and give you a free estimate. I work in Wesley Chapel and the northern Tampa Bay area, including Tampa, New Tampa, Carrollwood, Lutz, Odessa, Land O' Lakes and Zephyrhills.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text photos of the damage</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

GFORM = r'''<section class="form2-band" id="callback" style="border-radius:18px;margin-top:2rem">
  <div class="form2-inner">
    <div><h2 class="form2-title">Want a free estimate?</h2><p class="form2-sub">Leave your number and I'll call you back.</p></div>
    <div class="form2-box" id="form2Box">
      <div class="form2-row"><input class="f-input" type="tel" id="fphone2" placeholder="(813) 000-0000" autocomplete="tel" inputmode="tel" aria-label="Your phone number"><button class="btn-send" onclick="submitForm('fphone2',this,'form2Box')">📞 Call Me Back</button></div>
      <div class="f-quick"><a class="f-q f-q-text" href="sms:+16562311836">💬 Text me</a><a class="f-q f-q-call" href="tel:+16562311836">📞 Call me</a></div>
    </div>
  </div>
</section>
<script>
(function(){var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js';s.onload=function(){emailjs.init({publicKey:"AWfp-WF5xgbFiPQ3a"})};document.head.appendChild(s)})();
function submitForm(inputId,btn,boxId){var el=document.getElementById(inputId),phone=el.value.trim();
if(phone.replace(/\D/g,'').length<10){el.style.borderColor='#ef4444';setTimeout(function(){el.style.borderColor=''},2500);return}
var label=btn.innerHTML;btn.innerHTML='⏳ Sending...';btn.disabled=true;
emailjs.send('service_984008h','template_5dybn6g',{from_name:'Callback request',phone:phone,message:'Customer left only a phone number via the website form. Please call back.',reply_to:phone})
.then(function(){document.getElementById(boxId).innerHTML='<div class="form2-ok">✓ Got it! Andrew will call you back shortly.</div>'})
.catch(function(){btn.innerHTML=label;btn.disabled=false;alert('Something went wrong. Please call us directly at (656) 231-1836')})}
</script>
'''

ARTICLES.append(dict(
 slug='handyman-hourly-rate-vs-flat-rate',
 title="What's a Handyman's Hourly Rate? Why Most Quote a Flat Price Instead",
 h1="So, what's your <em>hourly rate?</em>",
 desc="Why a handyman charges more than $30 to $50 an hour, what an independent contractor pays for before he reaches your door, and why a flat rate is fairer for the client than paying by the hour.",
 lead="Almost every client asks about my hourly rate before booking a small repair, and almost every client already has a number in mind. Here is why that number does not work for an independent handyman, and why I quote a flat price instead.",
 date='2026-12-12',
 hero='andrew-handyman-thumbs-up-workshop-wesley-chapel.jpg',
 hero_alt='Andrew, handyman in Wesley Chapel, FL, giving a thumbs up in his workshop',
 hero_style='max-width:420px;max-height:none;margin:0 auto;object-fit:contain',
 service='tv-shelf-mounting',
 toc=[('rate','The rate people expect'),('behind','What is behind two screws'),('flat','Why I do not quote by the hour'),('fair','Why flat is fairer'),('hard','When hourly makes sense'),('ask','What do you think')],
 faq=[("What is a handyman's hourly rate in Wesley Chapel?","I rarely quote by the hour. For standard jobs like mounting a TV, hanging a shelf, replacing a faucet or assembling a dresser, I give one flat price for the whole job after you tell me what needs to be done. Text a photo to (656) 231-1836 and I will give you a clear number."),
      ("Why does a handyman cost more than $30 to $50 an hour?","That range is what an employee earns when a company supplies the tools, the truck, the insurance and the customers. An independent handyman pays for advertising, driving, vehicle costs, tools, liability insurance and his own taxes, and he still has to make a profit to stay in business."),
      ("Is a flat rate better than paying by the hour?","For standard jobs, yes. You know the final price before work starts, you do not have to watch the clock, and the handyman is not paid less for finishing the job quickly and well."),
      ("When is an hourly rate or an inspection first the better choice?","When nobody can know what is behind the surface, for example old tile, a wall with a hidden leak or rot that may spread. In those cases we agree on an hourly rate or I give a quote after an inspection."),
      ("How do I get a flat price for my job?","Tell me what needs to be done, send a photo or a short description by text or through the estimate form, and I will come back with one price. Estimates are free.")],
 body=r"""
<p class="post-lead">"So, what's your hourly rate?" I hear this from almost every client who wants to book a small repair: hang a shelf, swap a faucet, assemble a dresser. And almost every time, the person already has a number in mind.</p>
<div class="post-toc" role="navigation" aria-label="In this article"><b>In this article</b>{toc}</div>

<h2 id="rate">The rate people expect</h2>
<p>The number is usually somewhere around $30 to $50 an hour, about what a maintenance guy at an apartment complex or a warehouse worker makes. When I quote something different, there is a pause on the line, and then comes the familiar reaction: "A hundred bucks an hour? To put in two screws?"</p>
<p>I understand where that surprise comes from. But $30 to $50 an hour is a rate only an employee can afford to work for. He shows up for his shift, the company hands him the tools, the work truck and the insurance, and the company finds the jobs. He just works his hours, and the employer pays for everything else.</p>
<p>An independent contractor does not have an employer. He pays for all of it himself.</p>

[[fig tv-mounted-drywall-wall-above-wood-media-console-wesley-chapel.jpg | TV mounted on a drywall wall above a wood media console in Wesley Chapel | A standard job like this has a standard price.]]

<h2 id="behind">What is behind two screws</h2>
<p>Let's look at what happens before the handyman ever knocks on your door. First, your job had to be found. That is advertising, which a contractor pays for every month whether the leads come in or not. Then someone has to answer your request, message back and forth, clarify the details, agree on a time and fit you into the schedule between other clients.</p>
<p>Then he gets in the truck and drives. That can easily be half an hour each way, sometimes more. Gas, wear and tear on the vehicle and commercial auto insurance all come out of his own pocket.</p>
<p>Then there are the tools. A good drill, a hammer drill, a level, a ladder, supplies. All of it breaks, gets lost, wears out and gets bought again. Add liability insurance in case something goes wrong, and add the taxes that nobody pays for a contractor but himself.</p>
<p>Only after all of that does the handyman pull out his screwdriver and put in your two screws. The job itself takes ten minutes. But by then he has already spent hours of time, effort and money that you never see.</p>
<p>And there is one more thing people seem shy to say out loud: there has to be a profit in all of this. A business does not exist just to cover its costs and break even. If a handyman makes nothing after expenses, he would be better off working for someone else for that same $30 an hour.</p>

[[fig assembled-four-door-wood-sideboard-cabinet-dining-room-wesley-chapel.jpg | Assembled four-door wood sideboard cabinet in a dining room in Wesley Chapel | A finished job is one price, whether it took an hour or three.]]

<h2 id="flat">Why I do not quote by the hour</h2>
<p>That is exactly why I almost always work on a flat rate. You tell me what needs to be done, and I give you one price for the whole job. Mounting a TV costs this much, replacing a faucet costs that much.</p>
<p>For me it is the only way a handyman business makes sense at all. If I charged the $30 to $50 an hour that clients expect, I would be working at a loss: driving, advertising and tools would eat up everything. And if I honestly quote what an hour really costs, clients get scared by the number, even when they would end up paying the same total.</p>

<h2 id="fair">Why flat is fairer</h2>
<p>A flat rate is fairer to the client, too. You know the final price up front, and you do not have to stand there with a stopwatch wondering if the guy is working too slowly. And the handyman is not penalized for doing the job fast and well. An experienced pro might finish in 20 minutes what takes a beginner two hours. Why should experience earn you less?</p>

[[fig assembled-dark-console-table-against-wall-wesley-chapel.jpg | Assembled dark console table against a wall in Wesley Chapel | Standard jobs have a standard price you can know before the work starts.]]

<h2 id="hard">When hourly makes sense</h2>
<p>Of course, some jobs are hard to price up front. You never know what you will find behind old tile or inside a wall. In those cases it makes sense to agree on an hourly rate or to quote after an inspection. But for standard tasks, a flat rate works better for everyone.</p>

<h2 id="ask">What do you think</h2>
<p>I would love to hear from both sides. If you hire service pros, what works better for you: paying by the hour or knowing the total in advance? And if you are a tradesperson yourself, how do you price your work and explain it to clients?</p>
<p>If you have a repair waiting, skip the guessing. Tell me what needs to be done, send a photo, and I will give you one clear price before I start. I work in Wesley Chapel and around it, including {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a flat price</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the job</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
""",
))

ARTICLES.append(dict(
 slug='handyman-dont-negotiate-on-price',
 title="\"Give Me a Good Price\": Why This Handyman Doesn't Negotiate",
 h1="\"Give me a good price!\" <em>No, thanks.</em>",
 desc="Why a Wesley Chapel handyman does not negotiate or discount his prices, why he quotes higher for haggling, and how fair pricing leaves room for the customers who value the work.",
 lead="Every handyman in America dreads the phrase \"give me a good price, I have a lot of work for you.\" Here is why my prices are not \"good,\" and why I am fine with that.",
 date='2026-12-16',
 hero='andrew-handyman-thumbs-up-buying-materials-wesley-chapel.jpg',
 hero_alt='Andrew, handyman in Wesley Chapel, FL, giving a thumbs up while buying materials for a job',
 hero_style='max-width:420px;max-height:none;margin:0 auto;object-fit:contain',
 service='tv-shelf-mounting',
 toc=[('phrase','The phrase every handyman dreads'),('honest','My prices are not good'),('decision','The decision I made'),('why','Why I see it this way'),('ask','What do you do')],
 faq=[("Do you give discounts or negotiate your prices?","No. I quote one flat price for the job and I do not negotiate it. The price already covers the driving, the tools, the insurance and the time that you do not see."),
      ("Why do you quote higher when a customer pushes for a discount?","Because a job that starts with haggling rarely gets easier. A higher quote lets the customer decide whether we are a good match, and it protects the time I keep for customers who value the work."),
      ("What if my job is big and I have more work for you later?","I am glad to hear about future work, and repeat customers are the best part of the business. But the price for today's job is the same fair flat price, and I will quote the next job the same way."),
      ("How do I get a price for my job?","Tell me what needs to be done and send a photo by text to (656) 231-1836 or leave your number below. Estimates are free, and you get one clear price before I start.")],
 body=r"""
<p class="post-lead">"Give me, give me a good price! I have a lot of work for you!" This is the phrase every handyman in America dreads hearing.</p>
<div class="post-toc" role="navigation" aria-label="In this article"><b>In this article</b>{toc}</div>

<h2 id="phrase">The phrase every handyman dreads</h2>
<p>It does not matter what language you speak. Some customers open every conversation this way, and if you work with your hands here, you hear it more often than you would like. Roughly half of the time it is followed by a negotiation over every single dollar, just like at a flea market.</p>

[[fig tv-mounted-drywall-wall-above-wood-media-console-wesley-chapel.jpg | TV mounted on a drywall wall above a wood media console in Wesley Chapel | A finished job at a fair flat price.]]

<h2 id="honest">My prices are not good</h2>
<p>So let me be honest with you: my prices are not good. Not even close. The price I quote covers the driving, the tools, the insurance, the advertising and the time that nobody sees, and it leaves a profit so that the business can exist next year.</p>

<h2 id="decision">The decision I made</h2>
<p>I have made a decision: I do not work for "good prices." The moment I hear "give me a discount, please, my friend," there will be no discount. In fact, for these kinds of jobs I deliberately quote a higher price. Let the customer figure out for themselves that we are not a good match and walk peacefully out of my life.</p>
<p>It sounds harsh, I know. But here is how I see it.</p>

[[fig assembled-four-door-wood-sideboard-cabinet-dining-room-wesley-chapel.jpg | Assembled four-door wood sideboard cabinet in a dining room in Wesley Chapel | Good work takes time, and time has a price.]]

<h2 id="why">Why I see it this way</h2>
<p>There are more good jobs out there than you could ever physically handle. If you fill your entire week with jobs at "good prices," you will not have any time or energy left for customers who are actually willing to pay what the work is worth. You end up with little money and a lot of tiredness, and half a year later you start to hate your own business. And the promised "lot of work" often turns out to be one shelf and one faucet.</p>

[[fig tv-mounted-above-brick-fireplace-white-mantel-wesley-chapel.jpg | TV mounted above a brick fireplace and white mantel in Wesley Chapel | Customers who value the work get my full attention.]]

<h2 id="ask">What do you do</h2>
<p>So, what do you do when you hear "give me, give me a good price"? I would love to hear how other tradespeople and customers see it. If you hire service pros, what matters more to you: the lowest number or knowing the job will be done right?</p>
<p>If you have a repair waiting and you want a fair flat price, tell me what needs to be done, send a photo, and I will give you one clear price before I start. I work in Wesley Chapel and around it, including {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a flat price</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the job</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
""",
))

import cms_articles
cms_articles.load(ARTICLES)

ARTICLES.append(dict(
 slug='pool-cage-lanai-screen-repair-florida',
 title="Pool Cage Screen Repair: How to Replace a Torn Lanai Panel in Florida",
 h1="Pool cage and lanai <em>screen repair</em>: how to replace a torn panel",
 desc="How to fix a torn or popped pool cage or lanai screen in Florida: what you can do yourself, how to pick the right spline and mesh, how to replace one panel, and when to call an enclosure company.",
 lead="A torn or popped screen usually does not mean a new pool cage. Here is how to tell what is wrong, how to replace one low panel yourself, and which parts of the job are better left alone.",
 date='2026-12-24',
 hero='pool-cage-screen-panels-beside-pool-florida.jpg',
 hero_alt='Pool cage with tall screen panels and a screen door beside a swimming pool at a Florida home',
 service='window-screen-repair',
 toc=[('wrong','What went wrong'),('parts','Which panels you can do'),('spline','Spline: round or flat'),('mesh','Which mesh to buy'),('replace','Replacing one panel'),('mistakes','Where it goes wrong'),('permit','Permits and pool safety'),('care','Making it last'),('call','When to call someone'),('faq','FAQ')],
 faq=[
  ("Can I replace one pool cage screen panel without redoing the whole cage?","Yes. Each panel is held in its own section of the frame, so one torn panel can be replaced while the rest stay as they are. The new mesh may look a little darker or cleaner than the old panels around it until it weathers."),
  ("What size spline does a pool cage use?","There is no single size. Some frames take round spline and many newer cages take flat spline, and the thickness depends on the groove. Pull out a few inches of the old spline and take it to the store to match it."),
  ("Can I just push the old spline back in?","If the screen is not torn and the spline is still soft, a popped corner can often be rolled back in. If the spline is hard, cracked or shrunken, use new spline, because the old piece will come out again."),
  ("What is the best screen for a lanai in Florida?","Standard 18x14 fiberglass mesh suits most panels. A finer 20x20 mesh helps with no-see-ums but lets less air through, and a tougher polyester mesh makes sense on low panels if you have a dog or a cat."),
  ("Do I need a permit to rescreen a pool cage in Pasco County?","Pasco County lists re-screening among the jobs that do not need a building permit, but that list does not apply in special flood hazard areas. Work on the frame is a different matter. Other counties have their own rules, so check with your building department first."),
  ("Do you repair pool cage and lanai screens?","I repair small lanai screen panels, sections and screen doors. Roof panels, a whole-cage rescreen and frame repairs belong to a screen enclosure company, and I will tell you if that is what you need. Text a photo to (656) 231-1836 for a free estimate."),
 ],
 body='''
<p class="post-lead">You walk out with your coffee and one panel of the lanai is flapping in the breeze. Maybe it was the storm, maybe the dog, maybe ten years of Florida sun. Either way the mosquitoes have already found it. The good news is that a single low panel is a reasonable weekend job, and even if you would rather not do it yourself, it helps to know what you are looking at.</p>
<p>If you just want it fixed, here is my <a href="/services/window-screen-repair/">screen repair</a> page. Otherwise, read on.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="wrong">What went wrong</h2>
<p>Look at the edge of the panel before you look at the hole. The screen is not glued or stapled to the frame. It is pressed into a groove in the aluminum and held there by a rubbery cord called spline. When the cord dries out in the sun, it shrinks and lets go, and the screen comes loose along one side even though the mesh is still in one piece. That is a popped panel, and it is the easiest repair of all: if the mesh is still sound, you can roll it back in with new spline.</p>
<p>A tear is different. A small hole can be patched for a while, but a rip that runs toward the frame will keep growing, so the panel needs new mesh. Then press the screen gently with a finger in a few places. If it feels brittle, or if several panels have gone at once, the sun has worn out the whole batch, and replacing them one at a time turns into a hobby.</p>
<p>Finally, check the frame. Bent beams, loose posts, rusted-through screws or a slack cable mean the problem is bigger than the screen, and new mesh will not fix it.</p>

<h2 id="parts">Which panels you can do</h2>
<p>A lanai is the covered patio attached to the house, and a pool cage is the tall aluminum enclosure with a screen roof. The panels work the same way in both. What changes is how far you can fall. A low wall panel that you can reach from the ground or a short stepladder is fair game for a careful homeowner, and so is the screen door.</p>
<p>Roof panels are not. The mesh will not hold a person, the beams are not a walkway, and there is concrete or water underneath. Never stand or kneel on the roof of a cage to reach a panel. That work belongs to a screen enclosure company with the right equipment.</p>

[[fig pool-cage-screen-panel-parts-diagram.png | Diagram of a Florida pool cage showing roof panels, wall panels, the kick plate and the screen door | The parts of a typical pool cage. Yours may have more beams or no kick plate, but the idea is the same.]]

<h2 id="spline">Spline: round or flat</h2>
<p>This is the part that sends people back to the store. Window screens use round spline, and so do many older enclosures. Many newer Florida pool cages use flat spline, and the two do not swap. Even within round spline there are several thicknesses, and only one of them will sit properly in your groove. Too thin and the panel pops out in the first good wind. Too thick and you will fight it for an hour and may tear the new mesh.</p>
<p>So do not guess from the internet. Pull out a few inches of the old spline, put it in your pocket and match it at the store. Old spline shrinks, so if you are stuck between two sizes, try a short piece of each in the groove before you cut any screen.</p>

[[fig screen-spline-round-flat-frame-groove-diagram.png | Diagram comparing round spline and flat spline holding a screen in the frame groove | A cut through the frame. The spline wedges the screen into the groove, which is why its shape and size matter so much.]]

<h2 id="mesh">Which mesh to buy</h2>
<p>For most panels, the standard 18x14 fiberglass mesh is the right answer. The numbers are the count of threads per inch in each direction. If you live near a pond, a lake or a wetland and the no-see-ums walk straight through your screen, look at 20x20 mesh. It is finer and stops more of them, but it also slows the breeze and is a little darker to look through. If a dog or a cat is the reason you are reading this, put a tougher pet-resistant polyester mesh in the low panels and leave the rest alone.</p>
<p>Do not fill a whole cage with a much denser material, such as heavy shade fabric, without asking an enclosure company first. Wind passes through ordinary screen. The less it can pass through, the harder it pushes on the frame.</p>

<h2 id="replace">Replacing one panel</h2>
<p>You need mesh, matching spline, a spline roller, a sharp utility knife, a small flat screwdriver or an awl, and ideally a second pair of hands. Pick a calm day, because a loose sheet of screen in the wind is a sail.</p>
<p>Start in a corner. Lift the end of the old spline with the screwdriver and pull it out slowly along all four sides, then take the old mesh down. Clean the groove with a stiff brush. Dirt, algae and crumbs of old rubber are enough to keep new spline from seating.</p>
<p>Cut the new piece two or three inches bigger than the opening on every side. Hold it over the opening with the weave running square to the frame, and tape or clamp the top so it hangs straight. Roll the spline into the top groove first, then work down the sides, and finish at the bottom. Keep the mesh smooth with your free hand as you go, but do not stretch it. Pressing the spline in tightens the screen by itself. Push the corners in with the screwdriver, gently, since that is where mesh usually gets cut.</p>
[[fig pool-cage-low-screen-panel-new-mesh-roll.jpg | Low pool cage screen panel with a roll of screen mesh lying along the bottom of the frame | A roll of mesh by a low panel, from one of my jobs in April 2025. Panels at this height are the ones you can reach safely.]]

<p>When all four sides are in, look at the panel from a few steps back. If there is a wave in it, pull that side out and roll it again now, while it is easy. Then trim the extra mesh with a new blade, running it along the outside edge of the groove and angling it toward the frame, away from the spline.</p>

<h2 id="mistakes">Where it goes wrong</h2>
<p>Most failed panels come down to a few habits. People reuse dried-out spline because it still looks fine. They pull the mesh drum-tight before rolling it in, and it either tears or bows a light door frame. They trim on the wrong side of the groove and slice the panel they just finished. Or they cut the mesh to the exact size of the opening and find that there is nothing left to hold on to. A little extra screen costs almost nothing. Starting over costs the afternoon.</p>

<h2 id="permit">Permits and pool safety</h2>
<p>Pasco County lists re-screening among the jobs that do not need a building permit, although that list does not apply in special flood hazard areas. Repairing or changing the aluminum frame is another story and often does need one. Rules differ from county to county, and your HOA may have an opinion about the color of the mesh, so a quick call before you start is worth it.</p>
<p>One more thing matters far more than paperwork. In many Florida homes the cage is also the safety barrier around the pool. While a low panel or the door is out, a small child or a pet can get straight to the water. Finish the panel the same day, keep someone watching until it is closed, and do not leave a popped lower panel for next weekend. The door should close and latch by itself every time.</p>

[[fig pool-cage-screen-door-pool-enclosure-florida.jpg | Screen door of a pool cage with a swimming pool behind it at a Florida home | The screen door is part of the barrier around the pool, so the latch matters as much as the mesh.]]

<h2 id="care">Making it last</h2>
<p>Green film on the screen is algae, and it holds moisture against the mesh and the frame. A soft brush, mild soap and a garden hose take care of most of it. Be careful with a pressure washer, because up close it can tear the mesh or blow the spline out of the groove. Trim back branches that rub on the cage, and walk around it once before hurricane season and once after a big storm. A corner that has just started to lift takes five minutes. The same corner after a windy week is a new panel.</p>

<h2 id="call">When to call someone</h2>
<p>Call a screen enclosure company for roof panels, a two-story cage, a full rescreen, or anything wrong with the beams, posts, cables or anchors. I am a handyman, and I do not take that work.</p>
<p>What I do repair is the smaller stuff: a torn low panel on the lanai, a screen door that drags or will not latch, a sliding screen that has jumped its track, and <a href="/services/window-screen-repair/">window screens</a> around the house. If the frame around the door is the real problem, I look at <a href="/services/door-installation/">door repair</a> too. Text me one photo of the damage and one from a few steps back, and I will tell you honestly whether it is a job for me. I am based in Wesley Chapel and work in {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the screen</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

ARTICLES.append(dict(
 slug='sliding-glass-door-hard-to-open-rollers-track',
 title="Sliding Glass Door Hard to Open? Clean the Track or Replace the Rollers",
 h1="Sliding glass door <em>hard to open?</em> Start with the track, then the rollers",
 desc="Why a sliding glass door gets heavy, how to clean the track, adjust the rollers and tell when sliding glass door roller replacement is needed. A plain guide for Florida homes from a local handyman.",
 lead="If you need two hands and a shoulder to get to the patio, the door is probably not worn out. Most of the time it is dirt in the track or tired rollers underneath, and you can find out which in about half an hour.",
 date='2026-12-24',
 hero='new-white-sliding-glass-door-blue-siding-florida.jpg',
 hero_alt='White sliding glass door in a blue-sided Florida home',
 service='door-installation',
 toc=[('why','Why it got heavy'),('clean','Clean the track first'),('adjust','Adjust the rollers'),('worn','Signs the rollers are done'),('replace','Replacing the rollers'),('track','When the track is the problem'),('keep','Keeping it easy'),('call','When to call someone'),('faq','FAQ')],
 faq=[
  ("Why is my sliding glass door so hard to open?","Usually the track is full of sand and dirt, or the rollers under the door are worn, rusted or set too low so the frame drags. Clean the track first, then try adjusting the rollers. If neither helps, the rollers probably need replacing."),
  ("What is the best lubricant for a sliding glass door track?","A light coat of dry silicone spray on a clean track. Avoid grease and oily sprays, because they hold on to sand and turn into a paste that wears out the rollers."),
  ("Can sliding glass door rollers be replaced without taking the door off?","On most doors, no. The rollers sit inside the bottom rail, so the moving panel has to come out of the frame. It is heavy, so plan on two people."),
  ("How do I know which rollers to buy?","Take an old roller out and match it. Compare the size of the wheel, the shape and size of the housing, and whether it has one wheel or two. There are a lot of similar-looking rollers that will not fit."),
  ("Should I replace one roller or both?","Both. A new roller next to a worn one carries more than its share, and the door will not sit level for long."),
  ("Can you fix a sliding glass door that sticks?","I clean the track, adjust the door and replace the rollers when a matching part can be found, and I look at the lock at the same time. Text a photo of the door and the track to (656) 231-1836 for a free estimate."),
 ],
 body='''
<p class="post-lead">You know the move. One hand on the handle, one on the frame, a little lift, a shove, and the door grinds open just far enough to let the dog out. People live with that for years because they assume the fix is a new door. Usually it is not. The door rides on two small sets of wheels in a metal track, and in Florida both of those spend their lives in sand, humidity and rain.</p>
<p>If you would rather hand it to someone, here is my <a href="/services/door-installation/">door repair</a> page. If you want to try it yourself first, go in this order, because each step is cheaper than the next one.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="why">Why it got heavy</h2>
<p>There are three usual reasons. Sand, pet hair and dust collect in the track and the rollers have to climb over all of it. The rollers themselves wear flat, rust or seize, so they slide instead of rolling. Or the door has dropped a little on its adjustment screws and the metal frame is dragging along the track. All three feel the same from the handle, which is why it pays to start with the easy one.</p>

<h2 id="clean">Clean the track first</h2>
<p>Open the door all the way and look down. The worst of it is always in the corners and along the edges, where a broom never reaches. Vacuum out the loose dirt, then go over the track with an old toothbrush and warm water with a little dish soap. Packed grime comes up with a plastic putty knife. Wipe it dry, slide the door the other way, and do the half that was hidden underneath.</p>

[[fig dirt-in-sliding-glass-door-track-corner.jpg | Dark dirt packed into the corner of a sliding glass door track next to a wood-look floor | The rest of this track looks clean. The dark clump in the corner is what the door runs into.]]

<p>While you are down there, look for the small slots on the outside edge of the frame. Those are weep holes, and they let rainwater drain out of the track. If they are plugged, water sits in there with the rollers after every storm. Clear them with a toothpick or a piece of wire.</p>
<p>When everything is dry, put a light coat of dry silicone spray on the track and slide the door back and forth a few times. Skip the grease and the oily sprays. They feel wonderful for a week, and then they collect sand and turn into grinding paste.</p>

<h2 id="adjust">Adjust the rollers</h2>
<p>If the track is clean and the door still drags, check its height. Near the bottom of the moving panel, at each end, there is usually a small hole, sometimes with a plastic plug in it. Behind it is a screw that raises or lowers that corner of the door.</p>

[[fig sliding-glass-door-roller-adjustment-screw-diagram.png | Diagram of the bottom of a sliding glass door showing two rollers, the track and an adjustment screw at each end | Two rollers carry the whole door. Each end has its own adjustment screw.]]

<p>Turn one screw a quarter turn and watch which way the corner moves, since not every door works in the same direction. Take the weight off by having someone lift the panel slightly with a flat bar while you turn. You are looking for the lowest height at which the frame no longer rubs. Then close the door slowly and look at the gap between its edge and the side of the frame. If the gap is the same at the top and the bottom, the door is level. If not, adjust one end until it is. This is also the fix for a lock that suddenly stopped lining up.</p>

<h2 id="worn">Signs the rollers are done</h2>
<p>Adjustment only helps rollers that still roll. If the door is level, the track is clean, and it still grinds, thumps once with every turn of the wheel, or moves in jerks, the wheels are worn. Rust-colored dust in a track you just cleaned is another giveaway, and so is an adjustment screw that turns without moving anything. At that point no amount of spray will bring it back.</p>

<h2 id="replace">Replacing the rollers</h2>
<p>The rollers are cheap and take a couple of screws. The hard part is the door. A glass panel can weigh well over a hundred pounds, it is awkward to hold, and wide or impact-rated panels are heavier still. This is a two-person job at the very least. Wear gloves and closed shoes, keep children and pets in another room, and do not start it an hour before a storm or late in the evening, because you will have an open hole in the house until it is done.</p>
<p>Take the screen door out of the way first. Turn both adjustment screws until the rollers pull up into the door as far as they go. Many doors also have a small block or a couple of screws in the top track that stop the panel from being lifted out, which is a security feature, so look for that and remove it. Then, with one person on each side, lift the panel straight up into the top track, swing the bottom toward you, and bring it down. Set it on edge on something soft and lean it securely, or lay it on well-padded sawhorses with support in the middle. Never leave it balanced.</p>
<p>Take out one old roller and match it before you buy anything. The wheel size, the housing and the number of wheels all have to agree, and there are dozens that look almost right. If you have a choice, stainless steel lasts better in our humidity than plain steel. Replace both sides at once. Put the panel back top first, lower it onto the track, set the height the way you did above, and put the anti-lift block back. People forget that last part, and without it the door can be lifted out from the outside.</p>

<h2 id="track">When the track is the problem</h2>
<p>Run a finger along the raised rail the wheels ride on. It should be smooth. If old rollers have been grinding on it for years, it will have flat spots, dents or a groove, and brand new wheels will drop into the same rough places. A shallow dent can sometimes be straightened. A rail that is worn along its length can often be covered with a stainless steel cap that gives the wheels a new surface.</p>
<p>Then there are doors that are simply finished. If the frame is bent or pulling away from the wall, the bottom track is corroded through, or the wood under it is soft, new rollers are money spent on the wrong thing.</p>

[[fig old-sliding-glass-door-damaged-frame-track-florida.jpg | Old sliding glass door with a damaged frame, loose trim and a worn bottom track on a blue house | An old door I looked at in April 2026. With the side of the frame coming apart and the bottom track in this shape, rollers would not have saved it.]]

<p>Replacing the whole door is a different kind of job. In many places, Pasco County included, a new exterior door needs a building permit, so ask about that before anyone orders anything.</p>

<h2 id="keep">Keeping it easy</h2>
<p>Vacuum the track once a month, more often if you have a dog, a pool or a sandy yard. Wash it and spray it two or three times a year. Clear the weep holes before the summer rains. And when the door starts to feel a little heavy, deal with it then. A door that is forced for a year wears out the track along with the rollers, and the track is the expensive half.</p>

<h2 id="call">When to call someone</h2>
<p>Call if you do not have a strong second person, if the panel is very wide or impact glass, or if the door has already jumped off the track. Cracked glass and foggy double panes belong to a glass company.</p>
<p>I clean and adjust sliding and patio doors, replace the rollers when a matching part can be found, and check the lock and the <a href="/services/window-screen-repair/">screen door</a> while I am there. If the door is past saving, I will say so instead of selling you rollers. If it is the screen on your lanai that is giving you trouble, I wrote a separate guide on <a href="/guides/pool-cage-lanai-screen-repair-florida/">replacing a torn lanai panel</a>. Text me a photo of the whole door and a close-up of the track. I am based in Wesley Chapel and work in {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the door</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

ARTICLES.append(dict(
 slug='how-to-patch-a-hole-in-drywall',
 title="The Alarm Is Gone, the Holes Aren't: How to Patch a Hole in Drywall",
 h1="The alarm is gone, <em>the holes aren't</em>",
 desc="How to patch a hole in drywall, small or large, after an old alarm, ADT panel, outlet or TV mount comes off the wall. Backing, mud, texture and matching the paint color, from a local handyman.",
 lead="Take an old alarm keypad off the wall and you are left with a neat rectangular hole and a ring of the wrong color. Here is how to patch a hole in drywall so that nobody asks what used to be there.",
 date='2026-12-28',
 hero='drywall-hole-after-removing-old-alarm-keypad.jpg',
 hero_alt='Rectangular hole in a dark green drywall wall above a light switch after an old wall device was removed',
 service='drywall-repair',
 toc=[('remove','Take off the old device'),('adt','Removing an ADT or other alarm panel'),('clean','Clean up the hole'),('small','Patching a small hole'),('large','Patching a large hole'),('screws','Screw, anchor and TV mount holes'),('mud','Which compound to use'),('sand','Sanding and texture'),('paint','Matching the paint color'),('stucco','If the hole is outside'),('call','When to call someone'),('faq','FAQ')],
 faq=[
  ("How do you patch a hole in drywall where an outlet or alarm keypad was?","Make sure there is no live wiring in the opening, clean the edges, cut a piece of drywall that fits closely, fix it in place, cover the seams with tape and compound, then sand, texture, prime and paint. If house wiring has to stay in the box, use a blank cover plate instead of a patch."),
  ("How do I remove an ADT panel from the wall?","Cancel the monitoring or have the system put in test mode, disarm it, unplug the transformer and disconnect the backup battery. Then take the panel off its bracket, disconnect the wires and unscrew the bracket. Before you patch the hole, check that your smoke detectors do not depend on that system."),
  ("What size hole can I fix with just mesh and compound?","Nail holes need only filler. A hole up to a few inches across can be closed with a small piece of drywall or a self-adhesive mesh patch and compound. Anything larger should have wood behind it so the patch cannot flex."),
  ("Should I use regular joint compound or the fast-setting kind?","Both work. Regular premixed compound is easy to sand but usually needs a day between coats. Fast-setting compound costs a little more and lets you do several coats in one visit, but it is harder to sand and will not wait for you."),
  ("How do I match the paint on my wall?","Cut a small chip of the painted surface from the wall and take it to a paint counter such as the one at Home Depot. They scan it and mix the color. A small sample jar, about $5, is normally enough for a few patches."),
  ("Why can I still see the patch after painting?","Usually because the patch was not primed, the texture does not match the wall, or the sheen of the paint is different. On an older wall that has faded, painting the whole wall from corner to corner hides it best."),
  ("Can you patch the holes and paint them for me?","Yes. I patch, match the texture and paint. Text a photo of each hole to (656) 231-1836 for a free estimate."),
 ],
 body='''
<p class="post-lead">I recently finished a job like this. The homeowners had an old alarm system they wanted gone, and once it came off the walls there were openings left by the doors, right above the light switches where everybody looks. The work was to take the old equipment down, close the holes and paint them to match. It is the same repair you need after removing an unused outlet box, a phone jack, an intercom or a thermostat that was bigger than the new one.</p>
<p>Fixing a hole in the wall is not complicated work, but it goes in a certain order, and most ugly patches come from skipping a step. If you would rather hand it over, here is my <a href="/services/drywall-repair/">drywall repair</a> page. Otherwise, this is how it goes.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="remove">Take off the old device</h2>
<p>First find out what is behind it. Turn off the breaker for anything electrical and check the wires with a voltage tester before you touch them. Alarm keypads and phone jacks normally run on thin low-voltage wire.</p>

[[fig open-wall-box-wires-after-alarm-removal.jpg | Open box in a beige wall with thin wires inside, above a white light switch | An open box with the old wires still inside. Find out what every wire is before you close anything.]]

<p>Outlets are different. A box with house wiring in it must never be buried behind drywall, even if the wires are capped. Those connections have to stay reachable. Either an electrician disconnects that cable at the source and removes it from the box, or the box stays and gets a blank cover plate. A plain white plate looks a lot better than a fire inside the wall.</p>

<h2 id="adt">Removing an ADT or other alarm panel</h2>
<p>If the system is still monitored, start with the phone and not the screwdriver. Ask the alarm company to cancel the service or put the system in test mode, so nobody sends the police to your remodeling project. Ask too whether the equipment is yours or theirs, because that depends on your contract.</p>
<p>An alarm panel has two sources of power, and people forget the second one. The first is a small transformer plugged into an outlet, often in a closet or the garage, sometimes held in place with a screw. The second is a backup battery inside the panel or the main metal box. Disarm the system, then disconnect both. If you leave the battery in, the panel can keep beeping or set off the siren while you are holding it.</p>
<p>With the power gone, most keypads and panels lift or unscrew from a bracket on the wall, and the bracket comes off with a few more screws. Take a photo of the wires before you disconnect them. Once you are sure they belong only to the dead alarm, wrap each end in electrical tape and tuck the bundle back into the wall. Newer touchscreen panels are often wireless and leave little more than screw holes and a power wire.</p>
<p>Check one more thing before you throw anything out. In some houses the smoke and carbon monoxide detectors are part of the alarm system and stop working along with it. If yours are, put working detectors up the same day.</p>

<h2 id="clean">Clean up the hole</h2>
<p>Pull out the empty box if it comes out without tearing up the wall. Then take a sharp utility knife and cut away everything loose: torn paper, crumbling gypsum, lifted paint around the edge. Old walls keep a few surprises here. In the photo at the top, there is a strip of somebody's old green wallpaper under the paint. Anything that peels has to go now, because compound spread over it will peel later. If the hole is ragged, cut it into a clean rectangle. It is much easier to fit a piece to straight sides.</p>

<h2 id="small">Patching a small hole</h2>
<p>For a hole about the size of a keypad or an outlet box, cut a piece of drywall that fits closely, with only a thin gap around it. Match the thickness of the wall, which is usually half an inch. Butter the edges with compound, press the piece in until it sits flush or a hair below the surface, and let it set. Then cover the seams with self-adhesive mesh tape and spread a thin coat of compound over it, a few inches past the hole on every side.</p>
<p>If the piece wants to fall into the wall, do not fight it. Put a strip of wood behind it, the way you would for a large hole. For something smaller, like the hole from a big anchor, a mesh patch and compound are enough.</p>

<h2 id="large">Patching a large hole</h2>
<p>A larger patch needs something solid behind it, or it will move when someone leans on the wall and the seams will crack. Take a flat piece of wood a few inches longer than the hole, slip it inside, hold it tight against the back of the drywall and drive screws through the wall into it, above and below or on both sides. Look for wires and pipes in there before you drive anything. Then set your piece of drywall into the opening and screw it to the same wood.</p>

[[fig large-drywall-hole-wood-backing-patch-diagram.png | Diagram of a large drywall hole with a wood strip behind it, screws through the wall into the wood, and a drywall piece screwed to the strip | The wood goes behind the wall. Screws hold it to the old drywall, and the new piece is screwed to the wood.]]

<p>Sink the screw heads just below the surface without tearing the paper. For a wide hole use two strips of wood. If the opening reaches a stud, screw into that too. Then tape and mud the seams the same way as on a small patch.</p>

<h2 id="screws">Screw, anchor and TV mount holes</h2>
<p>These are the easy ones, and most houses have dozens. For a screw hole, press the raised edge flat with the handle of your putty knife, fill it with spackle, let it dry and fill it once more, because the first pass always sinks a little. Do not try to yank a plastic anchor out. That turns a small hole into a big one. Cut off the rim or push the anchor just below the surface and fill over it.</p>
<p>An old TV mount leaves a row of larger holes where the bolts went into the studs. The stud is right behind them, so there is nothing to back up. Fill them in two or three passes. If the mount was pulled out and tore the paper, trim the loose paper and treat it as a small patch.</p>

<h2 id="mud">Which compound to use</h2>
<p>Regular premixed joint compound is cheap, spreads nicely and sands easily. The catch is time, because each coat usually has to dry overnight, longer when it is humid. Fast-setting compound costs a little more. It comes as a powder you mix with water, and it hardens in the time printed on the bag, often 20 or 45 minutes. That lets me put on more than one coat in the same visit. Mix only what you can use, since it will harden in the bucket on schedule whether you are ready or not.</p>
<p>Whichever you pick, two or three thin coats beat one thick one. Thick compound shrinks and cracks. Make each coat a little wider than the last, so the patch fades into the wall instead of standing out as a bump.</p>

[[fig drywall-patch-joint-compound-textured-wall.jpg | Fresh joint compound over a patched hole on a beige orange peel wall above three light switches | The patch in progress. It looks messy at this stage, and it still needs sanding, texture and paint.]]

<h2 id="sand">Sanding and texture</h2>
<p>When it is dry, sand lightly with fine paper and check it with your hand and a flashlight held flat against the wall. The light shows every ridge you will otherwise discover after painting. Wear a dust mask. If the house was built before the 1980s, have the wall tested first, because old joint compound can contain asbestos and old paint can contain lead.</p>
<p>Then look closely at the wall around the patch. Most Florida homes have texture, often the fine bumps called orange peel. A perfectly smooth square in the middle of a bumpy wall is as visible as the hole was. Orange peel comes in a spray can. Practice on cardboard until the bumps are the right size, then spray lightly over the patch and a little past it, and let it dry.</p>

<h2 id="paint">Matching the paint color on your wall</h2>
<p>You do not need to remember what color it was. Cut a small chip of the painted surface, about the size of a quarter, from a spot that will be patched or covered anyway. Take it to the paint counter at Home Depot. They scan it and mix that color, and you do not have to buy a gallon. Ask for a sample, which is a small 8-ounce jar. I pay about $5 for one. For the few patches left by an alarm system, one jar per wall color is normally plenty.</p>
<p>Ask them to match the shine as well as the color, since a satin spot on a flat wall catches the light. Prime the patch first, because bare compound soaks up paint and leaves a dull mark. Then use a small roller rather than a brush and feather the edges out. If the wall has faded over the years, even a good match can show, and painting that one wall from corner to corner solves it. I do that too, on the <a href="/services/painting/">painting</a> side of the job.</p>

<h2 id="stucco">If the hole is outside</h2>
<p>Old devices leave marks on outside walls too. Do not use drywall compound there, because rain will turn it to mush. An outside wall needs an exterior stucco patch, pressed in and worked with a sponge or brush while it is still soft to copy the pattern around it, and then exterior paint.</p>

[[fig exterior-stucco-wall-patch-old-device-florida.jpg | Rectangular patch on a gray textured stucco wall next to a window | A patch on an outside stucco wall, before the texture and paint are finished.]]

<h2 id="call">When to call someone</h2>
<p>One small hole in a closet is a good place to learn. A row of holes at eye level by the front door is less forgiving, and so are ceilings, water stains and heavy texture. The work itself is simple. The skill is in making it disappear.</p>
<p>If you want it done for you, I patch the holes, match the texture and paint them to match. Text me a photo of each hole with something next to it for scale. I am based in Wesley Chapel and work in {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the hole</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

ARTICLES.append(dict(
 slug='christmas-gift-furniture-assembly',
 title="Christmas Gift Still in the Box? Furniture Assembly After the Holidays",
 h1="Christmas gift <em>still in the box?</em>",
 desc="A desk, gaming chair, bed or dresser came for Christmas and nobody has opened the instructions. What to check first, where assembly goes wrong, and when to hand it to a handyman in Wesley Chapel.",
 lead="The wrapping paper is gone, the tree is on its way out, and one big flat box is still leaning against the wall. Here is how to get it built, whether you do it yourself or call me.",
 date='2026-12-29',
 hero='assembled-black-desk-hutch-shelves-led-lights-wesley-chapel.jpg',
 hero_alt='Assembled black desk with upper shelves, side drawers and purple LED lighting in a bedroom',
 service='furniture-assembly',
 toc=[('room','A desk, a chair and a repeat customer'),('box','Before you open every bag'),('desk','Building a desk with shelves'),('chair','Putting together a gaming chair'),('anchor','Anchor the tall pieces'),('call','When to hand it over'),('faq','FAQ')],
 faq=[
  ("How much does furniture assembly cost?","Most pieces run $60 to $100 each, depending on the size and how complicated they are. Text a photo of the box or a link to the item to (656) 231-1836 and I will give you a free estimate."),
  ("Can you assemble several gifts in one visit?","Yes, and it usually makes more sense that way. Send me the whole list, and I will plan enough time to build everything in one trip."),
  ("What if a part is missing from the box?","Do not throw the box away. Find the part number in the instructions and contact the seller or the manufacturer. Many of them will send the part. I check the parts before I start, so you find out early and not at the last step."),
  ("Do I need to be home, and what should I prepare?","Someone should be there to let me in and show me where the piece goes. Leave the boxes closed if you can, in the room where the furniture will stay, with some clear floor next to them."),
 ],
 body='''
<p class="post-lead">Every year it goes the same way. Somebody gets a desk, a gaming chair or a new bed for Christmas, everyone is happy, and then the box sits in the hallway because nobody wants to spend a day off with an Allen key. I just built two of those gifts, so this one is fresh.</p>

<div class="post-toc" role="navigation" aria-label="In this guide"><b>In this guide</b>{toc}</div>

<h2 id="room">A desk, a chair and a repeat customer</h2>
<p>About a month ago a father hired me to put together a bed and a bookshelf for his daughter. This time he called me back for her desk and chair. The desk is the one in the photo above. It has a long shelf across the top, a raised shelf for a monitor with outlets built into it, a drawer unit on the side and a strip of LED lights. The chair is black and pink with a cat drawn on the back.</p>
<p>He left me a review on Google afterwards, and one line in it stayed with me: &ldquo;As a father, it means a lot to have someone I can trust to help bring my daughter&rsquo;s room together.&rdquo; That is a good way to look at a box of panels and bolts.</p>

<h2 id="box">Before you open every bag</h2>
<p>Build the piece in the room where it is going to live. A desk with a hutch or a full-size bed may not fit through a bedroom door once it is together, and nobody enjoys learning that at the end. Clear some floor, open the box and lay the parts out before you put in the first screw.</p>

[[fig desk-parts-unpacked-laid-out-before-assembly-wesley-chapel.jpg | Desk parts unpacked and laid out on the floor before assembly | Parts from another desk I built, laid out before the first screw goes in.]]

<p>Then count everything against the list in the instructions. It is boring, and it saves the day more often than any tool. If a panel is cracked or a bag of bolts is missing, it is much better to know now than when half the frame is standing. Sort the screws by length too. Two that look the same can differ by a few millimeters, and the longer one is the one that comes out through the front of your new desk.</p>

<h2 id="desk">Building a desk with shelves</h2>
<p>The most common mistake is tightening every bolt as you go. Put them all in by hand first and leave them a little loose. When the whole frame is standing and square, go around and tighten them. If you lock the first corner down hard, the last holes will not line up, and then people start forcing things.</p>
[[fig assembled-black-desk-side-drawers-tall-shelf-wesley-chapel.jpg | Assembled black desk with a raised monitor shelf, tall side shelf and fabric drawers | The whole desk, standing square, with the drawers in and the lights on.]]

<p>Look closely at which side of each panel is finished and which way the holes face. On a dark desk like this one it is easy to put a shelf in backwards and notice it four steps later. For the last part, use a hand screwdriver or a drill on its lowest setting, because particle board strips quickly and does not forgive you.</p>
<p>If the desk has lights and outlets, plan the cords before you push it against the wall. Plug it into a wall outlet instead of another power strip, and keep the cord where the chair will not roll over it.</p>

<h2 id="chair">Putting together a gaming chair</h2>
<p>A chair looks like the easy one, and mostly it is. The hard part is attaching the back, since you have to hold it in place and start the bolts at the same time. A second pair of hands helps. Again, start all the bolts before you tighten any of them.</p>

[[fig assembled-pink-black-gaming-chair-footrest-wesley-chapel.jpg | Assembled black and pink gaming chair with headrest pillow, lumbar pillow and footrest | The finished chair, with the cat, both pillows and a footrest that slides out from under the seat.]]

<p>When it is done, sit in it, lean back, and try the height lever and the footrest. After a week or two of use, check the bolts once more. Chairs move all day, and a bolt that was tight at Christmas can work itself a little loose by the middle of January.</p>

<h2 id="anchor">Anchor the tall pieces</h2>
<p>Please do not skip this one if there are kids in the house. A dresser or a bookcase can tip over when a child climbs it or opens several drawers at once. Dressers and similar clothing storage made since September 2023 <a href="https://www.anchorit.gov/" target="_blank" rel="noopener">have to come with an anchoring kit</a>, so look for a small bag with straps or brackets before you throw the packaging out. Bookcases are not covered by that rule, but they need an anchor just as much.</p>
<p>The strap should go into a stud. In many Florida homes the outside walls are concrete block, and there you need masonry anchors and a different drill bit. If you are not sure what is behind the paint, ask before you drill.</p>

<h2 id="call">When to hand it over</h2>
<p>If you like this kind of work, one nightstand on a quiet evening is a pleasure. A desk with a hutch, a storage bed or four boxes at once is another story, and there is no shame in giving it to someone who does it for a living.</p>

[[fig assembled-l-shaped-wood-desk-monitor-risers-wesley-chapel.jpg | Assembled L-shaped wood desk with two monitor risers | An L-shaped desk from another job. Pieces this size are easier to build right where they will stand.]]

<p>I do <a href="/services/furniture-assembly/">furniture assembly</a> for any brand that comes in a box, and I can <a href="/services/picture-hanging/">hang the pictures</a> or <a href="/services/tv-shelf-mounting/">mount the TV</a> on the same visit. To see a rough total for a few things together, use my <a href="/handyman-job-builder/">job builder</a>. I am based in Wesley Chapel and work in {areas}.</p>
<p><a class="btn-cta" href="/#home">Get a free estimate</a> <a class="btn-ghost-cta" href="sms:+16562311836">&#128172; Text a photo of the box</a></p>

<h2 id="faq">FAQ</h2>
<div class="sp-faq">{faq}</div>
'''))

for _a in ARTICLES:
    _a['body'] = expand(_a['body'])
