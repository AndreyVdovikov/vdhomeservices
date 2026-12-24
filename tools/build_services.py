#!/usr/bin/env python3
"""Generates /services/<slug>/index.html pages, shared nav/footer snippets and sitemap.xml.
Run from the repo root:  python3 tools/build_services.py
"""
import os, sys, json, html, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from locations_data import LOCS, EXTRA as LOC_EXTRA
import blog_data as BL
import guides_data as GD
import articles_data as AD
import links_data as LK
import realtors_data as RD
import calc_data as CD
import zeph_data as ZD
import pinellas_data as PL
import local_pages_data as LP
SETS = [(ZD.LOC, ZD.CITY, ZD.PAGES)] + [(c['LOC'], c['CITY'], c['PAGES']) for c in PL.CITIES] + [(c['LOC'], c['CITY'], c['PAGES']) for c in LP.CITIES]
SET = {s[0]: s for s in SETS}
import projects_data as PD
import media_data as MD

DOMAIN = 'https://andrewhandy.com'
PHONE_DISPLAY = '(656) 231-1836'
PHONE_TEL = '+16562311836'
GA_ID = 'G-H9H5NEZSS8'
GA_SNIPPET = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{GA_ID}");</script>'
VER = '20261215a'   # bump to bust browser cache of site.css/site.js
AREAS = ["Wesley Chapel", "Land O' Lakes", "Zephyrhills", "Dade City", "New Tampa", "Lutz", "Odessa", "Tampa", "St. Petersburg", "Clearwater"]
AREAS_TXT = "Wesley Chapel, Land O' Lakes, Zephyrhills, Dade City, New Tampa, Lutz, Odessa, Tampa, St. Petersburg, Clearwater"

S = [
 dict(slug='christmas-light-installation', name='Christmas Light Installation', short='Christmas Lights', h1='Christmas Light Installation', icon='christmas-lights.svg', photo=None,
  gallery_h='Recent Christmas light <em>installs</em>', gallery_r='4/3',
  gallery=[('christmas-lights-warm-white-roofline-reindeer-night-tampa-bay.jpg','Warm white C9 Christmas lights on the roofline of a stucco home with a wrapped palm tree at night','Warm white roofline and a wrapped palm'),
           ('christmas-lights-multicolor-c9-garage-roofline-tampa-bay.jpg','Multicolor C9 Christmas lights along a shingle roofline above a garage','Multicolor C9 lights on a garage roofline'),
           ('christmas-lights-multicolor-c9-two-story-home-tampa-bay.jpg','Two-story home with multicolor C9 Christmas lights on the roofline and down the corners','Two-story home, roofline and corners'),
           ('christmas-lights-roofline-gable-wreath-dark-shingles-tampa-bay.jpg','Christmas lights on the roofline and gable of a stucco home with a wreath','Roofline and gable with a wreath'),
           ('christmas-lights-c9-white-bulbs-gable-roofline-closeup.jpg','Close-up of white C9 Christmas bulbs clipped along a gable roofline','Close-up: C9 bulbs along the gable'),
           ('christmas-lights-c9-warm-white-installed-three-car-garage-home.jpg','Warm white C9 Christmas lights installed along the roofline of a three-car garage home','Finished install on a three-car garage home')],
  video=('/videos/christmas-lights-c9-multicolor-gutter-closeup.mp4','/images/christmas-lights-c9-multicolor-gutter-closeup-poster.jpg','Pink, green and yellow C9 bulbs clipped along a gutter','Multicolor C9 bulbs clipped along a gutter'),
  title='Christmas Light Installation Wesley Chapel FL – Install, Takedown & Storage',
  desc="Christmas light installation in Tampa Bay and Wesley Chapel, FL: professional C9 roofline lights, $7 per foot, from $700 per home. Installed, taken down in January and stored. The lights are yours.",
  lead="Professional C9 holiday lighting in any color, cut to fit your home, installed, taken down in January and stored until next season. No tangled wires, no leftover cut ends and no ladder falls for you. Call for a free estimate.",
  bullets=["Professional C9 roofline lights in any color or color mix you like","Lights cut and measured to fit your roofline and your home","Installation on roofline, eaves, gutters and other areas","No leftover cut pieces, no tangled strands and no climbing a ladder yourself","Take-down in January","Storage until next holiday season, so you do not need to find room in your garage","The lights belong to you, unlike with companies that rent them","4-year guarantee: burned-out bulbs are replaced free","Next year the same lights go back up for $5 per foot"],
  more_tag="How it works", more=("Four steps, <em>no ladder for you</em>",[("📏","Free estimate","Tell me about your home and what you would like lit. The price is $7 per linear foot, from $700 per home, and the estimate is free: call or text (656) 231-1836."),("💡","Cut to fit and installed","Professional C9 lights in the colors you choose, cut to your size and installed neatly with clips made for shingles, gutters, tile and stucco. A typical house takes one to two days, and most are done in one."),("📦","Taken down in January","When the season is over I take everything down, with no tangled strands and nothing left on your roof."),("🏠","Stored for next year","I keep your lights until the next holiday season. They are yours, so next year they are ready to go back up.")]),
  faq=[("What does the 4-year guarantee cover?","If a bulb burns out within 4 years of installation, I replace it at no charge. The guarantee covers the bulbs on the professional C9 lights I install."),("How much is it to put the lights up again next year?","$5 per linear foot. Your lights are already yours and stored, so you only pay for installation and January takedown, and storage stays free."),
       ("Who owns the lights?","You do. Unlike companies that rent lights and take them back, the lights we install are yours, and we store them for you after take-down."),
       ("When do you take the lights down and where do they go?","We take them down in January and store them until the next holiday season, ready to be installed again."),
       ("Can I choose the colors?","Yes. Warm white, cool white, multicolor or any color mix that you like. Tell me what you have in mind and we will plan it together."),
       ("How much does Christmas light installation cost?","Professional C9 installation is $7 per linear foot, including takedown in January and storage, and a typical home starts at about $700. The final price depends on your roofline and the areas you want lit. Estimates are free: call or text (656) 231-1836."),
       ("Do you also serve Land O' Lakes?","Yes. See my Christmas light installation page for Land O' Lakes, or call to check your address.")],
  related=['christmas-light-installation-land-o-lakes','fence-repair','painting']),
 dict(slug='christmas-light-installation-land-o-lakes', name="Christmas Light Installation Land O' Lakes", short="Christmas Lights Land O' Lakes", h1='Christmas Light Installation', city="Land O' Lakes", hidden=True, parent='christmas-light-installation', icon='christmas-lights.svg', photo=None,
  title="Christmas Light Installation Land O' Lakes FL | Install, Takedown & Storage",
  desc="Christmas light installation in Land O' Lakes, FL: professional C9 lights in any color, cut to fit your roofline, installed, taken down in January and stored. Free estimate from Andrew Handyman Services.",
  lead="Land O' Lakes homeowners: get professional C9 Christmas lights cut to fit your house, installed, taken down in January and stored for next year. You keep the lights, and you never touch a ladder. Call for a free estimate.",
  area_note="Land O' Lakes is a short drive from my base in Wesley Chapel, so I can schedule installs and January take-downs without long waits.",
  bullets=["C9 holiday lights for roofline, eaves and gutters in any color","Lights cut to the size of your home, with no leftover pieces","Neat, safe installation, with no ladder work for you","January take-down once the season is over","Storage until next year, so your garage stays free","The lights are yours to keep, not rented"],
  more_tag="Land O' Lakes", more=("Holiday lights for <em>your Land O' Lakes home</em>",[("📍","Close to home","I am based in Wesley Chapel, right next door, and I work in Land O' Lakes regularly."),("🎨","Your colors, your design","Classic warm white, bright cool white, red and green or a mix of colors. You choose the look."),("🪜","No ladder, no tangles","I do the climbing and the cutting. After the season the lights come down cleanly instead of in a knot."),("🎁","Yours next year too","Because the lights belong to you, next season we hang them again from storage.")]),
  faq=[("Do you install Christmas lights in Land O' Lakes?","Yes. I install roofline and eave C9 lights in Land O' Lakes and nearby areas. Call or text (656) 231-1836 to check your address."),
       ("Are the lights rented or do I own them?","You own them. We install them, take them down in January and store them for you until next season."),
       ("What does an estimate cost?","Nothing. Estimates are free. Call or text and I will tell you what to expect for your home."),
       ("When should I book?","Earlier is better, as the holiday season fills up. Call or text me as soon as you decide, and I will schedule your installation.")],
  related=['christmas-light-installation','fence-repair','painting']),
 dict(slug='tv-shelf-mounting', name='TV, Shelf & Curtain Rod Mounting', short='TV & Shelf Mounting', h1='TV, Shelf & Curtain Rod Mounting', icon='tv.png', photo=None, gallery_h='Recent TV <em>mounting jobs</em>', gallery_r='4/3', gallery=[('tv-mounted-drywall-wall-above-wood-media-console-wesley-chapel.jpg', 'TV mounted on a drywall wall above a wood media console', 'TV Mounting on Drywall'), ('tv-mounted-level-lanai-wall-level-top-wesley-chapel.jpg', 'TV mounted level on a lanai wall with a level on top', 'Lanai TV Mounting'), ('wall-mounted-tv-screened-lanai-florida-wesley-chapel.jpg', 'Wall-mounted TV on a screened lanai in Florida', 'Lanai TV Installation'),
   ('tv-mounted-above-brick-fireplace-white-mantel-wesley-chapel.jpg','TV mounted on the wall above a brick fireplace and white mantel','TV Above a Brick Fireplace'),('tv-mounted-above-brick-fireplace-living-room-angle-view-wesley-chapel.jpg','Wall-mounted TV above a brick fireplace in a living room with built-in shelves','TV Mounted, Living Room View'),('tv-wall-mount-brackets-in-wall-cable-box-brick-fireplace-wesley-chapel.jpg','TV wall mount brackets and a recessed in-wall cable box above a brick fireplace','Wall Mount and Hidden Cable Box')],
  title='TV Mounting Wesley Chapel FL – Any Size, Over Fireplace, Hidden Wires',
  desc="TV mounting in Wesley Chapel, FL: 43 to 98 inch TVs, over brick or stone fireplaces, lanai and outdoor walls, with hidden wires. Shelves and curtain rods too. Free estimate.",
  lead="TV mounting for every size, from 43 to 98 inches, on drywall, brick, stone and lanai walls, with neat, hidden wires. I also hang shelves and curtain rods in Wesley Chapel and nearby. Call for a free estimate.",
  bullets=["TV mounting for any size, including 65, 75, 85 and larger screens","Fixed, tilting and full-motion brackets, installed level and secure","TVs above brick or stone fireplaces","Samsung Frame and other thin TVs","Floating shelves and heavy-duty shelving, anchored properly","Curtain rods, blinds and drapery hardware, including high ceilings","Cords hidden in a cord cover or through the wall with a cable pass-through kit"],
  more_tag="TV mounting", more=("Every size, <em>every wall</em>",[("📺","Big screens","I mount 43 to 98 inch TVs, including 65, 75 and 85 inch models. Large TVs are heavy, so I plan the lift and the bracket carefully before the TV goes up."),("🔥","Over the fireplace","Brick and stone fireplaces are common in Wesley Chapel homes. I use the right anchors and show you the best height before I drill."),("🔌","Hidden wires","Cords go into a cord cover or behind the wall with a pass-through kit, so you see a clean TV and no cables."),("🌴","Lanai & outdoor","Outdoor TVs on a lanai or screened porch are mounted on a bracket that is rated for the wall and the location.")]),
  faq=[("How much does it cost to mount a 65 inch TV?","Estimates are free. The price depends on the size of the TV, the wall (drywall, brick or stone) and whether you want the wires hidden. Call or text (656) 231-1836 and I will give you a clear number."),
       ("Do I need to buy the mount myself?","You can supply your own bracket, or I can point you to a mount that fits your TV and wall. I confirm everything before I start so there are no surprises."),
       ("Can you mount a TV above a brick or stone fireplace?","Yes. I check the surface and use the right anchors. If a fireplace is too hot or the wall is not a good fit, I tell you before I start."),
       ("Can you mount a TV outside on a lanai?","Yes, on a suitable wall with a bracket and TV that are made for outdoor use. Call me with the details of your lanai."),
       ("Can you hide the wires?","I hide the cords in a cord cover or route them behind the wall with a cable pass-through kit. I do not install new outlets."),
       ("How long does it take?","A standard TV mount is usually done within an hour or two. Larger screens, fireplaces and wire concealment take longer, and I tell you the time ahead.")],
  related=['media-accent-walls','drywall-repair','painting']),
 dict(slug='drywall-repair', name='Drywall Repair', short='Drywall Repair', h1='Drywall Repair', icon='drywall.svg', photo=None,
  desc="Drywall repair in Wesley Chapel, FL: holes, cracks, water damage and texture matching. Smooth, paint-ready results from Andrew Handyman Services.",
  lead="Holes, cracks, dents and water damage patched and finished so smoothly you will never know they were there. Serving homeowners in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby.",
  bullets=["Holes from doorknobs, anchors and old TV mounts","Cracks and settling lines in walls and ceilings","Water-damaged sections cut out and replaced (after the leak is fixed)","Texture matching: orange peel, knockdown and smooth","Sanding, priming and a paint-ready finish","Ceiling patches and corner bead repair"],
  faq=[("Will the patch be visible afterwards?","I match the surrounding texture and prime the repair so it blends in. For a flawless look I can also paint the wall, so the repair disappears completely."),
       ("Can you fix water-damaged drywall?","Yes, once the source of the leak is repaired. I cut out the damaged section, patch and finish it. If I see an active leak or mold I will tell you before starting."),
       ("Do you paint after the repair?","Yes. Painting is available as part of the same visit, which saves you a second trip and a second appointment.")],
  related=['painting','wood-rot-repair','tv-shelf-mounting']),
 dict(slug='wood-rot-repair', name='Wood Rot & Damage Repair', short='Wood Rot Repair', h1='Wood Rot & Damage Repair', icon='wood.svg', gallery_h='Wood rot <em>repair in action</em>', yt=('FTCnNPlhF4U','Wood rot repair in Wesley Chapel, FL','Watch rotted wood repaired start to finish'), photo=('deck-repair-wesley-chapel.jpg','Before and after repair of rotted wooden steps and railing'),
  desc="Rotted or damaged wood repair in Wesley Chapel, FL: trim, door and window frames, posts and steps. Andrew Handyman Services repairs it before it spreads.",
  lead="Florida humidity and summer rain are hard on wood. I repair or replace rotted and damaged wooden elements inside and outside your home before the damage spreads.",
  bullets=["Rotted window sills repaired or replaced, in Tampa, Wesley Chapel and nearby","Rotted trim, fascia boards and exterior siding sections","Door frames, jambs and window casings","Porch posts, railings and wooden steps","Wood filler and hardener for small damaged areas","Full board replacement where repair is not enough","Primed and painted to match so the repair is protected"],
  faq=[("Can you repair a rotted window sill?","Yes. I cut out the rotted part, repair or replace the sill, seal it and paint it, and I check why water got in so the rot does not come back. I do rotted window sill repair in Tampa, Wesley Chapel and around Tampa Bay."),
       ("Do you repair or replace rotted wood?","Small damaged spots can often be repaired. When the wood is too far gone I replace the board. I show you what I find and explain which option makes sense."),
       ("Why does wood rot so quickly in Florida?","Constant humidity, heavy summer rain and unprotected end grain let moisture into the wood. Proper sealing and paint after the repair is what stops it from coming back."),
       ("Can you repair damage on my deck or stairs?","Yes. Rotted deck boards, stair treads and railings are common repairs. Larger structural work may need a permit and I will tell you upfront.")],
  related=['siding-repair','deck-repair','fence-repair','painting']),
 dict(slug='painting', name='Interior & Exterior Painting', short='Painting', h1='Interior & Exterior Painting', icon='painting.svg', photo=('black-front-door-painted-craftsman-six-lite-with-smart-lock-wesley-chapel.jpg','Front door painted black with a six-lite craftsman design and a smart lock in Wesley Chapel'), photo_cap='A front door painted black in Wesley Chapel', yt=('ynG0QwQ6WQ0','Painting a porch ceiling in Wesley Chapel, FL','Watch a porch ceiling painted start to finish'), gallery_h='Porch ceiling <em>painting</em>',
  desc="Interior and exterior painting in Wesley Chapel, FL: walls, ceilings, trim and doors with crisp lines and careful prep. Free estimates from Andrew Handyman Services.",
  lead="Walls, ceilings, trim and exteriors painted with careful prep, crisp lines and a clean finish. I paint homes and rooms for customers in Wesley Chapel and nearby neighborhoods.",
  bullets=["Interior walls, ceilings, trim and baseboards","Doors, door frames and accent walls","Exterior walls, stucco and trim","Prep done right: patching, caulking and priming","Floors and furniture protected, tidy cleanup","Color advice if you are not sure what to pick"],
  faq=[("Do you move furniture and cover the floors?","I protect floors and furniture and tape off edges. If you can clear small items beforehand it helps, and I handle the rest."),
       ("Can you paint in Florida heat and humidity?","Yes. Exterior work is planned around weather and surface moisture so the paint cures properly and lasts."),
       ("Who supplies the paint?","Either way works. You can pick the paint yourself or I can recommend a quality product for the surface and give you an exact estimate.")],
  related=['cabinet-painting-renovation','drywall-repair','wood-rot-repair']),
 dict(slug='cabinet-painting-renovation', name='Cabinet Painting & Renovation', short='Cabinet Painting', h1='Cabinet Painting & Renovation', icon='cabinets.svg', photo=('kitchen-cabinet-renovation-wesley-chapel.jpg','Kitchen cabinets before and after renovation'),
  desc="Kitchen and whole-house cabinet painting and renovation in Wesley Chapel, FL. A fresh new look without the cost of full replacement. Andrew Handyman Services.",
  lead="Give your kitchen or whole house a fresh look without paying for full replacement. I paint and renovate cabinets for homeowners in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby.",
  bullets=["Kitchen cabinet painting with proper cleaning, sanding and priming","Bathroom vanities and whole-house cabinets","New hardware, hinges and soft-close upgrades","Door and drawer-front repairs and adjustments","Cabinet box repairs and touch-ups","Smooth, durable finish that is made for daily use"],
  faq=[("Is painting better than replacing cabinets?","If your cabinet boxes are solid, painting or renovating is usually far less expensive and still changes the whole look of the room. I will tell you honestly if replacement is the better choice."),
       ("How long does a cabinet job take?","Most kitchens take several days, because each coat needs time to dry and cure. I give you a clear schedule before I start."),
       ("Can you change the hardware too?","Yes. New handles, knobs and hinges are a quick upgrade that makes painted cabinets look brand new.")],
  related=['new-kitchen-installation','painting','drywall-repair']),
 dict(slug='new-kitchen-installation', name='New Kitchen Installation', short='New Kitchen', h1='New Kitchen Installation', icon='kitchen.svg', gallery_h='Recent <em>kitchen projects</em>', gallery_r='4/3', gallery=[('white-kitchen-cabinets-granite-counters-island-wesley-chapel.jpg', 'White kitchen cabinets with granite counters and an island', 'Kitchen with Granite Island'), ('white-shaker-cabinets-granite-countertop-subway-tile-backsplash-wesley-chapel.jpg', 'White shaker cabinets with granite countertop and subway tile backsplash', 'Granite & Subway Tile Kitchen')], photo=('new-kitchen-installed-by-andrew-handyman-services-wesley-chapel.jpg','New kitchen installed by Andrew Handyman Services'),
  desc="New kitchen installation in Wesley Chapel, FL: cabinets, countertops, backsplash and finishing. Andrew Handyman Services handles your kitchen remodel start to finish.",
  lead="Full kitchen remodels handled start to finish: old cabinets out, new cabinets in, countertops, backsplash and finishing touches. Serving Wesley Chapel and the surrounding area.",
  bullets=["Removal of old cabinets and countertops","New cabinet installation, level, plumb and secure","Countertop installation and cutouts","Tile backsplash","Trim, paint and finishing details","Handles, hardware and final adjustments"],
  faq=[("Do you handle plumbing and electrical in a kitchen remodel?","I take care of cabinets, countertops, backsplash and finishing. Work that legally requires a licensed plumber or electrician is not part of my service, but I can tell you exactly what to line up so the schedule stays smooth."),
       ("Do I need to buy the cabinets myself?","You can choose your own cabinets, or I can help you plan a layout and order. Either way I give you a written estimate before work starts."),
       ("How long does a kitchen installation take?","It depends on the size and the materials, and I give you a clear timeline in the estimate. Most of the work is done in the home, so I keep the area as clean and usable as possible.")],
  related=['cabinet-painting-renovation','painting','media-accent-walls']),
 dict(slug='hurricane-shutters', name='Hurricane Shutters', short='Hurricane Shutters', h1='Hurricane Shutters', icon='shutters.svg', photo=None,
  desc="Hurricane shutter installation in Wesley Chapel, FL: roll-down, accordion and motorized shutters. Be ready before storm season. Andrew Handyman Services.",
  lead="Be ready before the next storm. I install roll-down, accordion and motorized hurricane shutters to protect your windows and doors, for homes in Wesley Chapel and across Pasco and north Hillsborough.",
  bullets=["Roll-down hurricane shutters","Accordion shutters for windows, doors and lanais","Motorized shutter options","Careful measuring and secure mounting","Adjustments and repairs on existing shutters","Clear estimate before any work starts"],
  faq=[("Which type of shutter is right for my home?","It depends on your budget, how often you want to open and close them, and the openings you need to cover. I explain the options and give you a clear estimate for each one."),
       ("Do hurricane shutters need a permit?","Shutter projects often do. I walk you through what applies to your address before we start so there are no surprises."),
       ("When should I install them?","Atlantic hurricane season runs June 1 to November 30. Booking well before the season gives you the most choice and avoids the last-minute rush.")],
  related=['wood-rot-repair','painting','media-accent-walls']),
 dict(slug='media-accent-walls', name='Media & Accent Walls', short='Media & Accent Walls', h1='Media & Accent Walls', icon='media-wall.svg', photo=None, gallery=([('white-shiplap-media-wall-wood-mantel-soundbar-electric-wesley-chapel.jpg', 'White shiplap media wall with wood mantel, soundbar and electric fireplace', 'White Shiplap TV Wall'), ('white-shiplap-tv-wall-mounted-tv-mantel-linear-wesley-chapel.jpg', 'White shiplap TV wall with a mounted TV, mantel and linear fireplace', 'Shiplap Media Wall'), ('dark-stained-wood-plank-tv-wall-mantel-electric-wesley-chapel.jpg', 'Dark stained wood plank TV wall with mantel and electric fireplace', 'Stained Wood TV Wall'), ('floor-to-ceiling-dark-wood-media-wall-tv-wesley-chapel.jpg', 'Floor to ceiling dark wood media wall with TV and fireplace', 'Dark Wood Media Wall'), ('wood-panel-tv-wall-floating-shelves-mantel-linear-wesley-chapel.jpg', 'Wood panel TV wall with floating shelves, mantel and linear fireplace', 'Wood Panel Wall & Floating Shelves')]),
  title=MD.TITLE, desc=MD.DESC,
  lead=MD.LEAD, article=True,
  bullets=["TV and media walls with a clean built-in look","Wood slat, paneled and shiplap accent walls","Fireplace surrounds and feature walls","Custom designs planned around your room and TV","TV mounting with neat cord covers","Painted or stained to match your decor"],
  faq=[("Can you build a wall to my own design?","Yes. Bring a photo or an idea and I will tell you what is possible and give you a clear estimate. I can also suggest layouts that work well for your TV size."),
       ("Is the TV mount included?","I can mount the TV as part of the wall installation, so everything is level and lines up with the design."),
       ("How long does an accent wall take?","A simple accent wall can be finished in a day or two. Larger media walls take longer, and I give you a timeline in the estimate."),
       ("How much does a media wall cost?","An accent wall with TV mounting and a mantel starts from $1,500. A full media wall is typically $3,500 to $4,000, and large custom projects run $6,000 to $10,000 or more. The exact price depends on size, design and materials. Send the wall width and height with photos for a free estimate."),
       ("Can you build a media wall with a fireplace?","Yes. I build the wall around an electric fireplace with a mantel and finish it to match. If a new outlet is needed, a licensed electrician handles that part."),
       ("Do I need to know the exact design?","No. Send photos of your room and a reference of a wall you like, and I will suggest layouts, colors and materials.")],
  related=['tv-shelf-mounting','painting','new-kitchen-installation']),
 dict(slug='deck-repair', name='Deck Repair', short='Deck Repair', h1='Deck Repair', icon='deck.svg', gallery_h='Recent <em>deck &amp; porch jobs</em>', gallery_r='4/3', gallery=[('front-porch-steps-teal-painted-wood-railings-wesley-chapel.jpg', 'Front porch steps and teal painted wood railings', 'Porch Steps & Railings'), ('wood-deck-stairs-painted-treads-black-railings-wesley-chapel.jpg', 'Wood deck stairs with painted treads and black railings', 'Deck Stairs & Railings'), ('backyard-deck-stairs-railing-from-another-angle-wesley-chapel.jpg', 'Backyard deck stairs and railing from another angle', 'Deck Stair Railing Work'), ('porch-platform-new-railing-posts-balusters-wesley-chapel.jpg','Porch platform with new railing posts and balusters','Porch Platform & Railing'), ('porch-new-pressure-treated-deck-boards-posts-wesley-chapel.jpg','Porch with new pressure-treated deck boards and posts','New Deck Boards & Posts'), ('front-view-porch-new-deck-boards-railing-wesley-chapel.jpg','Front view of a porch with new deck boards and railing','Porch, Front View')], photo=('deck-repair-wesley-chapel.jpg','Before and after deck stairs and railing repair'),
  desc="Deck repair in Wesley Chapel, FL: replacement boards, railings, stairs and posts, plus staining and sealing. Make your deck safe again with Andrew Handyman Services.",
  lead="Loose, rotted or worn deck boards, railings and steps repaired so your deck is safe and good-looking again. Serving Wesley Chapel, Land O' Lakes, Zephyrhills and nearby.",
  bullets=["Replacement of rotted or cracked deck boards","Railings, balusters and handrails","Stair treads, risers and stringers","Posts and loose or failing connections","Staining and sealing to protect the wood","Safe, solid result you can trust to walk on"],
  faq=[("Is my deck safe to use?","If boards are soft, railings wobble or stairs feel loose, it is time for a repair. I check the structure and tell you honestly what needs to be fixed first."),
       ("Do deck repairs need a permit?","Small repairs usually do not, but larger structural work can. I tell you upfront what applies before we start."),
       ("Can you stain or seal the deck after repair?","Yes. Sealing or staining protects the wood from Florida sun and rain, and it makes the repair look uniform.")],
  related=['wood-rot-repair','fence-repair','painting']),
 dict(slug='picture-hanging', name='Picture, Mirror & Art Hanging', short='Picture Hanging', h1='Picture, Mirror & Art Hanging', icon='pictures.svg', photo=None, gallery_h='Recent <em>wall decor jobs</em>', gallery_r='4/3', gallery=[('four-decorative-metal-gears-hung-large-format-tile-wesley-chapel.jpg', 'Four decorative metal gears hung on a large-format tile wall', 'Wall Decor on Tile'), ('three-panel-black-white-canvas-art-hung-tile-wesley-chapel.jpg', 'Three-panel black and white canvas art hung on a tile wall', 'Triptych Wall Art'), ('wall-mounted-display-case-mounted-large-tile-wall-wesley-chapel.jpg', 'Wall-mounted display case mounted on a large tile wall', 'Wall-Mounted Display Case')],
  title='Picture Hanging Wesley Chapel FL – Mirrors, Gallery Walls & Heavy Art',
  desc="Picture and mirror hanging in Wesley Chapel, FL: gallery walls laid out and leveled, heavy mirrors and large art anchored to the wall. Free estimate from Andrew Handyman Services.",
  lead="Pictures, mirrors, canvases and gallery walls hung level, centered and secure, on drywall, brick, block and tile. Moving in or redecorating in Wesley Chapel? Send me a photo of the wall for a free estimate.",
  bullets=["Pictures, frames and canvases of any size, hung level and at the right height","Gallery walls planned first, then hung, so the spacing looks right","Heavy mirrors and large art anchored with the correct hardware for the wall","Shadow boxes, wall clocks, wreaths, picture ledges and wall decor","Hanging on drywall, brick, block and tile","Old hooks and nails removed, small nail holes patched on request","Move-in day: the whole house done in one visit"],
  more_tag="Picture hanging", more=("Heavy mirrors <em>and wall mounting</em>",[("🪞","Heavy mirrors anchored right","Bathroom mirrors, large wall mirrors and heavy framed floor-style mirrors are mounted into studs where possible, or with anchors rated for the weight in drywall, block and plaster."),("🛡️","Secured so they do not fall","A heavy mirror on the wrong hardware comes down eventually. I match the fasteners to the weight and the wall, and level it so it hangs straight."),("📐","Layout before holes","For a gallery wall I plan the arrangement on the floor or with paper templates, so the first nail goes in the right place and not the third."),("🪞","Heavy mirrors","A big mirror can weigh far more than it looks. I use anchors rated for the weight and the wall, not a nail and hope."),("🧱","Brick, block and tile","Not every wall is drywall. I use the right bit and anchor for each surface so nothing cracks or pulls out."),("🏠","Move-in day","New house, empty walls. Give me the list and I hang everything in one visit: art, mirrors, shelves and more.")]),
  faq=[("How do you hang a heavy mirror on drywall?","I look for studs first and fasten into them when the position works. When it does not, I use anchors rated for the mirror's weight, mark the position with a level and hang it so it sits flat and secure. If a wall is not suitable, I tell you before I drill."),
       ("Can you hang a large bathroom mirror?","Yes. I check the wall behind the mirror, use the right hardware for tile, drywall or moisture-prone walls and set it level and centered over the vanity."),
       ("How much does it cost to hang pictures?","Estimates are free. The price depends on how many pieces there are, how big and heavy they are and what the wall is made of. Text me a photo at (656) 231-1836 and I will give you a clear number."),
       ("Can you hang a heavy mirror?","Yes. I check the wall, pick anchors rated for the weight and hang it level. If a wall is not a good place for something that heavy, I tell you before I drill."),
       ("Can you plan a gallery wall for me?","Yes. We choose the layout together, I mark it out and then hang everything level with even spacing. If you already have a picture in mind, I can follow it."),
       ("Will you fill the old nail holes?","Small nail holes can be patched when I remove old hangers. If you want paint matched, I can do that too through my drywall and painting services."),
       ("Can you hang pictures on brick, block or tile walls?","Yes. These need different bits and anchors than drywall, and I use the right ones so the wall is not damaged.")],
  related=['tv-shelf-mounting','drywall-repair','furniture-assembly']),
 dict(slug='furniture-assembly', name='Furniture Assembly', short='Furniture Assembly', h1='Furniture Assembly', icon='furniture.svg', yt=[('wsOlH55WDZY','Dresser assembly in Wesley Chapel, FL','Watch a dresser assembled start to finish'),('aUPyvejpT8k','Dog house assembly in Wesley Chapel, FL','A dog house assembled and ready to use')], photo=None, gallery_h='Recent <em>assembly jobs</em>', gallery_r='4/3', gallery=[('assembled-corner-storage-bed-frame-drawers-led-strip-wesley-chapel.jpg', 'Assembled corner storage bed frame with drawers and LED strip', 'Storage Bed Frame Assembly'), ('assembled-four-door-wood-sideboard-cabinet-dining-room-wesley-chapel.jpg', 'Assembled four-door wood sideboard cabinet in a dining room', 'Sideboard Cabinet Assembly'), ('assembled-dark-console-table-against-wall-wesley-chapel.jpg', 'Assembled dark console table against a wall', 'Console Table Assembly'), ('desk-parts-unpacked-laid-out-before-assembly-wesley-chapel.jpg','Desk parts unpacked and laid out before assembly','Desk Parts Before Assembly'), ('assembled-l-shaped-wood-desk-monitor-risers-wesley-chapel.jpg','Assembled L-shaped wood desk with monitor risers','L-Shaped Desk Assembled')],
  title='Furniture Assembly Wesley Chapel FL – IKEA, Wayfair, Amazon & More',
  desc="Furniture assembly in Wesley Chapel, FL: IKEA, Wayfair, Amazon and Costco furniture, beds, dressers, desks and patio sets, built right and anchored. Free estimate.",
  lead="Beds, dressers, desks, bookcases, patio sets and more, built and placed where you want them. IKEA, Wayfair, Amazon, Costco or any flat-pack brand, in Wesley Chapel and nearby. Text me what you bought for a free estimate.",
  bullets=["IKEA, Wayfair, Amazon, Costco and other flat-pack furniture","Beds, dressers, nightstands, wardrobes and bookcases","Desks, office furniture and shelving units","Patio and outdoor furniture sets","Tall furniture anchored to the wall so it cannot tip over","Parts checked before I start, so missing pieces are caught right away","Move-in day: all your boxes built in one visit"],
  more_tag="Furniture assembly", more=("Built right, <em>placed where you want it</em>",[("📦","Any brand","IKEA, Wayfair, Amazon, Costco or a local store, if it came in a box I can build it."),("🛏️","Beds and dressers","Large pieces take patience and the right order of steps. I build them solid, with no wobble, and move them into place."),("⚓","Anchored for safety","Tall dressers and bookcases can tip, especially with kids at home. I anchor them to the wall on request."),("🏠","Move-in day","New home, lots of boxes. Give me the list and I build the whole set in one visit, then hang the pictures too.")]),
  faq=[("How much does furniture assembly cost?","Estimates are free. The price depends on what you bought, how many pieces there are and how complicated they are. Text me the list or a photo of the boxes at (656) 231-1836."),
       ("Can you assemble furniture I bought online?","Yes. IKEA, Wayfair, Amazon, Costco and other flat-pack brands are all fine. I just need the boxes delivered to the house."),
       ("What if parts are missing?","I check everything against the instructions before I start. If something is missing, I tell you right away so you can ask the manufacturer for the part, and I build the rest."),
       ("Can you anchor a dresser or bookcase to the wall?","Yes. Anchoring tall furniture is a good idea, especially with kids or pets in the house. I use the right anchors for the wall."),
       ("Do you assemble outdoor furniture?","Yes. Patio sets, benches and outdoor storage are fine.")],
  related=['picture-hanging','tv-shelf-mounting','media-accent-walls']),
 dict(slug='door-installation', name='Door Repair & Installation', short='Door Repair', h1='Door Repair & Installation', icon='door.svg',
  photo=('french-double-doors-installed-trimmed-florida-home-wesley-chapel.jpg','French double doors installed and trimmed in a Florida home'), photo_cap='Real job photo: French door installation',
  title='Door Installation Wesley Chapel FL – French Doors, Patio & Interior Doors',
  desc="Door installation and repair in Wesley Chapel, FL: French doors, patio doors, interior and entry doors hung, trimmed and adjusted. Lock replacement too. Free estimate.",
  lead="Doors that stick, rub, will not latch or leak air get fixed, and new French, patio, entry and interior doors get hung, trimmed and adjusted so they open smoothly and close tight. Wesley Chapel and Tampa Bay. Call or text for a free estimate.",
  bullets=["Sticking, rubbing and swollen doors adjusted","Hinges replaced and tightened, sagging doors re-hung","Damaged door frames, jambs and casing repaired","Sliding, patio and pocket door adjustment","Lock, deadbolt, handle and strike plate replacement","Weatherstripping and door sweeps so the door closes tight","French door and patio door installation","Interior and entry door hanging and replacement, trimmed and plumb"],
  more_tag="Door installation", more=("Common door repairs <em>we fix</em>",[("💧","Humidity-swollen doors","Florida humidity makes wood and fiberglass doors swell and rub. I find where it binds, adjust or plane it and seal the edges so it keeps closing right."),("🔩","Hinges and frames","Sagging doors and loose hinges pull the door out of square. I tighten, shim or replace hinges and repair the jamb and casing around them."),("🔑","Locks and hardware","New deadbolts, handles and strike plates fitted and lined up so the key turns smoothly and the door latches every time."),("🌬️","Weatherstripping","Gaps let in air, light and bugs. New weatherstripping and sweeps close them and help the door seal tight."),("📏","Level and plumb","A door only works well if the opening is square. I check the frame, shim it and set the door so it swings freely and closes evenly."),("🚪","French and patio doors","Double doors need careful alignment so both leaves meet in the middle. I hang them, set the hardware and trim around them."),("🔧","Sticking doors","Rubs, gaps and latches that miss are usually a quick fix. I adjust the hinges, strike plate or door and tell you honestly what is needed."),("🔑","Locks and hardware","New deadbolts, handles and locks fitted and lined up so the key turns smoothly and the door latches every time.")]),
  faq=[("How much does door installation cost?","Estimates are free. The price depends on the type of door (French, patio, entry or interior), the size of the opening and what trim or repair is needed around it. Call or text (656) 231-1836 and I will give you a clear number."),
       ("Do I buy the door myself?","You can bring your own door or I can help you choose one that fits the opening. I confirm the size before ordering, so there are no surprises."),
       ("Can you install a French door where there is only a window or wall?","Cutting a new opening in a wall is structural work. I tell you honestly what I can do and when you need a contractor for that part."),
       ("Do I need a permit to replace a door?","Replacing a door in the same opening usually does not, but rules depend on your city or county and the type of door. I tell you upfront what applies before we start."),
       ("Why do doors stick in Florida?","Humidity makes door slabs and frames swell, and houses settle slightly, so hinges loosen and the door starts to rub. Most of the time it is a quick fix: tightening or shimming the hinges, adjusting the strike plate or easing the edge, then sealing it."),
       ("Can you repair a damaged door frame?","Often, yes. Small cracks, soft spots and damaged casing can be repaired and painted. If the frame is badly rotted I tell you what it needs and whether it should be replaced."),
       ("Can you fix a door that sticks or will not close?","Yes. Most sticking doors come down to hinges, the strike plate or swollen wood, and are a quick fix. I look at it and tell you what it needs.")],
  related=['painting','drywall-repair','wood-rot-repair']),
 dict(slug='flooring-installation', name='Flooring Installation', short='Flooring', h1='Flooring Installation', icon='floor.svg', photo=None,
  gallery_h='Flooring <em>before &amp; after</em>', gallery_r='4/3', gallery=[('bedroom-prepped-for-new-flooring-wesley-chapel.jpg','Bedroom prepped for new flooring','Room Before New Flooring'),('new-vinyl-plank-floor-bedroom-white-baseboards-wesley-chapel.jpg','New vinyl plank floor in a bedroom with white baseboards','New Vinyl Plank Floor'),('new-vinyl-plank-floor-meeting-baseboard-under-window-wesley-chapel.jpg','New vinyl plank floor meeting the baseboard under a window','Floor Detail at Baseboard')],
  title='Flooring Installation Wesley Chapel FL – Vinyl Plank & Laminate',
  desc="Flooring installation in Wesley Chapel, FL: luxury vinyl plank, laminate and click-lock floors with baseboards and transitions. Free estimate from Andrew Handyman Services.",
  lead="Luxury vinyl plank, laminate and click-lock flooring installed room by room, with baseboards and transitions fitted neatly. Serving Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Call for a free estimate.",
  bullets=["Luxury vinyl plank (LVP) and laminate flooring","Click-lock floating floors for bedrooms, living rooms and hallways","Subfloor checked and prepared before the new floor goes down","Baseboards and quarter round reinstalled or replaced","Transitions and thresholds between rooms","Doors trimmed to clear the new floor","Clean cuts around corners, vents and door frames"],
  more_tag="Flooring", more=("A floor that looks <em>right in every corner</em>",[("📐","Prep first","A good floor starts with a flat, clean base. I check the subfloor and fix what needs fixing before a single plank goes down."),("🪵","LVP and laminate","Durable, water-friendly and good-looking, vinyl plank is a popular choice for Florida homes. I help you pick a style that fits your room."),("🪚","Neat edges","Straight rows, tight seams and clean cuts at walls, doors and corners, finished with baseboards and transitions."),("🏠","Room by room","One bedroom or the whole house. I plan the layout so the floor flows from room to room.")]),
  faq=[("How much does flooring installation cost?","Estimates are free. The price depends on the size of the room, the type of flooring and what prep is needed. Call or text (656) 231-1836 and I will give you a clear number."),
       ("Can you install new flooring over my existing floor?","Sometimes. Click-lock plank can often go over a flat, clean, hard floor, but not over carpet. I look at what you have and tell you honestly before we start."),
       ("Do I buy the flooring myself?","You can choose and buy it yourself, or I can help you pick. Either way I tell you how much to order, including extra for cuts, so you do not run short."),
       ("How long does a room take?","A typical bedroom is often done in about a day. Larger areas take longer, and I give you a timeline in the estimate."),
       ("Do you reinstall baseboards?","Yes. Baseboards or quarter round go back on after the floor is down, or I replace them if they are damaged.")],
  related=['painting','door-installation','drywall-repair']),
 dict(slug='leather-vinyl-repair', name='Leather & Vinyl Repair', short='Leather repair', h1='Leather & Vinyl Repair', icon='leather.svg', photo=('rv-leather-sofa-worn-spot-closeup-before-repair-tampa-bay.jpg','Close-up of a worn and damaged spot on a black leather RV sofa before repair'), photo_cap='Worn finish on a leather RV sofa, before repair', video=('/videos/leather-repair-damaged-recliner-armrest-closeup.mp4','/images/leather-repair-damaged-recliner-armrest-closeup-poster.jpg','Close-up of a damaged leather recliner armrest','Close-up of a damaged leather recliner armrest before repair'),
  gallery_h='Leather repair <em>before &amp; after</em>', gallery_r='4/3', gallery=[('cracked-leather-recliner-headrest-before-repair-wesley-chapel.jpg','Cracked leather recliner headrest before repair','Recliner Headrest: Before'),('recliner-headrest-after-crack-was-repaired-wesley-chapel.jpg','Recliner headrest after the crack was repaired','Recliner Headrest: After'),('torn-vinyl-trim-by-window-before-repair-wesley-chapel.jpg','Torn vinyl trim by a window before repair','Window Trim: Before'),('vinyl-trim-by-window-after-repair-wesley-chapel.jpg','Vinyl trim by a window after repair','Window Trim: After'),('rv-leather-sofa-backrest-worn-finish-before-repair-tampa-bay.jpg','Black leather RV sofa backrest with a worn, faded finish before repair','RV Sofa: Worn Finish'),('leather-recliner-armrest-peeling-scratch-before-repair-wesley-chapel.jpg','Leather recliner armrest with a peeled white scratch before repair','Recliner Armrest: Peeled Scratch')],
  title='Leather & Vinyl Repair Wesley Chapel FL – Recliners, Sofas, Trim',
  desc="Leather and vinyl repair in Wesley Chapel, FL: cracks, tears and peeling on recliners, sofas, chairs and trim. See before and after photos. Free estimate from Andrew Handyman Services.",
  lead="Cracks, tears and worn spots on leather and vinyl recliners, sofas, chairs and trim, repaired so they blend back in. Serving Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Call for a free estimate.",
  bullets=["Cracks and splits in leather and faux leather","Torn or peeling vinyl trim and panels","Recliners, sofas, chairs and headrests","Worn spots and scuffs on seats and arms","Color matched so the repair blends in","RV, camper and home furniture","Photo estimate: text me a picture of the damage"],
  more_tag="Leather repair", more=("Fix it before it <em>spreads</em>",[("🛋️","Repair, not replace","A small crack or tear is much cheaper to fix than a new recliner. The sooner it is repaired, the less it spreads."),("🎨","Blends in","I work to match the color and finish so the repair is hard to spot."),("📸","Photo estimate","Text me a couple of photos of the damage and I can tell you if it is a good candidate for repair."),("🚐","Home or RV","Living room furniture, camper seating and vinyl trim around windows and doors.")]),
  faq=[("How much does leather repair cost?","Estimates are free. The price depends on the size and location of the damage. Text a photo to (656) 231-1836 and I will tell you what to expect."),
       ("Can a cracked recliner be repaired?","Small and medium cracks, tears and worn spots usually can. Badly collapsed or missing material is harder, and I will tell you honestly before we start."),
       ("Will the repair be visible?","I work to match color and texture so it blends in. Up close a repair can still be noticeable on some materials, and I will show you what to expect."),
       ("Do you repair faux leather and vinyl?","Yes. Faux leather, vinyl and bonded leather are common on recliners and RV furniture, and they can often be repaired too."),
       ("Do you come to me?","Yes. I come to your home in Wesley Chapel and nearby areas, and the repair is done on site.")],
  related=['furniture-assembly','painting','drywall-repair']),
 dict(slug='fence-repair', name='Fence Repair', short='Fence Repair', h1='Fence Repair', icon='fence.svg', yt=('svuFNI6lISs','Fence repair and replacement in Wesley Chapel, FL','Watch a fence job from start to finish'), gallery_h='Fence <em>before &amp; after</em>', gallery_r='4/3', gallery=[('old-weathered-wood-fence-before-replacement-wesley-chapel.jpg', 'Old weathered wood fence before replacement', 'Fence Before'), ('new-wood-privacy-fence-along-backyard-garage-wall-wesley-chapel.jpg', 'New wood privacy fence along a backyard garage wall', 'Fence After'), ('new-wood-fence-straight-pickets-backyard-wesley-chapel.jpg', 'New wood fence with straight pickets in a backyard', 'New Wood Fence')], photo=('fence-before-after-repair-wesley-chapel.jpg','Fence before and after repair'),
  desc="Fence repair in Wesley Chapel, FL: broken pickets, leaning posts and damaged gates. Keep your yard secure with Andrew Handyman Services.",
  lead="Broken pickets, leaning posts and damaged gates fixed or replaced to keep your yard secure and your fence looking sharp. Serving Wesley Chapel and nearby communities.",
  bullets=["Broken or rotted pickets and panels replaced","Leaning or loose posts straightened and secured","Gate repair: hinges, latches and sagging gates","Rails and boards reinforced","Staining or painting to refresh the look","Storm damage cleanup and repair"],
  faq=[("Is it worth repairing my fence instead of replacing it?","If the posts are solid, repairing damaged sections is usually much cheaper than replacing the whole fence. I tell you honestly when a section or full replacement makes more sense."),
       ("Can you fix a gate that does not close properly?","Yes. Sagging gates, loose hinges and broken latches are quick repairs that make a big difference."),
       ("Do you repair storm damage?","Yes. After a storm I repair broken boards, damaged panels and leaning posts so your yard is secure again.")],
  related=['deck-repair','wood-rot-repair','painting']),
 dict(slug='appliance-repair', name='Appliance Repair & Replacement', short='Appliance Repair', h1='Appliance Repair & Replacement', icon='appliance.svg', photo=None,
  desc="Appliance repair in Wesley Chapel, FL: dishwashers, garbage disposals, microwaves, ovens, refrigerators, washers and dryers repaired or replaced. Free estimate.",
  lead="Dishwasher not draining, disposal humming, oven not heating or a fridge that stopped making ice? I repair and replace household appliances for homes in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Call or text for a free estimate.",
  bullets=["Dishwasher repair: not draining, not cleaning, leaking door, won't start","Dishwasher replacement: old unit out, new one in on the existing connections","Garbage disposal replacement and jams, leaks and humming units fixed","Over-the-range and built-in microwave repair and installation","Ovens, ranges and cooktops: burners, bake and broil elements, igniters, doors and knobs","Refrigerators: ice makers, door seals, fans, thermostats and drain problems","Washers and dryers: belts, pumps, door latches, hookups and dryer vents","Range hoods and vent fans installed or replaced","Honest advice when a repair is not worth it and replacement makes more sense"],
  more_tag="Appliance repair", more=("Fix it or replace it, <em>honestly</em>",[("🔍","Find the problem first","I check what is actually wrong before I quote a part, so you do not pay for guesses."),("💲","Repair or replace?","If a 15-year-old dishwasher needs a pump and a control board, I tell you a new one may cost about the same and last longer."),("🍽️","Dishwasher repair and installation","Dishwasher not draining, not cleaning, leaking or not starting? I diagnose it and repair it, or install a new one on the existing water, drain and power hookups, level it and test for leaks."),("🔄","New appliance installed","Bought a new dishwasher, disposal, microwave or range? I take out the old one, install the new one and haul the old unit away on request."),("🏷️","Most major brands","Whirlpool, GE, Samsung, LG, Frigidaire, Maytag, KitchenAid, Bosch and other common household brands.")]),
  faq=[("Why is my dishwasher not draining?","Common causes are a clogged filter or drain hose, a blocked garbage disposal connection or a failed drain pump. I check them in that order and tell you what the fix costs before I do it."),
       ("Is it worth repairing an old dishwasher?","It depends on the age and the part. A clogged drain or a worn door seal is a cheap repair. If the pump and control board are both failing on an old unit, a new dishwasher may make more sense, and I tell you honestly which is better."),
       ("How much does appliance repair cost?","Estimates are free. The price depends on the appliance, the problem and the part needed. Text a photo or a short video of the problem and the model number to (656) 231-1836 and I will tell you what to expect."),
       ("Can you replace my garbage disposal?","Yes. I remove the old disposal and install the new one on the existing sink drain and power connection, then test it for leaks. If there is no outlet or switch under the sink, a licensed electrician needs to add it first."),
       ("Do you install new dishwashers?","Yes. I take out the old dishwasher and install the new one on the existing water, drain and power hookups, level it and check for leaks."),
       ("Do you repair refrigerators that are not cooling?","Many cooling problems are caused by a failed fan, a thermostat, a defrost part or dirty coils, and those I can fix. Refrigerant (sealed system) work requires EPA certification, so if the problem is there I tell you honestly and point you to the right specialist."),
       ("Do you work on gas appliances?","I can repair parts like igniters, burners and knobs. I do not run or modify gas lines; new gas connections are done by a licensed gas contractor."),
       ("My appliance is still under warranty. Should I call you?","Call the manufacturer first, because outside repairs can affect the warranty. Once the warranty is over, I am happy to help.")],
  related=['new-kitchen-installation','cabinet-painting-renovation','furniture-assembly']),
 dict(slug='curtain-blind-installation', name='Curtain, Blind & Shade Installation', short='Curtains & Blinds', h1='Curtain, Blind & Shade Installation', icon='curtain.svg', photo=None,
  desc="Curtain rod, blind and shade installation in Wesley Chapel, FL: drapery rods, curtain panels, cordless blinds and roller shades hung level and secure. Free estimate.",
  lead="New curtains, blinds or shades that still sit on the floor in a box? I install curtain rods, drapery hardware, blinds and shades in homes across Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Send a photo of the window for a free estimate.",
  bullets=["Curtain and drapery rods mounted into studs or with the right anchors, level and at the right height","Extra-wide and heavy drapery rods with center supports so they do not sag","Mini blinds, faux wood blinds and cellular shades mounted inside or outside the window frame","Roller shades, Roman shades and cordless blinds installed and adjusted","Vertical blinds and track hardware for sliding glass doors and lanai doors","Curtains and valances hung once the hardware is up, with the length checked at the floor","Old brackets, rods and blinds removed and the holes patched","Blinds shortened or adjusted to fit, where the product allows it","Measuring help before you order, so the blinds and rods you buy actually fit"],
  more_tag="Window treatments", more=("Measured first, <em>hung level</em>",[("📏","Measure before you order","Send me the window and I tell you the size you need, whether the blind should sit inside the frame or outside it, and how high the rod should go to make the window look taller."),("🧱","Right anchors for the wall","Drywall, plaster, block and tile each need different hardware. I find studs where I can and use rated anchors where I cannot, so a heavy curtain does not pull out of the wall."),("🏝️","Built for Florida homes","Wide sliding doors, lanai doors and big windows are common here. I handle the long rods and track blinds that are awkward to do alone."),("🧹","Clean finish","Boxes, packaging and old hardware go with me, and old screw holes are filled so the wall looks finished.")]),
  faq=[("How much does it cost to install blinds or curtain rods?","Estimates are free. The price depends on how many windows there are, how wide they are and what the walls are made of. Text a photo of the window to (656) 231-1836 and I will tell you what to expect."),
       ("Can you install blinds I bought online or at a big-box store?","Yes. Most people do. Bring the blinds as they are, and I install them and adjust the fit. If something arrives the wrong size, I tell you before I start so you can exchange it."),
       ("Can you hang heavy curtains on a long rod?","Yes. Long and heavy rods need a center support and strong mounting points, and I plan the brackets around the studs so the rod stays straight under the weight."),
       ("Do you install motorized shades?","I mount the shade itself and the brackets. I do not do electrical work, so if a motorized shade needs power that is not already there, a licensed electrician adds that part."),
       ("Can you cut or shorten blinds?","Some blinds can be adjusted or shortened and some cannot. I check the product first and tell you what is possible before I touch it."),
       ("Do you hang curtains or only the rod?","Both. I mount the hardware, hang the panels, and check the length so they clear the floor the way you want.")],
  related=['tv-shelf-mounting','picture-hanging','painting']),
 dict(slug='garage-closet-shelving', name='Garage & Closet Shelving', short='Garage & Closet Shelving', h1='Garage & Closet Shelving', icon='shelving.svg', photo=('overhead-garage-storage-rack-installed-ceiling-wesley-chapel.jpg','Overhead garage storage rack installed on the ceiling in Wesley Chapel'), photo_cap='Overhead storage rack installed in a Wesley Chapel garage',
  gallery_h='Overhead garage <em>storage racks</em>', gallery_r='4/3',
  gallery=[('overhead-garage-storage-rack-installed-ceiling-wesley-chapel.jpg','Overhead garage storage rack hung from the ceiling above a garage wall','Overhead rack, front view'),('overhead-garage-storage-rack-ceiling-brackets-angle-view-wesley-chapel.jpg','Overhead garage storage rack with ceiling brackets and wire shelf seen from below','Ceiling brackets and wire deck')],
  desc="Garage shelving, overhead storage racks and closet shelving installed in Wesley Chapel, FL. Wall-mounted, ceiling-mounted and custom wood shelves. Free estimate.",
  lead="A garage you cannot park in and a closet where nothing is easy to find? I install garage shelving, overhead racks, workbenches and closet shelving for homes in Wesley Chapel and northern Tampa Bay. Send a photo of the space and I will give you a free estimate.",
  bullets=["Wall-mounted garage shelving and track systems anchored into block, studs or concrete","Overhead ceiling racks hung from the framing, with the weight limit checked","Heavy-duty freestanding shelving units assembled, leveled and anchored to the wall","Workbenches and tool walls built or assembled to fit the space","Wire and wood closet shelving installed, including new rods and extra shelves","Pantry and laundry-room shelves, hooks and storage rails","Bike, ladder, hose and sports-gear hooks and racks","Layout planned around the car doors, the water heater and the electrical panel","Old shelves taken down and the wall patched before the new ones go up"],
  more_tag="Garage & closet storage", more=("Storage that <em>stays on the wall</em>",[("🧱","Anchored into the right thing","Florida garages are mostly concrete block, and closets are drywall. I use masonry anchors in block and find studs in drywall, so full shelves stay up."),("⚖️","Weight planned honestly","Overhead racks and long shelves only work if the framing holds the load. I check what they are fixed to and tell you the realistic weight before I hang anything."),("🚗","Planned around how you use it","Car doors, the water heater, the electrical panel and the garage door track all need clearance. I lay out the shelving so nothing blocks them."),("📦","Your products or mine","Bring shelves you already bought, or tell me what you want and I help you pick a system that fits the space.")]),
  faq=[("How much does garage shelving installation cost?","Estimates are free. The price depends on the size of the space, the type of shelving and the wall it goes on. Text a photo of the garage to (656) 231-1836 and I will give you a clear number."),
       ("Can you hang shelves on concrete block garage walls?","Yes. Block walls need masonry drilling and the right anchors. It takes longer than drywall, and I price it that way."),
       ("Can you install overhead garage storage?","Yes, when the ceiling framing can carry it. I find the joists or trusses, install the rack to the manufacturer's instructions and tell you the weight it is rated for."),
       ("Do you build custom closet shelves?","I install wire and wood shelving systems and can cut and mount simple custom wood shelves. For full custom closet cabinetry, I tell you honestly if a specialist is a better fit."),
       ("Can you assemble the shelving I bought?","Yes. I assemble, level and anchor garage and closet units, and haul away the boxes if you want."),
       ("Do you move the things off the shelves?","I install the shelving and leave the space clear for you. Moving and sorting your belongings is up to you, but I work around them where I can.")],
  related=['furniture-assembly','drywall-repair','door-installation']),
 dict(slug='grab-bars-handrails-ramps', name='Grab Bars, Handrails & Ramps', short='Grab Bars & Ramps', h1='Grab Bars, Handrails & Ramps', icon='grabbar.svg', photo=None,
  desc="Grab bar, handrail and small ramp installation in Wesley Chapel, FL for bathrooms, stairs and entrances. Safe for seniors and aging in place. Free estimate.",
  lead="Making a home safer for a parent, a grandparent or yourself does not need a big remodel. I install grab bars, handrails and small ramps in bathrooms, hallways, stairs and entrances in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Call or text for a free estimate.",
  bullets=["Grab bars installed in showers, tubs and next to toilets, fixed into studs or blocking, not just into tile","Handrails on interior and exterior stairs, mounted solid and at a comfortable height","Handrail repair and tightening where an old railing has loosened","Threshold ramps and small entry ramps assembled and anchored in place","Portable and modular aluminum ramps set up for steps, doorways and lanai doors","Non-slip treads and stair edging installed on steps","Raised toilet seats, shower seats and bathroom safety fixtures mounted","A walk-through of the home, so the safety fixes are in the places that matter","Before and after photos for families who are helping from out of town"],
  more_tag="Aging in place", more=("Safe for the person who <em>uses it every day</em>",[("🛁","Bathroom grab bars done properly","A grab bar must hold a person's full weight, so it needs a solid mounting point. I find the studs or add blocking, and I use rated anchors where that is not possible."),("🪜","Handrails you can trust","I set the height and the end returns so the rail is comfortable to hold and does not catch clothing, and I fix it to the framing."),("♿","Ramps that match the rise","A comfortable ramp is long and gentle: about one foot of ramp for every inch of rise is a common guideline. I tell you honestly what fits the space before I build anything."),("👨‍👩‍👧","Works with the family","I am happy to talk to the adult children, a senior move manager or a caregiver, and I explain every step in plain language.")]),
  faq=[("How much does it cost to install a grab bar?","Estimates are free. The price depends on how many bars there are, the wall they go on and whether blocking has to be added. Text a photo of the bathroom to (656) 231-1836 and I will give you a clear number."),
       ("Can you install a grab bar in a tile shower?","Yes. I look for a stud behind the tile and drill with the right bit, or use a rated anchor made for tile walls. I will not put a grab bar on a spot that cannot hold it."),
       ("Do you build wheelchair ramps?","I install small threshold and entry ramps and set up modular aluminum ramps. Longer or permanent ramps can need plans and a permit, and I tell you honestly when a job needs a contractor or an inspection."),
       ("What height should a grab bar be?","Bars are commonly installed about 33 to 36 inches above the floor, but the best position depends on the person using it and the layout. I can walk through it with you or with an occupational therapist's advice."),
       ("Can you help with other safety fixes?","Yes. Non-slip stair treads, loose railings, a wobbly step and similar repairs are all things I can fix during the same visit."),
       ("Are you a medical equipment supplier?","No. I install the equipment you or your care team choose and I can help you pick sizes and positions. For medical advice, ask a doctor or an occupational therapist.")],
  related=['door-installation','flooring-installation','furniture-assembly']),
 dict(slug='carpentry', name='Carpentry', short='Carpentry', h1='Carpenter Handyman Services', icon='trim.svg',
  photo=('built-in-wood-shelving-green-cabinets-butcher-block-led-wesley-chapel.jpg','Built-in wood shelving with LED lighting between green cabinets and a butcher block counter'), photo_cap='Real job photo: built-in shelving with LED lighting',
  gallery_h='Recent <em>carpentry jobs</em>', gallery_r='4/3', gallery=[('porch-platform-new-railing-posts-balusters-wesley-chapel.jpg','New porch platform with railing, posts and balusters','New Porch Railing'),('porch-new-pressure-treated-deck-boards-posts-wesley-chapel.jpg','New pressure-treated deck boards and posts on a porch','New Deck Boards'),('dark-stained-wood-plank-tv-wall-mantel-electric-wesley-chapel.jpg','Dark stained wood plank TV wall with a mantel','Wood Plank Accent Wall'),('new-vinyl-plank-floor-bedroom-white-baseboards-wesley-chapel.jpg','New white baseboards in a bedroom','New Baseboards')],
  desc="Carpenter handyman in Wesley Chapel, FL: trim, baseboards, crown molding, shelving, wood repair and accent walls. Small and mid-size jobs. Free estimate.",
  lead="A carpenter handyman for the wood jobs around your house: trim and baseboards, crown molding, built-in shelving, accent walls, wood repair and porch or deck carpentry. Wesley Chapel and Tampa Bay, one person from estimate to finished job. Send a photo for a free estimate.",
  bullets=["Baseboards, crown molding and door and window casing","Built-in shelving, floating shelves and custom woodwork","Accent walls: slat, shiplap and wood panel walls","Wainscoting, chair rail and decorative wall trim","Rotted trim, fascia, soffit and sill wood repaired and sealed","Deck boards, porch steps and railings repaired or replaced","Wood fence boards and posts replaced","Doors, frames and trim adjusted and re-fitted"],
  more_tag="Carpentry", more=("Why hire a carpenter <em>handyman</em>",[("🔨","Right-sized for your job","Trim, shelves, a wall of wood or a rotted board do not need a big crew. I take small and mid-size carpentry jobs and do them properly."),("🧰","One person, start to finish","I measure, cut, install, fill, caulk and paint. You deal with one person, not a chain of subcontractors."),("📐","Finish carpentry detail","Tight corners, even reveals and clean joints are what separate a finished room from a rough one. I take the time to get them right."),("💧","Florida-ready materials","Humidity and rain are hard on wood. I recommend PVC or treated material where it will get wet and seal and paint exterior wood so the repair lasts.")]),
  faq=[("What carpentry work do you do?","Finish and repair carpentry around the house: baseboards, crown molding, door and window trim, built-in and floating shelves, accent walls, wood rot repair, and deck and porch boards and railings. Send a photo and I will tell you what it needs."),
       ("Why hire a handyman instead of a large contractor?","For small and mid-size jobs it is usually simpler. One person looks at the work, gives you a clear estimate, schedules it and does it, without the overhead of a big company."),
       ("Do you build custom shelving and accent walls?","Yes. I build built-in shelving, floating shelves and slat, shiplap or wood panel accent walls. See my media and accent walls page and my guide on accent wall ideas for what is possible."),
       ("Can you repair rotted wood around windows and doors?","Yes. I cut out the rotted section, replace it with new wood or PVC, then seal and paint it. I also check why the wood rotted so the problem does not come back."),
       ("How do I get a carpentry estimate?","Estimates are free. Send a photo and rough measurements through the form or text (656) 231-1836, and I will give you a clear number before I start.")],
  related=['baseboard-molding-trim','wood-rot-repair','media-accent-walls','deck-repair']),
 dict(slug='siding-repair', name='Siding Repair', short='Siding Repair', h1='Rotten Siding Repair & Replacement', icon='wood.svg', photo=None,
  gallery_h='Exterior <em>trim repair</em>', gallery_r='4/3', gallery=[('torn-vinyl-trim-by-window-before-repair-wesley-chapel.jpg','Torn vinyl trim by a window before repair','Before: Damaged Trim'),('vinyl-trim-by-window-after-repair-wesley-chapel.jpg','Vinyl trim by a window after repair','After: Trim Repaired'),('deck-repair-wesley-chapel.jpg','Before and after repair of rotted wooden steps and railing','Rotted Wood Repaired')],
  desc="Stop moisture damage fast. Siding rot repair, board replacement, caulking and exterior wood repair in Odessa, Wesley Chapel, Riverview, Lutz and Tampa Bay.",
  lead="Soft, swollen or rotted siding repaired before water gets into the wall. I cut out the damage, replace boards or panels, seal the joints and paint to match, in Wesley Chapel, Odessa, Lutz, Riverview and Tampa Bay. Send a photo for a free estimate.",
  bullets=["Rotted wood siding boards cut out and replaced","Swollen or damaged fiber cement (Hardie) boards repaired or replaced","Damaged joints, corner boards and trim around windows and doors","Gaps and cracked caulk sealed so water stays out","Rot at the bottom of the wall, near the ground and around roof edges","Soffit and fascia wood repaired where it meets the siding","New material primed and painted to match the house","The source of the moisture checked, so the repair lasts"],
  more_tag="Siding repair", more=("How I repair <em>rotten siding</em>",[("🔍","Find all the damage","I probe the wood and check around the soft spot. Rot usually goes further than what you can see, so I find the edge before I cut."),("🪚","Cut back to sound material","Rotted siding is removed back to solid wood, and I look at the wall behind it before I close it up."),("🛡️","Seal the water out","New boards or panels go in, joints and edges are sealed and flashing and caulk gaps are fixed, so water does not get back in."),("🎨","Primed and painted","Every cut edge is sealed and the repair is painted to match, which is what makes it last in Florida weather.")]),
  faq=[("Why does siding rot in Florida?","Constant humidity, heavy summer rain and gaps where water gets behind the boards. Siding near the ground, corners and the edges of windows and doors rots first, especially once caulk and paint wear out."),
       ("Do I have to replace all of my siding, or can it be repaired locally?","Most of the time the damage is local and only the rotted boards or panels need to be replaced. If the damage is widespread, I tell you honestly and show you what I found."),
       ("Can you repair damaged Hardie board or fiber cement siding?","Yes. Swollen, cracked or water-damaged fiber cement boards can be repaired or replaced, then sealed and painted. I check what caused the damage first."),
       ("How long does a siding repair take?","A few damaged boards are often done in a day. Larger repairs take longer, and I tell you the schedule when I give you the estimate."),
       ("How do I get a siding repair estimate?","Estimates are free. Send photos of the damage through the form or text (656) 231-1836, and I will tell you what to expect before I come out.")],
  related=['wood-rot-repair','painting','carpentry','window-screen-repair']),
 dict(slug='commercial-handyman', name='Commercial Handyman', short='Commercial', h1='Commercial Handyman & Facility Maintenance', icon='shelving.svg', photo=None,
  desc="Dependable commercial handyman services for offices, retail stores, restaurants and HOAs in Wesley Chapel and Tampa Bay. Drywall, doors, fixtures and maintenance.",
  lead="Repairs and maintenance for offices, shops, restaurants, medical offices, HOAs and rental properties in Wesley Chapel and Tampa Bay. One reliable person for the small jobs that keep a business looking and working right. Call or text for a free estimate.",
  bullets=["Drywall repair and patching in offices and storefronts","Door repair, hardware and door closers","Shelving, signs, TVs and display mounting","Interior painting and touch-ups","Office furniture and fixture assembly","Baseboards, trim and wood repair","Ceiling tile and light fixture replacement (non-electrical work only)","Common-area repairs for HOAs and property managers"],
  more_tag="Commercial", more=("Maintenance without <em>the runaround</em>",[("🏢","Offices and retail","Patch the wall, fix the door, hang the sign, mount the TV. Small repairs that keep a space presentable."),("🍽️","Restaurants and shops","Quick fixes to shelving, doors, trim and fixtures, scheduled so they do not get in the way of customers."),("🏘️","HOAs and properties","Common-area repairs and turnovers for HOAs, property managers and landlords. See also my page for realtors and property managers."),("🗓️","Scheduling that fits","Ask about timing, including before or after business hours, and I will tell you what I can do.")]),
  faq=[("What kinds of businesses do you work with?","Offices, retail stores, restaurants, medical and professional offices, HOAs and rental properties in Wesley Chapel and around Tampa Bay."),
       ("Do you do ongoing maintenance or only one-time jobs?","Both. Many customers call for a list of small repairs at once, and some keep me on call for regular upkeep. Tell me what you need and I will suggest what makes sense."),
       ("Can you work outside business hours?","Ask me. Depending on the job I can schedule around your hours, and I tell you what is possible when we set the visit."),
       ("Do you do electrical or plumbing work?","I handle repairs and installations that do not require a licensed electrician or plumber. If a job needs one, I tell you upfront."),
       ("How do I get an estimate?","Estimates are free. Send a short list of what needs doing, with photos, to (656) 231-1836 or through the form, and I will give you a clear price.")],
  related=['drywall-repair','door-installation','painting','tv-shelf-mounting']),
 dict(slug='wallpaper-installation', name='Wallpaper Installation', short='Wallpaper', h1='Wallpaper Installation Services', icon='painting.svg', photo=None,
  desc="Clean, bubble-free wallpaper installation and removal in Carrollwood, Odessa, Wesley Chapel and Tampa Bay. Accent walls, peel-and-stick, vinyl and traditional.",
  lead="Wallpaper hung straight, matched and bubble-free, and old wallpaper removed. Accent walls and full rooms in Wesley Chapel, Odessa, Carrollwood and across Tampa Bay. Send a photo of the wall and the paper for a free estimate.",
  bullets=["Accent walls and full-room wallpaper installation","Peel-and-stick wallpaper","Vinyl and non-woven wallpaper","Traditional pasted wallpaper","Old wallpaper removed and the wall repaired","Wall prep: patching, smoothing and priming","Pattern layout planned so seams and repeats line up","Clean trimming at corners, ceilings and baseboards"],
  more_tag="Wallpaper", more=("Wallpaper that <em>stays flat</em>",[("🧱","Wall prep first","Holes patched, texture smoothed and the wall primed, so the paper sticks and lies flat."),("📐","Layout planned","The pattern is centered and the seams are placed where they will be least visible."),("🔄","Peel-and-stick or traditional","I hang peel-and-stick, vinyl and traditional pasted wallpaper, and recommend what suits the wall and how long you want it to last."),("🧽","Old paper removed","Old wallpaper taken off, the paste cleaned away and the wall repaired and ready for new paper or paint.")]),
  faq=[("How much does wallpaper installation cost?","Estimates are free. The price depends on the wall size, the type of paper, the pattern and whether old wallpaper has to be removed. Send a photo and the wall measurements to (656) 231-1836 and I will give you a clear number."),
       ("Can you install peel-and-stick wallpaper?","Yes. It needs a clean, smooth wall to hold well, so I prepare the surface first and then hang it straight and flat."),
       ("Can you remove old wallpaper?","Yes. I remove the old paper and paste, repair the wall and prepare it for new wallpaper or paint."),
       ("Do I buy the wallpaper myself?","You can choose and buy the wallpaper. Tell me the pattern and I will tell you how many rolls to get, because the pattern repeat affects how much you need."),
       ("Do you hang wallpaper on accent walls?","Yes. A single accent wall is one of the most common jobs, and it changes a room without redoing the whole space.")],
  related=['painting','drywall-repair','media-accent-walls']),
 dict(slug='baseboard-molding-trim', name='Baseboard, Molding & Trim', short='Baseboard & Trim', h1='Baseboard, Molding & Trim', icon='trim.svg', photo=None, gallery_h='Recent <em>baseboard jobs</em>', gallery_r='4/3', gallery=[('new-vinyl-plank-floor-bedroom-white-baseboards-wesley-chapel.jpg','New vinyl plank floor in a bedroom with white baseboards','New Baseboards, Bedroom'),('new-vinyl-plank-floor-meeting-baseboard-under-window-wesley-chapel.jpg','New vinyl plank floor meeting the baseboard under a window','Floor Meeting Baseboard')],
  desc="Baseboard, crown molding, door casing and trim installation in Wesley Chapel, FL. New trim cut, nailed, caulked and painted. Free estimate.",
  lead="Trim is what makes a room look finished. I install and replace baseboards, crown molding, door and window casing and chair rail in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby, then caulk, fill and paint it. Send a photo for a free estimate.",
  bullets=["New baseboards installed after flooring, with tight corners and clean joints","Old baseboards removed carefully and replaced, with the wall patched behind them","Crown molding installed in living rooms, bedrooms and hallways","Door and window casing replaced or added","Chair rail, picture rail and decorative wall trim","Shoe molding and quarter round to close the gap at the floor","Nail holes filled, joints caulked and the trim painted to match","Water-damaged or swollen baseboards replaced, with the cause checked first","Trim for new flooring, so floor and trim are finished together"],
  more_tag="Trim carpentry", more=("Tight joints, <em>clean lines</em>",[("📐","Measured and cut to fit","Walls are not perfectly square, so I cut each corner to the actual angle. The joint closes instead of leaving a gap that caulk has to hide."),("🎨","Finished, not just nailed up","Nail holes are filled, seams are caulked and the trim is painted, so you do not end up with bare wood waiting for a painter."),("💧","Swollen baseboards checked","Baseboards that bubble or darken can mean moisture behind the wall. I check the cause before I put new trim over it."),("🧱","Works with new floors","Putting in new vinyl plank or laminate? Baseboards and shoe molding go in the same visit, so the job is done in one go.")]),
  faq=[("How much does baseboard installation cost?","Estimates are free. The price depends on how many linear feet there are, the height and style of the trim and whether old baseboards come out first. Text a photo and the room sizes to (656) 231-1836 and I will give you a clear number."),
       ("Do you paint the trim too?","Yes. I fill the nail holes, caulk the seams and paint the trim, and I can paint the walls around it if you want the whole room finished."),
       ("Can you install crown molding?","Yes. Crown molding takes careful cuts at the corners, and I plan the layout so the joints land in the least visible places."),
       ("Can you replace baseboards after new flooring?","Yes. I can install baseboards and shoe molding with the flooring or after it. See my flooring installation service if you need new floors too."),
       ("Can you remove baseboards without damaging the wall?","Usually, yes. Painted baseboards are caulked to the wall, so I cut the seam first and pry gently. Small wall damage is patched before the new trim goes on."),
       ("What materials do you use?","I use primed MDF, finger-joint pine or solid wood, depending on the room and your budget. In bathrooms and other damp areas I recommend PVC trim that does not swell.")],
  related=['flooring-installation','painting','drywall-repair']),
 dict(slug='window-screen-repair', name='Window & Door Screen Repair', short='Screen Repair', h1='Window & Door Screen Repair', icon='screen.svg', photo=None,
  desc="Window and sliding door screen repair in Wesley Chapel, FL: new screen mesh, frames, spline and rollers. Keep the bugs out. Free estimate.",
  lead="Torn screens let in mosquitoes, no-see-ums and flies, and in Florida that is not a small thing. I repair and rescreen window screens, sliding screen doors and small lanai screen panels in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Text a photo for a free estimate.",
  bullets=["Torn or sagging window screens re-meshed in the existing frame","New screen frames made to size when the old frame is bent or broken","Sliding screen doors repaired: new rollers, handles, pulls and mesh","Pet-resistant and heavy-duty screen mesh available","Solar and sun-control screen mesh for hot, bright windows","Screened door repairs: closers, latches, hinges and spline replaced","Small lanai screen panels and doors re-screened or repaired","Screens taken out, repaired and put back, so you do not have to carry them","Several screens done in one visit, to keep the price low"],
  more_tag="Screen repair", more=("Bugs out, <em>air in</em>",[("🪲","Right mesh for the job","Standard fiberglass, pet-resistant or sun-control mesh: I help you choose what fits the window and what you want it to do."),("🔩","Frame and parts replaced","A re-meshed screen in a bent frame will not last. I replace worn rollers, corners and handles so the screen works again."),("🏠","Whole house in one visit","Tell me how many screens need work and I can usually do them all in one trip, which keeps the cost per screen down."),("🌴","Honest about pool cages","Re-screening a whole pool cage or lanai enclosure is a specialist job. I fix small panels and doors, and I point you to a screen-enclosure contractor if the whole structure needs work.")]),
  faq=[("How much does it cost to fix a window screen?","Estimates are free. The price depends on how many screens there are, their size and whether the frame can be reused. Text a photo of the damage to (656) 231-1836 and I will tell you what to expect."),
       ("Can you repair a sliding screen door?","Yes. Rollers, handles, pulls and torn mesh are the usual problems, and most are repaired on the spot."),
       ("Can you screen a whole lanai or pool cage?","I repair small panels, doors and sections. Re-screening an entire pool cage or enclosure is a specialist job, and I tell you honestly if that is what you need."),
       ("Can you make screens pet-resistant?","Yes. Pet-resistant mesh is much stronger than standard fiberglass and handles claws far better."),
       ("Do I need to take the screens off myself?","No. I can remove the screens, repair them and put them back. Or you can hand them over, if you prefer."),
       ("Can you do screens for the whole house?","Yes. If many screens are torn or sun-damaged, I do them in one visit and can re-mesh them all at the same time.")],
  related=['door-installation','fence-repair','wood-rot-repair']),

 dict(slug='mailbox-replacement-repair', name='Mailbox Replacement & Repair', short='Mailbox Repair', h1='Mailbox Replacement & Repair', icon='mailbox.svg',
  photo=('mailbox-replacement-before-after-wesley-chapel.jpg','Before and after: an old leaning wood mailbox post replaced with a new black mailbox on a new post'), photo_cap='Before and after: mailbox and post replacement',
  yt=('PGRwVl0YwG4','Installing a new mailbox and post in Wesley Chapel, FL','Watch a mailbox installation start to finish'),
  gallery_h='Mailbox <em>before &amp; after</em>', gallery_r='3/4',
  gallery=[('old-leaning-wood-mailbox-post-before-replacement-wesley-chapel.jpg','Old leaning wood mailbox post with a rusted mailbox and a broken door','Before: leaning post, rusted box'),('rotted-mailbox-post-and-damaged-door-before-repair-wesley-chapel.jpg','Close-up of a rotted mailbox post and a damaged mailbox door','Before: rot and a broken door'),('new-black-mailbox-on-new-post-with-mulch-wesley-chapel.jpg','New black mailbox on a new post with fresh mulch around the base','After: new box, new post, fresh mulch')],
  desc="Mailbox replacement and mailbox repair in Wesley Chapel, FL: new curbside mailboxes, leaning or rotted posts, brick and stucco mailboxes, storm and car damage. Free estimate.",
  lead="A leaning post, a rusted box or a door that will not close is more than an eyesore, because the carrier may stop delivering to a mailbox that is damaged or unsafe. I handle mailbox replacement, mailbox repair and mailbox post installation in Wesley Chapel, Land O' Lakes, Zephyrhills and nearby. Text a photo for a free estimate.",
  bullets=["Mailbox replacement: old box off, new USPS-approved box on, set at the correct height","New mailbox post installation in wood, metal or composite, set deep and plumb","Leaning, wobbly or rotted mailbox posts repaired or replaced","Mailbox repair: broken doors, flags, latches and loose or rusted boxes","Mailboxes hit by a car, a mower or a storm, repaired or rebuilt","Brick, block and stucco mailbox repair: cracks, loose caps and crumbling columns","Decorative and custom mailbox posts, matched to your house","House numbers added or replaced, so deliveries and emergency crews find you","Large-capacity and package-friendly mailboxes for homes that get a lot of parcels","Old mailbox and post hauled away, with fresh mulch or pavers around the new base"],
  more_tag="Mailbox work", more=("Straight, solid and <em>delivery-ready</em>",[("📏","Set at the right height","The post office asks for the mail opening to be about 41 to 45 inches above the road and set back roughly 6 to 8 inches from the curb. I measure before I dig, so the carrier can reach the box from the truck."),("📬","The right kind of box","A replacement mailbox for curbside delivery should be a USPS-approved model. I help you pick one in the style and size you like, from classic to large-capacity."),("🪵","A post that stays put","Wet Florida ground rots wood and loosens a shallow post. I set the post deep and plumb, use treated or metal posts where it makes sense and keep the support light enough to give way if a car hits it."),("🏡","Finished like part of the yard","House numbers, a clean base and fresh mulch or pavers. You get a mailbox that looks like it belongs to the house, not a leftover from the last owner.")]),
  faq=[("How much does mailbox replacement cost?","Estimates are free. The price depends on the box you choose, the type of post and whether the old post has to be dug out of concrete. Text a photo of your mailbox to (656) 231-1836 and I will give you a clear number before I start."),
       ("Can you repair a leaning or rotted mailbox post?","Yes. Sometimes a post can be re-set and braced. If the wood is rotted at the base, I replace the post and set the new one deeper and plumb."),
       ("How high should a mailbox be?","The post office recommends that the mail opening sits about 41 to 45 inches above the road surface and about 6 to 8 inches back from the curb or road edge. I check the height and the distance before I set the post."),
       ("Do I need a USPS-approved mailbox?","Yes, a curbside mailbox should be an approved model, and a few have size and door rules. I help you pick one that meets them in a style you like. The mailbox and post belong to you, so you choose the look."),
       ("Can you fix a mailbox that was hit by a car?","Yes. I straighten or replace the box, replace a broken post and re-set it so it is secure again. If the post office or a neighbor was involved, keep the photos for your records."),
       ("Do you repair brick or stucco mailboxes?","I repair cracks, loose caps, small crumbling areas and loose boxes on brick, block and stucco mailbox columns. For a full rebuild of a large masonry structure I tell you honestly if a mason is the better choice."),
       ("Does my HOA need to approve a new mailbox?","Many Wesley Chapel communities have rules on the style and color of mailboxes. Check your HOA guidelines first, and send me the rules or a photo of what is allowed so the new one is approved."),
       ("Can you add house numbers to the mailbox?","Yes. Clear, contrasting numbers on the box or post help carriers, guests and emergency crews. I can add reflective or decorative numbers to match the style of the mailbox.")],
  related=['wood-rot-repair','fence-repair','painting']),
]
# Search-snippet overrides (title / meta description) written for click-through
TD = {
 'siding-repair': ("Rotten Siding Repair & Replacement | Wesley Chapel & Odessa", "Stop moisture damage fast. Siding rot repair, board replacement, caulking and exterior wood repair in Odessa, Wesley Chapel, Riverview, Lutz and Tampa Bay."),
 'commercial-handyman': ("Commercial Handyman Services | Offices, Retail & HOAs", "Dependable commercial handyman for offices, retail, restaurants and HOAs in Wesley Chapel and Tampa Bay. Drywall, doors, fixtures and ongoing maintenance."),
 'wallpaper-installation': ("Wallpaper Installation | Carrollwood, Odessa & Wesley Chapel", "Clean, bubble-free wallpaper installation and removal in Carrollwood, Odessa, Wesley Chapel and Tampa Bay. Accent walls, peel-and-stick, vinyl and traditional."),
 'picture-hanging': ("Picture & Mirror Hanging Services | Heavy Wall Mounting", "Professional picture and heavy mirror hanging in Wesley Chapel and Tampa Bay. Precise leveling, secure stud and drywall anchors and gallery wall installation."),
 'carpentry': ("Carpenter Handyman Wesley Chapel FL | Trim & Wood Repair", "Carpenter handyman in Wesley Chapel, FL: trim, baseboards, crown molding, shelving, wood repair and accent walls. Small and mid-size jobs. Free estimate."),
 'drywall-repair': ("Drywall Repair Wesley Chapel FL – Holes, Cracks, Water Damage", "Drywall repair in Wesley Chapel, FL: holes, cracks, water damage and texture matching, smooth and paint-ready. Free estimate: (656) 231-1836."),
 'wood-rot-repair': ("Wood Rot Repair Wesley Chapel FL – Sills, Siding, Trim, Posts", "Rotted wood repair in Wesley Chapel and Tampa Bay: window sills, siding, trim, posts and steps repaired, sealed and painted. Free estimate: (656) 231-1836."),
 'painting': ("Interior & Exterior Painting Wesley Chapel FL | Free Estimate", "Interior and exterior painting in Wesley Chapel, FL: walls, ceilings, trim and doors with careful prep. Free estimate from a local handyman: (656) 231-1836."),
 'cabinet-painting-renovation': ("Cabinet Painting Wesley Chapel FL – Refresh Your Kitchen", "Cabinet painting and renovation in Wesley Chapel, FL: a new kitchen look without replacing everything. Real before and after photos. Call (656) 231-1836."),
 'new-kitchen-installation': ("Kitchen Cabinet & Countertop Installation Wesley Chapel FL", "New kitchen installation in Wesley Chapel, FL: cabinets, countertops, backsplash and finishing. Clear estimate before work starts: (656) 231-1836."),
 'hurricane-shutters': ("Hurricane Shutter Installation Wesley Chapel FL | Free Estimate", "Hurricane shutter installation in Wesley Chapel, FL: roll-down, accordion and motorized shutters. Get ready before storm season: (656) 231-1836."),
 'deck-repair': ("Deck Repair Wesley Chapel FL – Boards, Railings, Stairs", "Deck and porch repair in Wesley Chapel, FL: new boards, loose railings, stairs and posts, plus staining and sealing. Free estimate: (656) 231-1836."),
 'fence-repair': ("Fence Repair Wesley Chapel FL – Pickets, Posts, Gates", "Fence repair in Wesley Chapel, FL: broken pickets, leaning posts and damaged gates fixed fast. Send photos for a free estimate: (656) 231-1836."),
 'furniture-assembly': ("Furniture Assembly Service Wesley Chapel FL – IKEA & More", "Furniture assembly in Wesley Chapel, FL: IKEA, Wayfair, Amazon and Costco beds, dressers and desks built right and anchored. Free estimate: (656) 231-1836."),
 'door-installation': ("Door Repair & Installation Handyman | Wesley Chapel FL", "Door repair and installation in Wesley Chapel and Tampa Bay: sticking doors, hinges, frames, locks, weatherstripping and new doors. Free estimate."),
 'christmas-light-installation': ("Christmas Light Installation Tampa Bay & Wesley Chapel FL – Install, Takedown & Storage", "Christmas light installation in Tampa Bay, Wesley Chapel, Land O' Lakes and Zephyrhills: C9 roofline lights, $7 per foot, installed, taken down in January and stored. The lights are yours."),
 'christmas-light-installation-land-o-lakes': ("Christmas Light Installation Land O' Lakes FL | Install, Takedown & Storage", "Christmas light installation in Land O' Lakes, FL: C9 lights cut to fit, installed, taken down in January and stored. Free estimate: (656) 231-1836."),
 'tv-shelf-mounting': ("TV Mounting Wesley Chapel FL – Any Size, Over Fireplace, Hidden Wires", "TV mounting in Wesley Chapel, FL: 43 to 98 inch TVs, over fireplaces, lanai walls, hidden wires. Shelves and curtain rods too. Free estimate: (656) 231-1836."),
 'flooring-installation': ("Flooring Installation Wesley Chapel FL – Vinyl Plank & Laminate", "Flooring installation in Wesley Chapel, FL: vinyl plank and laminate floors with baseboards and transitions. Free estimate: (656) 231-1836."),
 'appliance-repair': ("Appliance Repair Wesley Chapel FL – Dishwasher, Disposal, Oven, Fridge", "Appliance repair in Wesley Chapel, FL: dishwashers, garbage disposals, microwaves, ovens, refrigerators, washers and dryers repaired or replaced. Free estimate: (656) 231-1836."),
 'curtain-blind-installation': ("Curtain & Blind Installation Wesley Chapel FL – Rods, Shades, Drapes", "Curtain rod, blind and shade installation in Wesley Chapel, FL: drapery rods, cordless blinds and roller shades hung level. Free estimate: (656) 231-1836."),
 'garage-closet-shelving': ("Garage & Closet Shelving Wesley Chapel FL – Overhead Racks, Wall Shelves", "Garage shelving, overhead racks and closet shelving installed in Wesley Chapel, FL. Block, stud and ceiling-anchored. Free estimate: (656) 231-1836."),
 'grab-bars-handrails-ramps': ("Grab Bar & Handrail Installation Wesley Chapel FL – Small Ramps", "Grab bars, handrails and small ramps installed in Wesley Chapel, FL for bathrooms, stairs and entrances. Aging in place. Free estimate: (656) 231-1836."),
 'baseboard-molding-trim': ("Baseboard & Trim Installation Wesley Chapel FL – Crown, Casing, Molding", "Baseboard, crown molding and trim installation in Wesley Chapel, FL. Cut, nailed, caulked and painted. Free estimate: (656) 231-1836."),
 'window-screen-repair': ("Window & Door Screen Repair Wesley Chapel FL – Sliding Screens, Re-Screening", "Window and sliding door screen repair in Wesley Chapel, FL: new mesh, frames, rollers and spline. Free estimate: (656) 231-1836."),
 'mailbox-replacement-repair': ("Mailbox Replacement & Repair Wesley Chapel FL – New Mailbox, Post Repair", "Mailbox replacement and repair in Wesley Chapel, FL: new mailboxes, leaning or rotted posts, brick and stucco mailboxes, storm damage. Free estimate: (656) 231-1836."),
 'leather-vinyl-repair': ("Leather & Vinyl Repair Wesley Chapel FL – Recliners, Sofas, Trim", "Leather and vinyl repair in Wesley Chapel, FL: cracks, tears and peeling on recliners, sofas and trim. Before and after photos. Free estimate."),
}
for _s in S:
    if _s['slug'] in TD: _s['title'], _s['desc'] = TD[_s['slug']]
BY = {s['slug']: s for s in S}

GBP_URL = 'https://www.google.com/maps?cid=9147118600077160401'
def biz(area=None):
    """Full LocalBusiness entity used across the site (structured data for search engines and AI assistants)."""
    b = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":DOMAIN+"/#business",
         "name":"Andrew Handyman Services","url":DOMAIN+"/","telephone":"+1-656-231-1836",
         "description":"Handyman services in Wesley Chapel, FL and the northern Tampa Bay area: TV and shelf mounting, media and accent walls, painting, drywall repair, cabinets and kitchens, decks and fences, furniture assembly, flooring, appliance repair, curtains and blinds, garage and closet shelving, grab bars, baseboard and trim, screen repair, Christmas light installation and more.",
         "image":DOMAIN+"/images/img-02.jpg","logo":DOMAIN+"/apple-touch-icon.png",
         "address":{"@type":"PostalAddress","addressLocality":"Wesley Chapel","addressRegion":"FL","postalCode":"33544","addressCountry":"US"},
         "areaServed":([{"@type":"City","name":area}] if area else [{"@type":"City","name":a} for a in AREAS]),
         "knowsAbout":[x["name"] for x in S if not x.get("hidden")],
         "geo":{"@type":"GeoCoordinates","latitude":28.1835,"longitude":-82.3643},"hasMap":GBP_URL,"sameAs":[GBP_URL,"https://share.google/M3UsYRjfswcYytOnC","https://www.instagram.com/andrew_vd83/"]}
    return b

def esc(t): return html.escape(t, quote=True)

def low(t): return t.replace('Christmas','Christmas_').replace('TV','TV_').lower().replace('christmas_','Christmas').replace('tv_','TV')

ICON = lambda s: f"/images/services/{s['icon']}"

def nav_html():
    VIS = [x for x in S if not x.get('hidden')]
    mobloc = ''.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    locitems = ''.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    items = ''.join(f'<a href="/services/{s["slug"]}/"><img src="{ICON(s)}" alt="" width="26" height="26" loading="lazy"><span>{esc(s["name"])}</span></a>' for s in VIS)
    mob = ''.join(f'<a href="/services/{s["slug"]}/">{esc(s["name"])}</a>' for s in VIS)
    return f'''<!-- NAV -->
<nav id="nav">
  <a href="/" class="nav-logo">
    <div class="nav-logo-icon" style="background:none;box-shadow:none;width:44px;height:44px;border-radius:0;overflow:visible;">
      <img src="/images/img-01.png" alt="Andrew Handyman Logo" style="width:44px;height:44px;object-fit:contain;border-radius:0;">
    </div>
    <div class="nav-logo-text">Andrew Handyman<span>Wesley Chapel, FL</span></div>
  </a>
  <ul class="nav-links">
    <li><a href="/">Home</a></li>
    <li><a href="/about/">About</a></li>
    <li class="nav-dd">
      <button type="button" class="nav-dd-toggle" aria-haspopup="true" aria-expanded="false">Services <span class="nav-caret">&#9662;</span></button>
      <div class="nav-dd-menu">{items}</div>
    </li>
    <li class="nav-dd">
      <button type="button" class="nav-dd-toggle" aria-haspopup="true" aria-expanded="false">Locations <span class="nav-caret">&#9662;</span></button>
      <div class="nav-dd-menu nav-dd-loc">{locitems}</div>
    </li>
    <li><a href="/subscription/" class="nav-hl">Subscription</a></li>
    <li><a href="/gift/" class="nav-hl">🎁 Gift</a></li>
    <li><a href="/realtors-property-managers/">For Realtors</a></li>
    <li><a href="/blog/">Blog</a></li>
    <li><a href="/#reviews">Reviews</a></li>
    <li><a href="/faq/">FAQ</a></li>
    <li><a href="tel:{PHONE_TEL}" class="nav-call">📞 {PHONE_DISPLAY}</a></li>
  </ul>
  <button class="nav-burger" aria-label="Open menu" aria-expanded="false" aria-controls="navMobile"><span></span><span></span><span></span></button>
</nav>
<div class="nav-mobile" id="navMobile">
  <div class="nm-list"><a href="/">Home</a><a href="/about/">About</a></div>
  <div class="nm-list">
    <details class="nm-acc"><summary>Services</summary><div class="nm-sub">{mob}</div></details>
    <details class="nm-acc"><summary>Locations</summary><div class="nm-sub">{mobloc}</div></details>
  </div>
  <div class="nm-h">More</div>
  <div class="nm-list"><a href="/subscription/">Handyman Subscription</a><a href="/realtors-property-managers/">For Realtors &amp; Property Managers</a><a href="/gift/">🎁 Gift Certificates</a><a href="/blog/">Blog</a><a href="/#reviews">Reviews</a><a href="/faq/">FAQ</a><a href="/#contact">Service Area &amp; Contact</a></div>
  <a href="tel:{PHONE_TEL}" class="nm-call">📞 Call {PHONE_DISPLAY}</a>
</div>
'''

def footer_html():
    locs_f = ', '.join(f'<a href="/locations/{l["slug"]}/" style="color:inherit">{esc(l["city"].split(",")[0])}</a>' for l in LOCS)
    links = ''.join(f'<li><a href="/services/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in S if not s.get('hidden'))
    return f'''<!-- FOOTER -->
<footer>
  <div class="section-wrap">
    <div class="footer-grid">
      <div>
        <div class="f-brand">Andrew Handyman</div>
        <p class="f-tagline">Your trusted local handyman in Wesley Chapel, FL — quality work, honest pricing, always on time.</p>
        <p class="f-areas">Serving {locs_f} and nearby.</p>
      </div>
      <div>
        <div class="f-h">Services</div>
        <ul class="f-links f-two">{links}</ul>
      </div>
      <div>
        <div class="f-h">Contact</div>
        <div class="f-contact-row">📞 <a href="tel:{PHONE_TEL}" style="color:inherit;text-decoration:none">{PHONE_DISPLAY}</a></div>
        <div class="f-contact-row">📍 Wesley Chapel, FL 33544</div>
        <div class="f-contact-row">🕘 Opens 9 AM Tue–Sat</div>
        <div class="f-contact-row">👤 <a href="/about/" style="color:inherit;text-decoration:none">About Andrew</a></div>
        <div class="f-contact-row">❓ <a href="/faq/" style="color:inherit;text-decoration:none">FAQ</a></div>
        <div class="f-contact-row">🔎 <a href="/blog/" style="color:inherit;text-decoration:none">Blog &amp; guides</a></div>
        <div class="f-contact-row">🎁 <a href="/gift/" style="color:inherit;text-decoration:none">Gift certificates</a></div>
        <div class="f-contact-row">🔁 <a href="/subscription/" style="color:inherit;text-decoration:none">Handyman subscription</a></div>
        <div class="f-contact-row">🏡 <a href="/realtors-property-managers/" style="color:inherit;text-decoration:none">For realtors &amp; property managers</a></div>
        <div class="f-contact-row">📝 <a href="/posts/" style="color:inherit;text-decoration:none">Recent projects</a></div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 Andrew Handyman Services · Wesley Chapel, Florida</span>
      <a href="https://share.google/M3UsYRjfswcYytOnC" target="_blank" rel="noopener" class="f-badge" style="text-decoration:none">⭐ 4.7 · 28 Google Reviews</a>
    </div>
  </div>
</footer>
<div class="mob-bar"><a href="tel:+16562311836" class="mb-call">📞 Call</a><a href="sms:+16562311836" class="mb-text">💬 Text</a></div>
'''

def head(title, desc, url, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1a3a5c">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Andrew Handyman Services">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/images/img-02.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v={VER}">
{GA_SNIPPET}
{extra}</head>
'''

def page(s):
    url = f'{DOMAIN}/services/{s["slug"]}/'
    city = s.get('city', 'Wesley Chapel')
    title = s.get('title') or f'{s["h1"]} in {city}, FL | Andrew Handyman Services'
    ld = {"@context":"https://schema.org","@type":"Service","name":f'{s["h1"]} in {city}, FL',"serviceType":s['h1'],
          "description":s['desc'],"url":url,
          "provider":{k:v for k,v in biz().items() if k!="@context"},
          "areaServed":[{"@type":"City","name":a} for a in AREAS]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":"Services","item":DOMAIN+"/#services"},
        {"@type":"ListItem","position":3,"name":s['h1'],"item":url}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(bc)}</script>\n'
    bullets = ''.join(f'<li><span class="sp-check"></span><span>{esc(b)}</span></li>' for b in s['bullets'])
    if s['photo']:
        f, alt = s['photo']
        side = f'<figure class="sp-photo"><img src="/images/{f}" alt="{esc(alt)}" loading="lazy"><figcaption>{esc(s.get("photo_cap","Real job photo — before &amp; after"))}</figcaption></figure>'
    else:
        side = f'<div class="sp-side-card"><img src="{ICON(s)}" alt="" width="96" height="96"><h3>Free estimate</h3><p>Tell me what you need and I will get back to you within a few hours.</p><a class="btn-cta" href="/#home">Request an estimate</a><a class="sp-call" href="tel:{PHONE_TEL}">or call {PHONE_DISPLAY}</a></div>'
    if s['slug']=='christmas-light-installation':
        s = dict(s, faq=list(BL.FAQ)+[x for x in s['faq'] if x[0].startswith('Do you also serve')])
        extra += '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in s['faq']]})+'</script>\n'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in s['faq'])
    rel = ''.join(f'<a href="/services/{r}/" class="svc-card"><div class="svc-emoji"><img src="{ICON(BY[r])}" alt="" width="62" height="62" loading="lazy"></div><div class="svc-name">{esc(BY[r]["name"])}</div><span class="svc-more">Learn more →</span></a>' for r in s['related'])
    sshort = s['h1'] if s.get('city') else s['short']
    par = BY.get(s.get('parent'))
    crumb_parent = f'<a href="/services/{par["slug"]}/">{esc(par["short"])}</a> <span>›</span> ' if par else ''
    more = ''
    a_why, a_area, a_rel = ' sp-alt', '', ' sp-alt'
    if s.get('more'):
        mt, cards = s['more']
        mc = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{ic}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for ic,t,p in cards)
        more = f'<section class="sp-sec sp-alt"><div class="section-wrap"><div class="reveal"><div class="section-tag">{esc(s.get("more_tag","Details"))}</div><h2 class="section-title">{mt}</h2></div><div class="sp-why">{mc}</div></div></section>\n'
        a_why, a_area, a_rel = '', ' sp-alt', ''
    galsec = ''
    if s.get('gallery') or s.get('yt'):
        items = ''.join(f'<figure class="sp-gal-item reveal"><img src="/images/{f}" alt="{esc(a)}" width="1200" height="900" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for f,a,c in s.get('gallery',[]))
        vid = ''
        if s.get('video'):
            vu, vp, va, vc = s['video']
            vid = f'<figure class="sp-vid reveal"><video src="{vu}" poster="{vp}" muted loop playsinline controls preload="none" aria-label="{esc(va)}"></video><figcaption>{esc(vc)}</figcaption></figure>'
        _yts = s.get('yt') or []
        if _yts and isinstance(_yts[0], str): _yts = [_yts]
        for yid, yt_title, yc in _yts:
            vid += f'<figure class="sp-vid sp-yt reveal"><iframe src="https://www.youtube-nocookie.com/embed/{yid}" title="{esc(yt_title)}" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe><figcaption>{esc(yc)}</figcaption></figure>'
        galsec = f'<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Real jobs</div><h2 class="section-title">{s.get("gallery_h","Recent TV &amp; <em>media walls</em>")}</h2></div>{('<div class="sp-gal" style="--r:'+s.get("gallery_r","3/4")+'">'+items+'</div>') if items else ''}{vid}</div></section>'
        if s.get('more'): a_why, a_area, a_rel = ' sp-alt', '', ' sp-alt'
    areas_l = ', '.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    art = MD.ARTICLE.replace('{areas}', areas_l) if s.get('article') else ''
    estform = MD.FORM.replace('{PHONE_TEL}', PHONE_TEL).replace('{PHONE_DISPLAY}', PHONE_DISPLAY) if s.get('article') else ''
    guide = ''
    if s['slug']=='christmas-light-installation':
        toc = ''.join(f'<a href="#{i}">{esc(tt)}</a>' for i,tt in BL.TOC)
        gbody = BL.BODY.replace('{toc}', toc).replace('{calc}', BL.CALC)
        guide = f'''<section class="sp-sec sp-alt" id="guide"><div class="section-wrap"><article class="post">
<div class="section-tag">Complete guide</div>
<h2 class="section-title" style="margin-top:.2rem">Which Christmas lights are right for <em>your house?</em></h2>
<figure class="post-fig post-hero"><img src="/images/blog/{BL.HERO}" alt="{esc(BL.HERO_ALT)}" width="1400" height="1054" loading="lazy"></figure>
{gbody}</article></div></section>
'''
    elif s['slug'].startswith('christmas-light-installation'):
        guide = '<section class="sp-sec"><div class="section-wrap"><a class="post-card post-card-s" href="/services/christmas-light-installation/#guide"><div><span class="section-tag">Guide</span><h2>Not sure which lights to choose?</h2><p>Compare store-bought, permanent and professional C9 lights, see real jobs and use the cost calculator.</p><span class="svc-more">Read the complete guide →</span></div></a></div></section>\n'
    xprice = ''; xrev = ''
    if s['slug'].startswith('christmas-light-installation'):
        calc_href = '#costcalc' if s['slug']=='christmas-light-installation' else '/services/christmas-light-installation/#costcalc'
        shield = '<svg viewBox="0 0 64 64" width="64" height="64" aria-hidden="true"><path d="M32 4 8 13v17c0 15 10 26 24 30 14-4 24-15 24-30V13L32 4z" fill="#1e3a5f"/><path d="M32 9 13 16v14c0 12 8 21 19 25 11-4 19-13 19-25V16L32 9z" fill="none" stroke="#e3b341" stroke-width="2"/><path d="M22 32l7 7 13-14" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        xprice = f'''<section class="sp-sec"><div class="section-wrap">
<div class="xp-guar reveal"><div class="xp-shield">{shield}</div><div><h2>4-year guarantee on every bulb</h2><p>If a bulb burns out in the first 4 years, I replace it at no charge. Fully insured, so your home and your lights are protected.</p></div><div class="xp-badges"><span>100% bulb guarantee</span><span>Fully insured</span><span>4.8 ★ · 50 reviews</span></div></div>
<div class="reveal" style="margin-top:2.4rem"><div class="section-tag">How it works</div><h2 class="section-title">Installed, taken down, <em>stored until next year</em></h2></div>
<div class="xp-steps reveal"><div class="xp-step"><b>1</b><h3>We install</h3><p>Lights cut to fit your roofline and clipped on neatly, usually in one day.</p></div><div class="xp-step"><b>2</b><h3>We take down</h3><p>In January everything comes down. Nothing is left on your roof.</p></div><div class="xp-step"><b>3</b><h3>We store</h3><p>Your lights wait for you until next season, so there is nothing to keep in your garage.</p></div></div>
<div class="reveal" style="margin-top:2.4rem"><div class="section-tag">Pricing</div><h2 class="section-title">Simple pricing, <em>no surprises</em></h2></div>
<div class="xp-grid reveal">
<div class="xp-card"><span class="xp-big">$7</span><span class="xp-unit">per linear foot, first season</span><p>Professional C9 lights, installation, January takedown and free storage all included. The lights are yours.</p></div>
<div class="xp-card"><span class="xp-big">from $700</span><span class="xp-unit">typical home, whole roofline</span><p>A typical home with a full roofline and front facade starts at about $700. Minimum order $400.</p></div>
<div class="xp-card xp-hi"><span class="xp-big">$5</span><span class="xp-unit">per foot, next year</span><p>Your lights are already yours and in storage, so putting them back up next season costs only $5 per foot.</p></div>
</div>
<p class="xp-note reveal"><b>Book early.</b> December dates fill up fast, and a free estimate only takes a quick photo of the house. <a href="{calc_href}">Calculate your price</a> or <a href="sms:{PHONE_TEL}">text a photo to {PHONE_DISPLAY}</a>.</p>
</div></section>
'''
        xrev = '''<section class="sp-sec sp-alt"><div class="section-wrap"><div class="reveal"><div class="section-tag">Reviews</div><h2 class="section-title">50 reviews on Google, Facebook, <em>Yelp and Thumbtack</em></h2></div>
<div class="xp-rate reveal"><span class="xp-stars">★★★★★</span><b>4.8</b><span>average rating · 28 of the reviews are on Google</span></div>
<div class="xp-revs">
<div class="xp-rev reveal"><div class="xp-stars">★★★★★</div><p>Andrew hung our lights, did an amazing job. 5 stars.</p><b>Mike B</b><span>Christmas lights · Google review</span></div>
<div class="xp-rev reveal"><div class="xp-stars">★★★★★</div><p>Andrew was incredible! Fast response, reasonable priced and fixed everything we needed! We will absolutely use him again!!</p><b>Susan Cline</b><span>Home repairs · Google review</span></div>
<div class="xp-rev reveal"><div class="xp-stars">★★★★★</div><p>Andrew removed my old cabinets and put in new ones along with a new Formica countertop and sink / faucet. He is polite, honest, and his fees are very reasonable. I highly recommend him.</p><b>Joseph Gabriella</b><span>Cabinets &amp; countertop · Google review</span></div>
</div>
<p class="xp-note xp-note-b reveal"><a href="/#reviews">Read all reviews</a> · <a href="https://share.google/M3UsYRjfswcYytOnC" target="_blank" rel="noopener">See them on Google</a></p>
</div></section>
'''
    chips = ''.join(f'<span class="area-chip">{esc(a)}</span>' for a in AREAS)
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero{' sp-hero-xmas' if s['slug'].startswith('christmas-light-installation') else ''}"{" style=\"background-image:linear-gradient(90deg,#050a14 0%,#050a14 33%,rgba(5,10,20,.55) 48%,rgba(5,10,20,0) 64%),url('/images/blog/c9-two-story-bright.jpg')\"" if s['slug'].startswith('christmas-light-installation') else ''} >
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/#services">Services</a> <span>›</span> {crumb_parent}{esc(s["short"])}</div>
      <h1 class="sp-h1">{esc(s["h1"])} in <em>{"Tampa Bay, FL" if s["slug"]=="christmas-light-installation" else esc(city)+", FL"}</em></h1>
      {'<p class="sp-towns">Wesley Chapel · Land O&#39; Lakes · Zephyrhills</p>' if s["slug"]=="christmas-light-installation" else ''}
      <p class="sp-lead">{esc(s["lead"])}</p>
      <div class="sp-actions">
        <a class="btn-cta" href="/#home">Get a free estimate</a>
        <a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text to book</a>
      </div>
      <a class="sp-rating" href="https://share.google/M3UsYRjfswcYytOnC" target="_blank" rel="noopener">⭐ 4.7 · 28 Google Reviews</a>
    </div>
    <div class="sp-hero-icon"><img src="{ICON(s)}" alt="{esc(s["h1"])}" width="150" height="150"></div>
  </div>
</section>

<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">What I do</div>
      <h2 class="section-title">{esc(s["h1"])} <em>done right</em></h2>
      <ul class="sp-list">{bullets}</ul>
      <p class="sp-note">Every job starts with a clear estimate, so you know the price before work begins.</p>
    </div>
    <div class="reveal">{side}</div>
  </div>
</section>

{xprice}{art}{guide}{more}{galsec}{xrev}{estform}<section class="sp-sec{a_why}">
  <div class="section-wrap">
    <div class="reveal">
      <div class="section-tag">Why Andrew</div>
      <h2 class="section-title">A local handyman you can <em>count on</em></h2>
    </div>
    <div class="sp-why">
      <div class="sp-why-card reveal"><div class="wc-icon">📍</div><b>Locally based</b><p>I live in Wesley Chapel, so response is fast and travel is short.</p></div>
      <div class="sp-why-card reveal d1"><div class="wc-icon">💬</div><b>Honest estimates</b><p>Clear pricing before the work starts. No surprises on the final bill.</p></div>
      <div class="sp-why-card reveal d2"><div class="wc-icon">🕘</div><b>On time, every time</b><p>I show up when I say I will and respect your schedule.</p></div>
      <div class="sp-why-card reveal d3"><div class="wc-icon">✨</div><b>Clean &amp; careful</b><p>Your home is treated like my own, with tidy work and a clean finish.</p></div>
    </div>
  </div>
</section>

<section class="sp-sec{a_area}">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">Service area</div>
      <h2 class="section-title">{esc(sshort)} near <em>you</em></h2>
      <p class="sp-p">{esc(s.get('area_note',''))} Andrew Handyman Services is based in Wesley Chapel and provides {esc(low(sshort))} in {esc(city)} and across the northern Tampa Bay area, including {AREAS_TXT} and nearby neighborhoods.</p>
      <div class="area-chips">{chips}</div>
      <p class="sp-p">Not sure if I cover your address? Call or text {PHONE_DISPLAY} and I will let you know.</p>
    </div>
    <div class="reveal">
      <div class="section-tag">Questions</div>
      <h2 class="section-title">Good to <em>know</em></h2>
      <div class="sp-faq">{faq}</div>
    </div>
  </div>
</section>

{svc_local_block(s['slug'])}
{guides_block(LK.SERVICE_GUIDES.get(s['slug'], []))}
{('<section class="rl-banner"><div class="section-wrap"><b>Wondering what TV mounting costs?</b> <a href="/tv-mounting-cost-calculator/">Try the TV mounting cost calculator →</a></div></section>' if s['slug']=='tv-shelf-mounting' else '')}
<section class="rl-banner"><div class="section-wrap"><b>Realtor, property manager or senior move agency?</b> <a href="/realtors-property-managers/">See move-in, move-out and turnover repairs →</a></div></section>
<section class="sp-sec{a_rel}">
  <div class="section-wrap">
    <div class="reveal">
      <div class="section-tag">More services</div>
      <h2 class="section-title">Related <em>services</em></h2>
    </div>
    <div class="sp-related">{rel}</div>
  </div>
</section>

<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Ready for {esc(low(sshort))}?</h2>
    <p class="cta-text">Send a quick request or call. I will get back to you fast with a clear estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>

{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, s['desc'], url, extra) + body


FAQ = [
 ("About Andrew & my service", [
  ("Who is Andrew Handyman Services?","I am Andrew, a local handyman based in Wesley Chapel, FL. I help homeowners with repairs, painting, mounting, remodeling and seasonal projects like Christmas lights. Every job is handled by me personally."),
  ("Which areas do you serve?","Wesley Chapel, Land O' Lakes, Zephyrhills, Dade City, New Tampa, Lutz, Odessa and nearby neighborhoods. If you are not sure whether I cover your address, call or text (656) 231-1836."),
  ("What services do you offer?","TV, shelf and curtain rod mounting, drywall repair, wood rot and damage repair, interior and exterior painting, cabinet painting and renovation, new kitchen installation, hurricane shutters, media and accent walls, deck repair, fence repair and Christmas light installation."),
  ("What are your hours?","I open at 9 AM, Tuesday through Saturday. You can send a request through the website or text me at any time, and I will get back to you as soon as I can."),
 ]),
 ("Estimates & booking", [
  ("Is the estimate really free?","Yes. Estimates are free, and you get a clear price before any work starts, so there are no surprises on the final bill."),
  ("How do I book?","Fill in the form at the top of the home page, call or text (656) 231-1836. I usually get back to you within a few hours."),
  ("Can I send photos of the job?","Yes. The request form has a photo upload, and you can also text photos to (656) 231-1836. Photos help me give you a more accurate estimate."),
  ("Do you give prices over the phone or online?","Most jobs are priced after a few details and a photo, because every home is different, and the estimate is free. TV mounting is the exception: the TV mounting cost calculator on this site gives you a price in seconds, and I confirm it before any work starts."),
  ("Do I need to buy the materials myself?","It depends on the job. You can pick your own materials, such as a TV mount, paint or cabinets, or I can recommend and supply them. Either way I tell you everything in the estimate before work starts."),
  ("How long will my job take?","Small jobs such as a TV mount or a drywall patch are often done in a few hours. Larger jobs such as cabinets, kitchens or media walls take longer, and I give you a timeline in the estimate."),
 ]),
 ("Repairs & installations", [
  ("Can you mount a TV on any wall and hide the wires?","I mount TVs of all sizes on drywall, brick and stone, including above a fireplace and on a lanai. I hide cords in a cord cover or route them behind the wall with a cable pass-through kit. I do not install new outlets."),
  ("Will a drywall repair be visible afterwards?","I match the texture and prime the repair so it blends in. I can also paint the wall so the repair disappears completely."),
  ("Do you repair rotted wood or replace it?","Small damaged spots can often be repaired. When the wood is too far gone I replace the board. I show you what I find and explain which option makes sense."),
  ("Is painting my cabinets better than replacing them?","If your cabinet boxes are solid, painting or renovating is usually far less expensive and still changes the whole look of the room. I will tell you honestly if replacement is the better choice."),
  ("Is it worth repairing my fence or deck instead of replacing it?","If the posts and frame are solid, repairing damaged sections is usually much cheaper than replacing everything. I tell you honestly when a section or a full replacement makes more sense."),
  ("Do hurricane shutters need a permit?","Shutter projects often do. I walk you through what applies to your address before we start. Atlantic hurricane season runs June 1 to November 30, so booking early gives you the most choice."),
  ("Can you build a media or accent wall to my own design?","Yes. Bring a photo or an idea and I will tell you what is possible and give you a clear estimate. I can also mount the TV as part of the wall."),
 ]),
 ("Christmas light installation", [
  ("Who owns the Christmas lights?","You do. Unlike companies that rent lights and take them back, the lights we install are yours, and we store them for you after take-down."),
  ("What does the Christmas light service include?","Professional C9 lights in any color, cut to fit your home and installed, with no leftover pieces, no tangled strands and no ladder work for you. In January I take the lights down and store them until the next season."),
  ("Can I choose the colors?","Yes. Warm white, cool white, multicolor or any color mix that you like."),
 ]),
 ("Licenses, trust & reviews", [
  ("Do you do electrical or plumbing work?","No. Work that legally requires a licensed electrician or plumber is not part of my service. I can tell you what to line up with a licensed professional so your project stays on schedule."),
  ("Where can I read reviews?","On Google (4.7 stars, 28 reviews), Facebook, Yelp and Thumbtack. All 50 reviews from the four platforms are on the home page in the Reviews section."),
  ("What if I am not sure my project is something you do?","Just ask. Call or text (656) 231-1836 or send a photo, and I will tell you honestly whether I can help or who you should call instead."),
 ]),
]

def faq_page():
    url = DOMAIN + '/faq/'
    title = 'FAQ | Andrew Handyman Services, Wesley Chapel FL'
    desc = 'Answers about Andrew Handyman Services in Wesley Chapel, FL: free estimates, service areas, TV mounting, drywall, painting, cabinets, fences, decks and Christmas lights.'
    qa = [x for _, items in FAQ for x in items]
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":"FAQ","item":url}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(bc)}</script>\n'
    secs = ''
    for i,(gt,items) in enumerate(FAQ):
        cls = ' sp-alt' if i % 2 else ''
        det = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in items)
        secs += f'<section class="sp-sec{cls}"><div class="section-wrap faq-wrap"><div class="reveal"><h2 class="section-title">{esc(gt)}</h2><div class="sp-faq">{det}</div></div></div></section>\n'
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> FAQ</div>
      <h1 class="sp-h1">Frequently asked <em>questions</em></h1>
      <p class="sp-lead">Quick answers about estimates, booking, my services and service area. Can't find yours? Call or text {PHONE_DISPLAY}.</p>
      <div class="sp-actions">
        <a class="btn-cta" href="/#home">Get a free estimate</a>
        <a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text to book</a>
      </div>
    </div>
  </div>
</section>
{secs}
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Still have a question?</h2>
    <p class="cta-text">Send a quick request or call. I will get back to you fast.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>

{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body


def about_page():
    url = DOMAIN + '/about/'
    title = 'About Andrew | Handyman in Wesley Chapel, FL'
    desc = "Meet Andrew, your local handyman in Wesley Chapel, FL. Quality, quick solutions for home repairs and improvements, backed by a personal guarantee. Free estimate."
    ld = {"@context":"https://schema.org","@type":"AboutPage","name":"About Andrew Handyman Services","url":url,
          "mainEntity":{"@type":"Person","name":"Andrew","jobTitle":"Handyman","worksFor":{"@type":"HomeAndConstructionBusiness","name":"Andrew Handyman Services","url":DOMAIN+"/"},
                        "image":DOMAIN+"/images/andrew-about.jpg"}}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":"About","item":url}]}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(bc)}</script>\n'
    chips = ''.join(f'<span class="area-chip">{esc(a)}</span>' for a in AREAS)
    svc = ''.join(f'<a class="area-chip about-svc" href="/services/{x["slug"]}/">{esc(x["name"])}</a>' for x in S if not x.get('hidden'))
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> About</div>
      <h1 class="sp-h1">Greetings, I'm <em>Andrew</em></h1>
      <p class="sp-lead">Your handyman in Wesley Chapel, FL. Quality, quick solutions for the repairs and improvements your home needs.</p>
      <div class="sp-actions">
        <a class="btn-cta" href="/#home">Get a free estimate</a>
        <a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text to book</a>
      </div>
    </div>
  </div>
</section>

<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">About me</div>
      <h2 class="section-title">Ready to make your home <em>work better?</em></h2>
      <p class="sp-p">Greetings, I'm Andrew and I'm your handyman. Ready to make your home work better with my help? Let's get started! Don't let those home repairs wait any longer.</p>
      <p class="sp-p">I offer a wide range of work around the house. My specialty is providing quality and quick solutions to any home improvement and repair needs of your home.</p>
      <div class="about-guarantee"><b>Every job is backed by my personal guarantee.</b> If you're not completely satisfied with the work, I'll make it right, no questions asked.</div>
      <h3 class="about-h3">What distinguishes my services</h3>
      <ul class="sp-list"><li><span class="sp-check"></span><span>I perform all types of minor repairs</span></li><li><span class="sp-check"></span><span>Professional assembly and installation of furniture of any brands</span></li><li><span class="sp-check"></span><span>Installation of shelves, cornices, TVs and other interior items</span></li></ul>
    </div>
    <div class="reveal"><img class="about-photo" src="/images/andrew-about.jpg" alt="Andrew, handyman in Wesley Chapel, FL, giving a thumbs up" width="600" height="750" loading="lazy"></div>
  </div>
</section>

<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal">
      <div class="section-tag">What I do</div>
      <h2 class="section-title">Services for <em>your home</em></h2>
      <div class="area-chips">{svc}</div>
    </div>
  </div>
</section>

<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">Reviews</div>
      <h2 class="section-title">What neighbors <em>say</em></h2>
      <p class="sp-p">50 reviews across Google, Facebook, Yelp and Thumbtack, with a 4.7 rating on Google. <a href="/#reviews">Read the reviews</a>.</p>
    </div>
    <div class="reveal">
      <div class="section-tag">Service area</div>
      <h2 class="section-title">Where I <em>work</em></h2>
      <p class="sp-p">Based in Wesley Chapel and serving the northern Tampa Bay area.</p>
      <div class="area-chips">{chips}</div>
    </div>
  </div>
</section>

<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Let's get started</h2>
    <p class="cta-text">Send a quick request or call. I will get back to you fast with a clear estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>

{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body


LOC_EXTRA.setdefault(ZD.LOC, {}).setdefault('more', [])
if not any(t in LOC_EXTRA[ZD.LOC]['more'] for t in ZD.HUB_MORE): LOC_EXTRA[ZD.LOC]['more'] = list(LOC_EXTRA[ZD.LOC]['more']) + ZD.HUB_MORE

def zeph_block(l):
    if l['slug'] not in SET: return ''
    loc, city, pages = SET[l['slug']]
    items = ''.join(f'<a href="/locations/{loc}/{d["slug"]}/" class="svc-card"><div class="svc-name">{esc(d["title"].split(" | ")[0])}</div><span class="svc-more">Prices & answers →</span></a>' for d in pages)
    return f'<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">{esc(city)} pages</div><h2 class="section-title">Most requested in <em>{esc(city)}</em></h2></div><div class="sp-related">{items}</div></div></section>'

def loc_photos(ex, city):
    ph = ex.get('photos')
    if not ph: return ''
    fig = ''.join(f'<figure style="margin:0"><img src="/images/{f}" alt="{esc(a)}" width="600" height="400" loading="lazy" style="width:100%;height:auto;border-radius:14px;display:block"><figcaption style="font-size:.82rem;color:var(--text-light);margin-top:6px">{esc(c)}</figcaption></figure>' for f,a,c in ph)
    return f'<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Real work</div><h2 class="section-title">Recent work <em>near {esc(city)}</em></h2></div><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px">{fig}</div></div></section>'

def hoods_block(l):
    if not l.get('hoods'): return ''
    chips = ''.join(f'<a class="area-chip about-svc" href="/locations/{s}/">{esc(n)}</a>' for s,n in l['hoods'])
    other = ', '.join(l.get('hoods_other', []))
    more = f'<p class="sp-p">I also work in {esc(other)} and the rest of Wesley Chapel.</p>' if other else ''
    return ('<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Neighborhoods</div>'
            '<h2 class="section-title">Wesley Chapel neighborhoods <em>we serve</em></h2>'
            '<p class="sp-p">Pick your neighborhood for local details, or send a request from anywhere in Wesley Chapel.</p>'
            f'<div class="area-chips">{chips}</div>{more}</div></div></section>')

def svc_local_block(slug, post=False):
    pages = [(loc, city, d) for loc, city, ps in SETS for d in ps if d.get('svc') == slug]
    if not pages: return ''
    chips = ''.join(f'<a class="area-chip about-svc" href="/locations/{loc}/{d["slug"]}/">{esc(city)}</a>' for loc, city, d in pages)
    if post:
        return f'<p class="sp-p">Local pages: <span class="area-chips">{chips}</span></p>'
    return ('<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Local pages</div>'
            f'<h2 class="section-title">Find it <em>in your city</em></h2><div class="area-chips">{chips}</div></div></div></section>')

KEY_CITIES = ['wesley-chapel','zephyrhills','dade-city','land-o-lakes']
def key_cities_block():
    chips = ''.join(f'<a class="area-chip about-svc" href="/locations/{c}/">Handyman in {esc(next(x["city"] for x in LOCS if x["slug"]==c))}</a>' for c in KEY_CITIES)
    return ('<section class="sp-sec"><div class="section-wrap"><div class="section-tag">Service area</div>'
            f'<h2 class="section-title">Handyman help <em>near you</em></h2><div class="area-chips">{chips}</div></div></section>\n')

def with_cities(h):
    # put the block just before the final call to action (or the end of <main>)
    mark = '<section class="cta-wrap">' if '<section class="cta-wrap">' in h else '</main>'
    a, m, b = h.rpartition(mark)
    if not m: raise SystemExit('with_cities: no insertion point')
    return a + key_cities_block() + m + b

def loc_page(l):
    url = f'{DOMAIN}/locations/{l["slug"]}/'
    city = l['city']
    title = f'Handyman in {city}, FL – Free Estimate | Andrew Handyman'
    if len(title) > 62: title = f'Handyman in {city.split(",")[0]}, FL – Free Estimate'
    _intro = l["intro"].split('. ')[0].rstrip('.') + '.'
    desc = f'{_intro} Free estimate: (656) 231-1836.'
    if len(desc) > 158: desc = f'Handyman in {city}, FL: repairs, painting, mounting, fences and decks from a local handyman in Wesley Chapel. Free estimate: (656) 231-1836.'
    if l.get('title'): title = l['title']
    if l.get('desc'): desc = l['desc']
    hub_link = '<p class="sp-p"><a href="/locations/wesley-chapel/">All Wesley Chapel handyman services →</a></p>' if l['group']=='Wesley Chapel' and l['slug']!='wesley-chapel' else ''
    ex = LOC_EXTRA.get(l['slug'], {})
    faq = l['faq'] + ex.get('faq2', []) + [(f'How do I get a free estimate in {city}?', 'Fill in the request form on my website, or call or text (656) 231-1836. Photos help me give you a more accurate estimate. I usually get back to you within a few hours.')]
    ld = biz(city)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":f"Handyman in {city}","item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (ld, fq, bc))
    cards = ''.join(f'<a href="/services/{r}/" class="svc-card"><div class="svc-emoji"><img src="{ICON(BY[r])}" alt="" width="62" height="62" loading="lazy"></div><div class="svc-name">{esc(BY[r]["name"])}</div><span class="svc-more">Learn more →</span></a>' for r in l['focus'])
    det = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faq)
    near = ''.join(f'<a class="area-chip about-svc" href="/locations/{n}/">{esc(next(x["city"] for x in LOCS if x["slug"]==n))}</a>' for n in l['near'])
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Handyman in {esc(city)}</div>
      <h1 class="sp-h1">{l.get('h1_html') or f'Handyman in <em>{esc(city)}, FL</em>'}</h1>
      <p class="sp-lead">{esc(l["intro"])}</p>
      <div class="sp-actions">
        <a class="btn-cta" href="/#home">Get a free estimate</a>
        <a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text to book</a>
      </div>
    </div>
  </div>
</section>

<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">{esc(l["group"])}</div>
      <h2 class="section-title">Your local handyman in <em>{esc(city)}</em></h2>
      <p class="sp-p">{esc(l["local"])}</p>
      {''.join(f'<p class="sp-p">{esc(t)}</p>' for t in ex.get('more', []))}
      <p class="sp-p">Every job starts with a free, clear estimate and is backed by my personal guarantee. If you are not completely satisfied with the work, I will make it right.</p>
    </div>
    <div class="reveal"><div class="sp-side-card"><img src="/images/img-01.png" alt="" width="96" height="96"><h3>Free estimate</h3><p>Tell me what you need and I will get back to you within a few hours.</p><a class="btn-cta" href="/#home">Request an estimate</a><a class="sp-call" href="tel:{PHONE_TEL}">or call {PHONE_DISPLAY}</a></div></div>
  </div>
</section>

<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal">
      <div class="section-tag">Popular services</div>
      <h2 class="section-title">What I do in <em>{esc(city)}</em></h2>
    </div>
    <div class="sp-related">{cards}</div>
  </div>
</section>
{hoods_block(l)}
{loc_photos(ex, city)}
{zeph_block(l)}
{guides_block(ex.get('guides', ['rotted-window-sill-siding-trim-repair-tampa-bay','how-to-find-a-handyman-wesley-chapel','deck-repair-or-replace-florida']), 'Helpful <em>guides</em>', 'Before you call')}
<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">Questions</div>
      <h2 class="section-title">Good to <em>know</em></h2>
      <div class="sp-faq">{det}</div>
    </div>
    <div class="reveal">
      <div class="section-tag">Nearby</div>
      <h2 class="section-title">Also serving <em>nearby</em></h2>
      <p class="sp-p">Based in Wesley Chapel, I also work in:</p>
      <div class="area-chips">{near}</div>
      {hub_link}<p class="sp-p">Not sure I cover your address? Call or text {PHONE_DISPLAY} and I will let you know.</p>
    </div>
  </div>
</section>

<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Need a handyman in {esc(city)}?</h2>
    <p class="cta-text">Send a quick request or call. I will get back to you fast with a clear estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>

{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body

def loc_service_page(d, LOC, city, PAGES):
    url = f'{DOMAIN}/locations/{LOC}/{d["slug"]}/'
    name = d['title'].split(' | ')[0]
    faq = d['faq'] + [(f'How do I get a free estimate in {city}?', 'Fill in the request form on my website, or call or text (656) 231-1836. Photos help me give you a more accurate estimate. I usually get back to you within a few hours.')]
    ld = biz(city)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":f"Handyman in {city}","item":f"{DOMAIN}/locations/{LOC}/"},
        {"@type":"ListItem","position":3,"name":name,"item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (ld, fq, bc))
    paras = ''.join(f'<p class="sp-p">{esc(t)}</p>' for t in d['paras'])
    cards = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{e}</div><b>{esc(t)}</b><p>{esc(x)}</p></div>' for e,t,x in d['cards'])
    links = ''.join(f'<li><a href="{h}">{esc(t)}</a></li>' for h,t in d['links'])
    others = ''.join(f'<a class="area-chip about-svc" href="/locations/{LOC}/{o["slug"]}/">{esc(o["title"].split(" in ")[0])}</a>' for o in PAGES if o['slug'] != d['slug'])
    det = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in faq)
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/locations/{LOC}/">Handyman in {city}</a> <span>›</span> {esc(d["tag"])}</div>
      <h1 class="sp-h1">{d["h1"]}</h1>
      <p class="sp-lead">{esc(d["lead"])}</p>
      <div class="sp-actions">
        <a class="btn-cta" href="/#home">Get a free estimate</a>
        <a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text a photo</a>
      </div>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal">
      <div class="section-tag">{esc(d["tag"])} in {city}</div>
      <h2 class="section-title">{d["h2"]}</h2>
      {paras}
    </div>
    <div class="reveal"><div class="sp-side-card"><h3>Free estimate</h3><p>Text a photo and I will tell you what to expect.</p><a class="btn-cta" href="/#home">Request an estimate</a><a class="sp-call" href="tel:{PHONE_TEL}">or call {PHONE_DISPLAY}</a><ul style="text-align:left;margin:16px 0 0;padding-left:18px;font-size:.92rem">{links}</ul></div></div>
  </div>
</section>
<section class="sp-sec sp-alt"><div class="section-wrap"><div class="reveal"><div class="section-tag">What you get</div><h2 class="section-title">How I work in <em>{city}</em></h2></div><div class="sp-why">{cards}</div></div></section>
<section class="sp-sec">
  <div class="section-wrap sp-two">
    <div class="reveal"><div class="section-tag">Questions</div><h2 class="section-title">Good to <em>know</em></h2><div class="sp-faq">{det}</div></div>
    <div class="reveal"><div class="section-tag">More in {city}</div><h2 class="section-title">Other <em>{city}</em> jobs</h2><div class="area-chips">{others}</div><p class="sp-p">See everything I do on the <a href="/locations/{LOC}/">Handyman in {city}</a> page. Based in Wesley Chapel, I serve {city} and nearby areas.</p></div>
  </div>
</section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Need help in {city}?</h2>
    <p class="cta-text">Send a quick request or call. I will get back to you fast with a clear estimate.</p>
    <div class="cta-btns"><a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a><a href="/#home" class="btn-ghost-cta">Book Online ↑</a></div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(d['title'], d['desc'], url, extra) + body

def guide_page():
    url = f'{DOMAIN}/guides/{GD.SLUG}/'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in GD.FAQ)
    toc = ''.join(f'<a href="#{i}">{esc(t)}</a>' for i,t in GD.TOC)
    areas = ', '.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    body_html = GD.BODY.replace('{toc}', toc).replace('{areas}', areas).replace('{faq}', faq)
    art = {"@context":"https://schema.org","@type":"Article","headline":GD.TITLE,"description":GD.DESC,"datePublished":GD.DATE,"dateModified":GD.DATE,
           "mainEntityOfPage":url,"author":{"@type":"Person","name":"Andrew","url":DOMAIN+"/about/"},
           "publisher":{"@type":"Organization","name":"Andrew Handyman Services","url":DOMAIN+"/"}}
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in GD.FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":"How to find a handyman in Wesley Chapel","item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (art, fq, bc))
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/blog/">Blog</a></div>
      <h1 class="sp-h1">{GD.H1}</h1>
      <p class="sp-lead">{esc(GD.LEAD)}</p>
      <div class="post-meta">By Andrew · Updated November 14, 2026</div>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <article class="post">
      {body_html}
    </article>
  </div>
</section>
{keep_reading(GD.SLUG)}
{AD.GFORM}
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Need a hand around the house?</h2>
    <p class="cta-text">Send a quick request or text a photo of the job. Free estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(GD.TITLE, GD.DESC, url, extra) + body

def keep_reading(slug):
    gs, svcs = LK.GUIDE_LINKS.get(slug, ([], []))
    cards = guide_cards(gs)
    sv = ''.join(f'<a href="/services/{x}/" class="svc-card"><div class="svc-emoji"><img src="{ICON(BY[x])}" alt="" width="62" height="62" loading="lazy"></div><div class="svc-name">{esc(BY[x]["name"])}</div><span class="svc-more">Learn more →</span></a>' for x in svcs if x in BY)
    return f'<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Keep reading</div><h2 class="section-title">More <em>guides</em></h2></div><div class="blog-grid">{cards}</div><div class="reveal" style="margin-top:2.2rem"><div class="section-tag">Related services</div></div><div class="sp-related">{sv}</div></div></section>'

def article_page(a):
    import datetime as _dt
    a = dict(a, date_h=_dt.date.fromisoformat(a['date']).strftime('%B %-d, %Y'))
    url =f'{DOMAIN}/guides/{a["slug"]}/'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q,x in a['faq'])
    toc = ''.join(f'<a href="#{i}">{esc(t)}</a>' for i,t in a['toc'])
    areas = ', '.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    body_html = a['body'].replace('{toc}', toc).replace('{areas}', areas).replace('{faq}', faq).replace('{gform}', AD.GFORM)
    body_html = body_html.replace('<table class="post-table">', '<div class="post-table-wrap"><table class="post-table">').replace('</table>', '</table></div>')
    hero = f'<figure class="post-hero"><img src="/images/{a["hero"]}" alt="{esc(a["hero_alt"])}" width="1200" height="800" loading="eager"{(' style="'+a["hero_style"]+'"') if a.get("hero_style") else ''}></figure>'
    body_html = hero + body_html
    img = f'{DOMAIN}/images/{a["hero"]}'
    art = {"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['desc'],"image":img,"datePublished":a['date'],"dateModified":a['date'],
           "mainEntityOfPage":url,"author":{"@type":"Person","name":"Andrew","url":DOMAIN+"/about/"},
           "publisher":{"@type":"Organization","name":"Andrew Handyman Services","url":DOMAIN+"/"}}
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in a['faq']]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":a['title'],"item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in ((art, fq, bc) if a['faq'] else (art, bc)))
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/blog/">Blog</a></div>
      <h1 class="sp-h1">{a['h1']}</h1>
      <p class="sp-lead">{esc(a['lead'])}</p>
      <div class="post-meta">By Andrew · Updated {a['date_h']}</div>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <article class="post">
      {body_html}
    </article>
  </div>
</section>
{keep_reading(a['slug'])}
{AD.GFORM}
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Need a hand around the house?</h2>
    <p class="cta-text">Send a quick request or text a photo of the job. Free estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(a['title'], a['desc'], url, extra) + body

def post_page(pr):
    url = f'{DOMAIN}/posts/{pr["slug"]}/'
    paras = ''.join('<p>' + re.sub(r'\[([^\]]+)\]\((/[^)\s]*)\)', r'<a href="\2">\1</a>', esc(x)) + '</p>' for x in pr['paras'])
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in pr['faq'])
    others = ''.join(f'<li><a href="/posts/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in PD.PROJECTS if o['slug'] != pr['slug'])
    art = {"@context":"https://schema.org","@type":"BlogPosting","headline":pr['title'],"description":pr['desc'],"datePublished":pr['date'],"dateModified":pr['date'],
           "mainEntityOfPage":url,"author":{"@type":"Person","name":"Andrew","url":DOMAIN+"/about/"},
           "publisher":{"@type":"Organization","name":"Andrew Handyman Services","url":DOMAIN+"/"},"sameAs":[PD.GBP]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
        {"@type":"ListItem","position":2,"name":"Posts","item":DOMAIN+"/posts/"},
        {"@type":"ListItem","position":3,"name":pr['title'],"item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (art, bc))
    _ph = pr.get('photos', [])
    pgal = ('<div class="post-gallery' + ((' three' if len(_ph)==3 else (' one' if len(_ph)==1 else ''))) + '">' + ''.join(f'<figure class="post-fig"><img src="/images/{x[0]}" alt="{esc(x[1])}" loading="lazy">' + (f'<figcaption>{esc(x[2])}</figcaption>' if len(x)>2 else '') + '</figure>' for x in _ph) + '</div>') if _ph else ''
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/posts/">Posts</a></div>
      <h1 class="sp-h1">{esc(pr['title'])}</h1>
      <div class="post-meta">By Andrew · {pr['date']}</div>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <article class="post">
      {pgal}{paras}
      <p><a href="/services/{pr['service']}/">More about {esc(pr['svc_name'])} →</a></p>
      {svc_local_block(pr['service'], True)}
      <h2>Quick question</h2>
      {faq}
      <p>This project was also posted on my <a href="{PD.GBP}" target="_blank" rel="noopener">Google Business Profile</a>.</p>
      <h2>More recent projects</h2>
      <ul>{others}</ul>
    </article>
  </div>
</section>
{guides_block(LK.POST_GUIDES.get(pr['slug'], []), 'Read <em>more</em>', 'Related guides')}
{AD.GFORM}
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Have a similar project?</h2>
    <p class="cta-text">Send a quick request or text a photo of the job. Free estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(pr['title'] + ' | Andrew Handyman Services', pr['desc'], url, extra) + body

def posts_index():
    url = f'{DOMAIN}/posts/'
    cards = ''.join(f'<li><a href="/posts/{o["slug"]}/"><strong>{esc(o["title"])}</strong></a><br><span>{o["date"]} · {esc(o["svc_name"])}</span></li>' for o in PD.PROJECTS)
    title = 'Recent Projects & Updates | Andrew Handyman Services Wesley Chapel'
    desc = 'Recent handyman projects in Wesley Chapel and Tampa Bay: media walls, custom shelving, accent panels, furniture assembly and hurricane shutters.'
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Posts","item":url}]}
    extra = f'<script type="application/ld+json">{json.dumps(bc)}</script>\n'
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Posts</div>
      <h1 class="sp-h1">Recent projects <em>&amp; updates</em></h1>
      <p class="sp-lead">What I have been working on around Wesley Chapel and Tampa Bay. The same updates are on my <a href="{PD.GBP}" target="_blank" rel="noopener" style="color:inherit;text-decoration:underline">Google Business Profile</a>.</p>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <article class="post"><ul>{cards}</ul></article>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body

def _gi():
    idx = {a['slug']: (a['title'], a['lead'], '/images/'+a['hero'], a['hero_alt']) for a in AD.ARTICLES}
    idx[GD.SLUG] = (GD.TITLE, GD.LEAD, '/images/hero-andrew.jpg', 'Andrew, handyman in Wesley Chapel')
    return idx

def guide_cards(slugs):
    idx = _gi(); out = ''
    for g in slugs:
        if g not in idx: continue
        t, l, i, al = idx[g]
        st = SVGSTYLE if i.endswith('.svg') else ''
        out += f'<a class="blog-card" href="/guides/{g}/"><img src="{i}" alt="{esc(al)}" width="600" height="400" loading="lazy"{st}><div class="blog-card-b"><span class="blog-tag">Guide</span><h3>{esc(t)}</h3><p>{esc(l)}</p><span class="blog-more">Read the guide →</span></div></a>'
    return out

def guides_block(slugs, title='Helpful <em>guides</em>', tag='From the blog'):
    c = guide_cards(slugs)
    if not c: return ''
    return f'<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">{tag}</div><h2 class="section-title">{title}</h2></div><div class="blog-grid">{c}</div></div></section>'

SVGSTYLE = ' style="object-fit:contain;background:#f4f8fc"'
def blog_cards():
    """All blog entries: long guides first, then project posts."""
    items = [(f'/guides/{a["slug"]}/', a['title'], a['lead'], f'/images/{a["hero"]}', a['hero_alt'], 'Guide') for a in AD.ARTICLES]
    items.append((f'/guides/{GD.SLUG}/', GD.TITLE, GD.LEAD, '/images/hero-andrew.jpg', 'Andrew, handyman in Wesley Chapel', 'Guide'))
    gcards = [f'<a class="blog-card" href="{u}"><img src="{i}" alt="{esc(al)}" width="600" height="400" loading="lazy"{SVGSTYLE if i.endswith(".svg") else ""}><div class="blog-card-b"><span class="blog-tag">{tag}</span><h3>{esc(t)}</h3><p>{esc(l)}</p><span class="blog-more">Read the guide →</span></div></a>' for u,t,l,i,al,tag in items]
    pcards = [f'<a class="blog-card{"" if o.get("photos") else " blog-card-text"}" href="/posts/{o["slug"]}/">' + (f'<img src="/images/{o["photos"][0][0]}" alt="{esc(o["photos"][0][1])}" width="600" height="400" loading="lazy">' if o.get("photos") else '') + f'<div class="blog-card-b"><span class="blog-tag">Project · {o["date"]}</span><h3>{esc(o["title"])}</h3><p>{esc(o["svc_name"])}</p><span class="blog-more">Read more →</span></div></a>' for o in PD.PROJECTS]
    # mix guides and projects (alternate) instead of all guides first
    mixed = []
    while gcards or pcards:
        if gcards: mixed.append(gcards.pop(0))
        if pcards: mixed.append(pcards.pop(0))
    # cards that use Andrew's own photo must not sit next to each other: spread them evenly
    _me = [c for c in mixed if 'src="/images/andrew-' in c or 'src="/images/hero-andrew' in c]
    _rest = [c for c in mixed if c not in _me]
    for _k, _c in enumerate(_me):
        _rest.insert((_k + 1) * len(_rest) // (len(_me) + 1) + _k, _c)
    cards = ''.join(_rest)
    return cards

def blog_page():
    url = f'{DOMAIN}/blog/'
    title = 'Handyman Blog: Guides, Costs & Projects | Andrew Handyman Wesley Chapel'
    desc = 'Practical handyman guides for Florida homeowners: media wall costs, how to mount a TV, how to hire a handyman, plus recent projects in Wesley Chapel and Tampa Bay.'
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Blog","item":url}]}
    extra = f'<script type="application/ld+json">{json.dumps(bc)}</script>\n'
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Blog</div>
      <h1 class="sp-h1">Handyman <em>blog</em></h1>
      <p class="sp-lead">Straight answers on costs, how-tos and real projects from Wesley Chapel and Tampa Bay.</p>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div class="blog-grid">{blog_cards()}</div>
  </div>
</section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Have a project in mind?</h2>
    <p class="cta-text">Send a quick request or text a photo of the job. Free estimate.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="/#home" class="btn-ghost-cta">Book Online ↑</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body

# Stripe Payment Links for the subscription plans. Paste the permanent links here; until then the buttons call.
SUB_LINKS = {'basic': 'https://square.link/u/0dWJ2TVy', 'plus': 'https://square.link/u/6o35TBPh', 'home': 'https://square.link/u/Vsa3QL6Z'}

SUB_FAQ = [
 ("How does the handyman subscription work?","You pick a plan, send me your list or a quick request, and we schedule the time. You can also set one fixed day every month and I come by on that date. Call or text (656) 231-1836 to start."),
 ("What counts as a visit?","A visit is one trip to your home with the hours of work included in your plan. The hours are what matter. On the larger plans you can split them into several shorter visits, or use them for one bigger job."),
 ("Do unused hours roll over?","Yes. Hours you do not use roll over to the next month, for up to 3 months in a row. Save them up and a bigger job fits even on the smallest plan."),
 ("What if a job needs more hours than I have?","Extra hours are agreed in advance and depend on the cost of the work. I tell you what the job needs before I start, so there are no surprises."),
 ("What jobs are covered?","Everyday small repairs and installs, the same work I do now: TV mounting, picture hanging, furniture assembly, door and drywall fixes, painting touch-ups, changing light bulbs, tightening loose hardware and similar jobs. Work that legally needs a licensed electrician or plumber is not part of it."),
 ("Can I set it up for a parent or relative?","Yes, that is one of the main reasons for the plan. You can arrange regular help for someone who lives nearby or far away, so small repairs do not pile up."),
 ("Can I still book a single job?","Of course. One-time jobs work exactly as before: send a request or text a photo and you get a free estimate."),
]

def realtors_page():
    url = f'{DOMAIN}/{RD.SLUG}/'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in RD.FAQ)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in RD.FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"For realtors & property managers","item":url}]}
    svc = {"@context":"https://schema.org","@type":"Service","name":"Handyman services for realtors, property managers and senior moves",
           "serviceType":"Move-in, move-out and turnover repairs","description":RD.DESC,"url":url,
           "provider":{"@id":DOMAIN+"/#business"},"areaServed":[{"@type":"City","name":a} for a in AREAS],
           "audience":{"@type":"BusinessAudience","audienceType":"Real estate agents, property managers, landlords, senior move managers"}}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (svc, fq, bc))
    paras = lambda L: ''.join(f'<p class="rl-p">{esc(x)}</p>' for x in L)
    who = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{i}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for i,t,p in RD.WHO)
    jobs = ''.join(f'<div class="sp-why-card reveal"><b>{esc(t)}</b><p>{esc(p)}</p></div>' for t,p in RD.JOBS)
    why = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{i}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for i,t,p in RD.WHY)
    steps = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{n}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for n,t,p in RD.STEPS)
    gal = '<div class="post-gallery three">' + ''.join(f'<figure class="post-fig"><img src="/images/{f}" alt="{esc(a)}" loading="lazy"></figure>' for f,a in RD.GALLERY) + '</div>'
    areas = ', '.join(f'<a href="/locations/{l["slug"]}/">{esc(l["name"])}</a>' for l in LOCS)
    svc_links = [('tv-shelf-mounting','TV & shelf mounting'),('picture-hanging','Picture hanging'),('furniture-assembly','Furniture assembly'),('drywall-repair','Drywall repair'),('painting','Painting'),('door-installation','Door installation & repair'),('flooring-installation','Flooring installation'),('fence-repair','Fence repair')]
    sl = ''.join(f'<a href="/services/{x}/" class="rl-chip">{esc(n)}</a>' for x,n in svc_links if x in BY)
    def sec(tag, h, ps, alt=False):
        return f'<section class="sp-sec{" sp-alt" if alt else ""}"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">{tag}</div><h2 class="section-title">{h}</h2></div>{paras(ps)}</div></section>'
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> For realtors &amp; property managers</div>
      <h1 class="sp-h1">{RD.H1}</h1>
      <p class="sp-lead">{esc(RD.LEAD)}</p>
      <div class="sp-actions">
        <a class="btn-cta" href="tel:{PHONE_TEL}">📞 Call {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text the address &amp; list</a>
      </div>
    </div>
    <div class="sp-hero-icon"><img src="/images/hero-andrew.jpg" alt="Andrew, handyman for realtors and property managers in Wesley Chapel, FL" width="280" height="301" style="border-radius:22px;width:min(280px,100%);height:auto"></div>
  </div>
</section>
<section class="sp-sec"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">Who this is for</div><h2 class="section-title">One handyman for the <em>handoff</em></h2></div>{paras(RD.INTRO)}<div class="sp-why rl-4">{who}</div></div></section>
{sec('Move-out', RD.MOVEOUT_H, RD.MOVEOUT, True)}
{sec('Move-in', RD.MOVEIN_H, RD.MOVEIN)}
<section class="sp-sec sp-alt"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">Real jobs</div><h2 class="section-title">Work I have done <em>for homes like yours</em></h2></div>{gal}</div></section>
{sec('Inspections', RD.INSPECT_H, RD.INSPECT)}
{sec('Seniors', RD.SENIOR_H, RD.SENIOR, True)}
<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Services</div><h2 class="section-title">{RD.JOBS_H}</h2></div><div class="sp-why rl-3">{jobs}</div></div></section>
<section class="sp-sec sp-alt"><div class="section-wrap"><div class="reveal"><div class="section-tag">How it works</div><h2 class="section-title">Three steps from list to <em>done</em></h2></div><div class="sp-why rl-3">{steps}</div></div></section>
<section class="sp-sec"><div class="section-wrap"><div class="reveal"><div class="section-tag">Why agencies call me</div><h2 class="section-title">Built for <em>deadlines</em></h2></div><div class="sp-why rl-3">{why}</div></div></section>
<section class="sp-sec sp-alt"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">Service area</div><h2 class="section-title">Where I work</h2></div><p class="rl-p">I handle turnover, move-in and repair jobs across Wesley Chapel and northern Tampa Bay: {areas}. Related services: </p><div class="rl-chips">{sl}</div></div></section>
{guides_block([GD.SLUG])}
<section class="sp-sec"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">FAQ</div><h2 class="section-title">Questions from <em>agents and managers</em></h2></div><div class="sp-faq">{faq}</div></div></section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Have a closing, a turnover or a move coming up?</h2>
    <p class="cta-text">Text the address and the list. I will get back to you with a price.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="sms:{PHONE_TEL}" class="btn-ghost-cta">💬 Text the address &amp; list</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(RD.TITLE, RD.DESC, url, extra) + body

CALC_JS = r'''
(function(){
var C = __CFG__;
var st = {size:65, qty:1, wall:'drywall', room:44, addons:{}};
var $ = function(id){return document.getElementById(id)};
function tier(d){for(var i=0;i<C.tiers.length;i++){if(d<=C.tiers[i].upto)return C.tiers[i];}return C.tiers[C.tiers.length-1];}
function money(n){return '$'+(Math.round(n*100)/100).toLocaleString('en-US',{minimumFractionDigits:(n%1?2:0),maximumFractionDigits:2});}
function dims(d){return {w:d*0.8715,h:d*0.4902};}
function calc(){
  var t=tier(st.size), lines=[], total=0;
  var base=t.price*st.qty;
  lines.push([st.qty+' TV'+(st.qty>1?'s':'')+', '+t.label.toLowerCase(), base]); total+=base;
  if(st.wall==='masonry'){var m=Math.round(base*C.masonry)/100; lines.push(['Concrete / brick / block wall (+'+C.masonry+'%)', m]); total+=m;}
  C.addons.forEach(function(a){ if(st.addons[a.id]){var p=a.price*st.qty; lines.push([a.name+(st.qty>1?' x'+st.qty:''), p]); total+=p;} });
  return {lines:lines,total:total,tier:t};
}
function fmtIn(x){return (Math.round(x*10)/10).toString().replace(/\.0$/,'')+'"';}
function wallSvg(){
  var S=3, W=420, H=300, floor=288;
  var d=dims(st.size), tw=d.w*S, th=d.h*S;
  var cy=floor-st.room*S, top=cy-th/2, bot=cy+th/2, cx=W/2;
  var bh=st.room-d.h/2; var warn=bh<8||top<4;
  var fill=st.wall==='masonry'?'url(#tc-brick)':'#f3ede2';
  var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Wall diagram with a '+st.size+' inch TV">';
  s+='<defs><pattern id="tc-brick" width="36" height="18" patternUnits="userSpaceOnUse"><rect width="36" height="18" fill="#c9755a"/><path d="M0 9H36M0 0V9M18 9V18" stroke="#e8c9b8" stroke-width="2" fill="none"/></pattern></defs>';
  s+='<rect x="0" y="0" width="'+W+'" height="'+floor+'" fill="'+fill+'"/>';
  s+='<rect x="0" y="'+floor+'" width="'+W+'" height="'+(H-floor)+'" fill="#8a6a4a"/>';
  s+='<rect x="'+(cx-tw/2)+'" y="'+top+'" width="'+tw+'" height="'+th+'" rx="4" fill="#12202f" stroke="#0a131d" stroke-width="3"/>';
  s+='<rect x="'+(cx-tw/2+5)+'" y="'+(top+5)+'" width="'+(tw-10)+'" height="'+(th-10)+'" rx="2" fill="#2563a8" opacity=".85"/>';
  s+='<text x="'+cx+'" y="'+(cy+5)+'" text-anchor="middle" fill="#fff" font-size="'+Math.max(14,Math.min(26,tw/6))+'" font-weight="700">'+st.size+'"</text>';
  // height arrow (floor to bottom of TV), left of the TV
  var ax=cx-tw/2-22; if(ax<26)ax=26;
  s+='<g stroke="#f97316" stroke-width="2" fill="#f97316"><line x1="'+ax+'" y1="'+floor+'" x2="'+ax+'" y2="'+bot+'"/><polygon points="'+(ax-4)+','+(floor-8)+' '+(ax+4)+','+(floor-8)+' '+ax+','+floor+'" stroke="none"/><polygon points="'+(ax-4)+','+(bot+8)+' '+(ax+4)+','+(bot+8)+' '+ax+','+bot+'" stroke="none"/></g>';
  var ly=(floor+bot)/2;
  s+='<rect x="'+(ax+5)+'" y="'+(ly-12)+'" width="92" height="22" rx="6" fill="#fff" opacity=".95"/><text x="'+(ax+10)+'" y="'+(ly+4)+'" fill="#b45309" font-size="14" font-weight="700">'+fmtIn(Math.max(0,bh))+' to floor</text>';
  // width arrow above TV
  var wy=Math.max(14,top-14);
  s+='<g stroke="#1a3a5c" stroke-width="2" fill="#1a3a5c"><line x1="'+(cx-tw/2)+'" y1="'+wy+'" x2="'+(cx+tw/2)+'" y2="'+wy+'"/><polygon points="'+(cx-tw/2+8)+','+(wy-4)+' '+(cx-tw/2+8)+','+(wy+4)+' '+(cx-tw/2)+','+wy+'" stroke="none"/><polygon points="'+(cx+tw/2-8)+','+(wy-4)+' '+(cx+tw/2-8)+','+(wy+4)+' '+(cx+tw/2)+','+wy+'" stroke="none"/></g>';
  s+='<rect x="'+(cx-45)+'" y="'+(wy-22)+'" width="90" height="19" rx="6" fill="#fff" opacity=".95"/><text x="'+cx+'" y="'+(wy-8)+'" text-anchor="middle" fill="#1a3a5c" font-size="14" font-weight="700">'+fmtIn(d.w)+' wide</text>';
  // height of TV, right
  var hx=cx+tw/2+16;
  s+='<g stroke="#1a3a5c" stroke-width="2" fill="#1a3a5c"><line x1="'+hx+'" y1="'+top+'" x2="'+hx+'" y2="'+bot+'"/></g>';
  s+='<rect x="'+(hx+3)+'" y="'+(cy-11)+'" width="46" height="21" rx="6" fill="#fff" opacity=".95"/><text x="'+(hx+8)+'" y="'+(cy+5)+'" fill="#1a3a5c" font-size="14" font-weight="700">'+fmtIn(d.h)+'</text>';
  s+='</svg>';
  return s;
}
function render(){
  var r=calc(), d=dims(st.size);
  $('tc-total').textContent=money(r.total);
  $('tc-lines').innerHTML=r.lines.map(function(l){return '<li><span>'+l[0]+'</span><b>'+money(l[1])+'</b></li>';}).join('');
  $('tc-wall').innerHTML=wallSvg();
  var lo=st.size*1.0/12, hi=st.size*1.5/12;
  $('tc-facts').innerHTML='<div><b>'+fmtIn(d.w)+' x '+fmtIn(d.h)+'</b><span>screen width x height</span></div>'+
    '<div><b>'+fmtIn(st.room)+'</b><span>to the center of the screen</span></div>'+
    '<div><b>'+fmtIn(Math.max(0,st.room-d.h/2))+'</b><span>to the bottom edge</span></div>'+
    '<div><b>'+(Math.round(lo*10)/10)+' to '+(Math.round(hi*10)/10)+' ft</b><span>good seating distance for 4K</span></div>';
  document.querySelectorAll('.tc-size').forEach(function(b){b.classList.toggle('on',+b.dataset.size===st.size);});
  $('tc-custom').value=st.size;
  $('tc-qty').textContent=st.qty;
}
function bindChoice(sel,fn){document.querySelectorAll(sel).forEach(function(b){b.addEventListener('click',function(){fn(b);render();});});}
bindChoice('.tc-size',function(b){st.size=+b.dataset.size;});
bindChoice('.tc-wallbtn',function(b){st.wall=b.dataset.wall;document.querySelectorAll('.tc-wallbtn').forEach(function(x){x.classList.toggle('on',x===b);});});
bindChoice('.tc-roombtn',function(b){st.room=+b.dataset.h;document.querySelectorAll('.tc-roombtn').forEach(function(x){x.classList.toggle('on',x===b);});});
$('tc-custom').addEventListener('input',function(){var v=parseInt(this.value,10);if(v>=20&&v<=120){st.size=v;render();}});
$('tc-minus').addEventListener('click',function(){if(st.qty>1){st.qty--;render();}});
$('tc-plus').addEventListener('click',function(){if(st.qty<8){st.qty++;render();}});
document.querySelectorAll('.tc-add input').forEach(function(i){i.addEventListener('change',function(){
  st.addons[i.value]=i.checked;
  if(i.checked&&(i.value==='mount'||i.value==='mountf')){var o=i.value==='mount'?'mountf':'mount';st.addons[o]=false;document.querySelector('.tc-add input[value="'+o+'"]').checked=false;}
  render();});});
$('tc-send').addEventListener('click',function(){
  var ph=$('tc-phone').value.trim(), btn=this;
  if(ph.replace(/\D/g,'').length<10){$('tc-phone').style.borderColor='#ef4444';setTimeout(function(){$('tc-phone').style.borderColor='';},2500);return;}
  var r=calc(), nm=$('tc-name').value.trim();
  var msg='TV MOUNTING CALCULATOR. TV size: '+st.size+'". Number of TVs: '+st.qty+'. Wall: '+(st.wall==='masonry'?'concrete/brick/block':'drywall')+'. Extras: '+(C.addons.filter(function(a){return st.addons[a.id];}).map(function(a){return a.name;}).join(', ')||'none')+'. Calculator estimate: '+money(r.total)+'. Customer name: '+(nm||'not given')+'.';
  var label=btn.innerHTML; btn.innerHTML='Sending...'; btn.disabled=true;
  emailjs.send('service_984008h','template_5dybn6g',{from_name:'[TV CALCULATOR '+money(r.total)+'] '+(nm||'Callback'),phone:ph,message:msg,reply_to:ph})
   .then(function(){ $('tc-formbox').innerHTML='<div class="form2-ok">Got it! Andrew will confirm the price and call you shortly.</div>'; if(window.gtag)gtag('event','calculator_lead',{value:r.total,currency:'USD'}); })
   .catch(function(){btn.innerHTML=label;btn.disabled=false;alert('Something went wrong. Please call or text (656) 231-1836');});
});
render();
})();
'''

def calc_page():
    url = f'{DOMAIN}/{CD.SLUG}/'
    cfg = json.dumps({'tiers':CD.TIERS,'masonry':CD.MASONRY_PCT,'addons':CD.ADDONS})
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in CD.FAQ)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in CD.FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"TV mounting cost calculator","item":url}]}
    app = {"@context":"https://schema.org","@type":"WebApplication","name":"TV mounting cost calculator","url":url,"applicationCategory":"BusinessApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"provider":{"@id":DOMAIN+"/#business"}}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (app, fq, bc))
    paras = lambda L: ''.join(f'<p class="rl-p">{esc(x)}</p>' for x in L)
    # TV size cards (true 16:9 proportions at one common scale)
    cards = ''
    for d in CD.SIZES:
        w, h = d*0.8715*0.95, d*0.4902*0.95
        x, y = (100-w)/2, 6+(46-h)
        tier = next(t for t in CD.TIERS if d <= t['upto'])
        cards += (f'<button type="button" class="tc-size" data-size="{d}" aria-label="{d} inch TV, ${tier["price"]}">'
                  f'<svg viewBox="0 0 100 56" aria-hidden="true"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="#12202f"/>'
                  f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="1" fill="#3b82d4"/></svg>'
                  f'<b>{d}"</b><span>${tier["price"]}</span></button>')
    adds = ''.join(f'<label class="tc-add"><input type="checkbox" value="{a["id"]}"><span><b>{esc(a["name"])}</b><i>{esc(a["note"])}</i></span><em>+${a["price"]}</em></label>' for a in CD.ADDONS)
    rows = ''
    for d in (32,43,50,55,65,75,85,98):
        tier = next(t for t in CD.TIERS if d <= t['upto'])
        rows += f'<tr><td>{d}"</td><td>{d*0.8715:.1f}" x {d*0.4902:.1f}"</td><td>{44-d*0.4902/2:.0f}"</td><td>{d/12:.1f} to {d*1.5/12:.1f} ft</td><td>${tier["price"]}</td></tr>'
    tbl = f'<div class="tc-tablewrap"><table class="tc-table"><thead><tr><th>TV size</th><th>Width x height</th><th>Bottom edge from floor*</th><th>4K seating distance</th><th>Mounting price</th></tr></thead><tbody>{rows}</tbody></table></div><p class="tc-note">*With the center of the screen 44 inches from the floor. Prices are for a drywall wall, TV already unboxed, mount supplied by you.</p>'
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> TV mounting cost calculator</div>
      <h1 class="sp-h1">{CD.H1}</h1>
      <p class="sp-lead">{esc(CD.LEAD)}</p>
    </div>
  </div>
</section>
<section class="sp-sec"><div class="section-wrap">
 <div class="tc-grid">
  <div class="tc-left">
   <div class="tc-step"><h2>1. Pick your TV size</h2>
    <div class="tc-sizes">{cards}</div>
    <label class="tc-custom">Other size: <input id="tc-custom" type="number" min="20" max="120" inputmode="numeric" value="65"> inches</label>
   </div>
   <div class="tc-step"><h2>2. How many TVs?</h2>
    <div class="tc-qty"><button type="button" id="tc-minus" aria-label="Fewer TVs">−</button><b id="tc-qty">1</b><button type="button" id="tc-plus" aria-label="More TVs">+</button></div>
   </div>
   <div class="tc-step"><h2>3. What is the wall?</h2>
    <div class="tc-seg"><button type="button" class="tc-wallbtn on" data-wall="drywall">Drywall / wood studs</button><button type="button" class="tc-wallbtn" data-wall="masonry">Concrete, brick or block <em>+{CD.MASONRY_PCT}%</em></button></div>
   </div>
   <div class="tc-step"><h2>4. Any extras?</h2>
    <div class="tc-adds">{adds}</div>
   </div>
   <div class="tc-step"><h2>5. Where will it hang?</h2>
    <div class="tc-seg"><button type="button" class="tc-roombtn on" data-h="44">Living room (sitting)</button><button type="button" class="tc-roombtn" data-h="52">Bedroom (lying down)</button><button type="button" class="tc-roombtn" data-h="60">Above a fireplace</button></div>
   </div>
  </div>
  <aside class="tc-right">
   <div class="tc-result">
    <div class="tc-total-l">Your estimate</div>
    <div class="tc-total" id="tc-total">$120</div>
    <ul class="tc-lines" id="tc-lines"></ul>
    <p class="tc-note">Free estimate. The final price is confirmed before any work starts.</p>
    <div id="tc-formbox" class="tc-form">
     <input class="f-input" id="tc-name" type="text" placeholder="Your name (optional)" autocomplete="name">
     <input class="f-input" id="tc-phone" type="tel" placeholder="(813) 000-0000" autocomplete="tel" inputmode="tel" aria-label="Your phone number">
     <button type="button" class="btn-send" id="tc-send">📞 Confirm this price</button>
    </div>
    <div class="tc-or"><a href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a> · <a href="sms:{PHONE_TEL}">Text a photo of the wall</a></div>
   </div>
   <div class="tc-wallbox" id="tc-wall"></div>
   <div class="tc-facts" id="tc-facts"></div>
  </aside>
 </div>
</div></section>
<section class="sp-sec sp-alt"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">TV mounting in Wesley Chapel</div><h2 class="section-title">What decides the <em>price</em></h2></div>{paras(CD.INTRO)}<h3 class="tc-h3">{CD.HOW_H}</h3>{paras(CD.HOW)}<p class="rl-p">See what a finished job looks like on the <a href="/services/tv-shelf-mounting/">TV mounting service page</a>, or read the <a href="/guides/how-to-mount-a-tv-height-wall-types/">guide to TV height and wall types</a>. More jobs around the house? Put them all on one list with the <a href="/handyman-job-builder/">job builder</a>.</p></div></section>
<section class="sp-sec"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">Size chart</div><h2 class="section-title">{CD.SIZE_H}</h2></div>{paras(CD.SIZE_P)}{tbl}</div></section>
<section class="sp-sec sp-alt"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">FAQ</div><h2 class="section-title">TV mounting <em>questions</em></h2></div><div class="sp-faq">{faq}</div></div></section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Ready to get the TV on the wall?</h2>
    <p class="cta-text">Text a photo of the wall and the TV size. I will confirm the price and the first open day.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="sms:{PHONE_TEL}" class="btn-ghost-cta">💬 Text a photo</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>
<script>emailjs.init({{ publicKey: "AWfp-WF5xgbFiPQ3a" }});</script>
<script>{CALC_JS.replace('__CFG__', cfg)}</script>
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(CD.TITLE, CD.DESC, url, extra) + body

# ---------------------------------------------------------------- Job builder page
JB_JS = r'''
(function(){
var C = __CFG__;
var st = {sqft:200, tv:{}, tvOn:false, wall:'drywall', tvAdd:{}, lightsOn:false, feet:150, mediaOn:false, media:C.media[0].id, q:{}};
C.tiers.forEach(function(t,i){st.tv[i]=0;});
var $=function(id){return document.getElementById(id)};
function money(n){return '$'+Math.round(n).toLocaleString('en-US');}
function tvCount(){var n=0;for(var k in st.tv)n+=st.tv[k];return n;}
function calc(){
  var L=[], lo=0, hi=0, open=false, quotes=0;
  if(st.tvOn && tvCount()>0){
    var base=0, parts=[];
    C.tiers.forEach(function(t,i){var n=st.tv[i]; if(n){base+=n*t.price; parts.push(n+' x '+t.label);} });
    var p=base; if(st.wall==='masonry') p+=Math.round(base*C.masonry)/100;
    var n=tvCount();
    C.addons.forEach(function(a){ if(st.tvAdd[a.id]) p+=a.price*n; });
    var ex=C.addons.filter(function(a){return st.tvAdd[a.id]}).map(function(a){return a.name.toLowerCase()});
    L.push({name:'TV mounting', det:parts.join(', ')+(st.wall==='masonry'?', masonry wall':'')+(ex.length?', '+ex.join(', '):''), price:money(p)});
    lo+=p; hi+=p;
  }
  if(st.lightsOn){
    var f=Math.max(0,+st.feet||0), lp=Math.max(C.lmin, f*C.lft);
    L.push({name:'Christmas lights', det:f+' ft of roofline'+(f*C.lft<C.lmin?' (minimum order)':''), price:money(lp)});
    lo+=lp; hi+=lp;
  }
  if(st.mediaOn){
    var m=C.media.filter(function(x){return x.id===st.media})[0];
    L.push({name:'Media / accent wall', det:m.label, price:m.hi?money(m.lo)+'–'+money(m.hi):'from '+money(m.lo)});
    lo+=m.lo; if(m.hi) hi+=m.hi; else {hi+=m.lo; open=true;}
  }
  C.items.forEach(function(q){
    var n=st.q[q.id]; if(!n) return;
    var u=q.unit&&(n===1?q.unit.replace(/(ch)es\b/g,'$1').replace(/([^s])s\b/g,'$1'):q.unit), det=u?(n+' '+u):'', pr;
    if(q.kind==='sqft'){ var a=Math.max(0,+st.sqft||0), v=a*q.rate; det=a+' sq ft'; pr='from '+money(v)+' + materials'; lo+=v; hi+=v; open=true; }
    else if(q.kind==='table'){ var v2=q.table[String(Math.min(n,q.max))]; pr=money(v2); lo+=v2; hi+=v2; }
    else if(q.lo==null){ quotes++; pr='after photo'; }
    else { var a1=q.lo*n, b1=q.hi*n; pr=a1===b1?money(a1):money(a1)+'–'+money(b1); lo+=a1; hi+=b1; }
    L.push({name:q.name, det:det, price:pr});
  });
  return {L:L, lo:lo, hi:hi, open:open, quotes:quotes};
}
function render(){
  var r=calc(), ul=$('jb-lines'); ul.innerHTML='';
  if(!r.L.length){ ul.innerHTML='<li class="jb-empty">Tick the jobs on the left to build your list.</li>'; }
  r.L.forEach(function(x){
    var li=document.createElement('li');
    li.innerHTML='<span><b></b><i></i></span><em></em>';
    li.querySelector('b').textContent=x.name; li.querySelector('i').textContent=x.det; li.querySelector('em').textContent=x.price;
    ul.appendChild(li);
  });
  var t;
  if(r.lo>0){ t=(r.hi>r.lo?money(r.lo)+'–'+money(r.hi):money(r.lo))+(r.open?'+':''); }
  else t=r.quotes?'Free estimate':'$0';
  $('jb-total').textContent=t;
  $('jb-total-l').textContent=r.lo>0?(r.quotes?'Priced jobs so far':'Your estimate'):'Your estimate';
  $('jb-more').textContent=r.quotes?(r.lo>0?'+ ':'')+r.quotes+' job'+(r.quotes>1?'s':'')+' priced after a photo, free.':'';
  $('jb-count').textContent=r.L.length;
  $('jb-bar-n').textContent=r.L.length+(r.L.length===1?' job':' jobs'); $('jb-bar-t').textContent=t; $('jb-bar').classList.toggle('show', r.L.length>0 && !sumVis);
  var sms=$('jb-sms'); sms.href='sms:'+C.tel+'?&body='+encodeURIComponent('Hi Andrew, my job list: '+listText(r,'; '));
  document.querySelectorAll('.jb-item').forEach(function(el){ el.classList.toggle('on', !!el.querySelector('.jb-chk').checked); });
}
function listText(r,sep){
  if(!r.L.length) return '(nothing selected yet)';
  return r.L.map(function(x){return x.name+(x.det?' ('+x.det+')':'')+': '+x.price}).join(sep);
}
var sumVis=false; if('IntersectionObserver' in window){ new IntersectionObserver(function(e){ sumVis=e[0].isIntersecting; $('jb-bar').classList.toggle('show', !sumVis && calc().L.length>0); }).observe($('jb-summary')); }
// wiring
document.querySelectorAll('.jb-chk').forEach(function(c){
  c.addEventListener('change',function(){
    var k=c.dataset.k;
    if(k==='tv'){ st.tvOn=c.checked; if(c.checked&&!tvCount()) {st.tv[1]=1; $('jb-tvn-1').textContent=1;} }
    else if(k==='lights') st.lightsOn=c.checked;
    else if(k==='media') st.mediaOn=c.checked;
    else st.q[k]=c.checked?(st.q[k]||1):0;
    if(k!=='tv'&&k!=='lights'&&k!=='media'){ var b=$('jb-qn-'+k); if(b) b.textContent=st.q[k]||1; }
    render();
  });
});
document.querySelectorAll('.jb-step').forEach(function(b){
  b.addEventListener('click',function(){
    var k=b.dataset.k, d=+b.dataset.d;
    if(k.indexOf('tv-')===0){ var i=+k.slice(3); st.tv[i]=Math.max(0,Math.min(8,st.tv[i]+d)); $('jb-tvn-'+i).textContent=st.tv[i];
      var c=document.querySelector('.jb-chk[data-k="tv"]'); c.checked=tvCount()>0; st.tvOn=c.checked; }
    else { var it=C.items.filter(function(x){return x.id===k})[0]; st.q[k]=Math.max(1,Math.min(it&&it.max||30,(st.q[k]||1)+d)); $('jb-qn-'+k).textContent=st.q[k];
      var c2=document.querySelector('.jb-chk[data-k="'+k+'"]'); if(!c2.checked){c2.checked=true;} }
    render();
  });
});
document.querySelectorAll('.jb-wall').forEach(function(b){ b.addEventListener('click',function(){
  st.wall=b.dataset.w; document.querySelectorAll('.jb-wall').forEach(function(x){x.classList.toggle('on',x===b)}); render(); }); });
document.querySelectorAll('.jb-tvadd').forEach(function(c){ c.addEventListener('change',function(){
  st.tvAdd[c.value]=c.checked;
  if(c.checked && (c.value==='mount'||c.value==='mountf')){ var o=c.value==='mount'?'mountf':'mount'; st.tvAdd[o]=false; var oc=document.querySelector('.jb-tvadd[value="'+o+'"]'); if(oc) oc.checked=false; }
  render(); }); });
var sq=$('jb-sqft'); if(sq) sq.addEventListener('input',function(){ st.sqft=this.value; var c=document.querySelector('.jb-chk[data-k="painting"]'); c.checked=true; st.q.painting=1; render(); });
$('jb-feet').addEventListener('input',function(){ st.feet=this.value; var c=document.querySelector('.jb-chk[data-k="lights"]'); c.checked=true; st.lightsOn=true; render(); });
document.querySelectorAll('.jb-media').forEach(function(r){ r.addEventListener('change',function(){ st.media=r.value; var c=document.querySelector('.jb-chk[data-k="media"]'); c.checked=true; st.mediaOn=true; render(); }); });
// standard callback form, with the list attached
window.submitForm=function(inputId,btn,boxId){
  var el=$(inputId), phone=el.value.trim();
  if(phone.replace(/[^0-9]/g,'').length<10){el.style.borderColor='#ef4444';setTimeout(function(){el.style.borderColor=''},2500);return}
  var r=calc(), label=btn.innerHTML; btn.innerHTML='⏳ Sending...'; btn.disabled=true;
  var tot=$('jb-total').textContent+($('jb-more').textContent?' '+$('jb-more').textContent:'');
  emailjs.send('service_984008h','template_5dybn6g',{from_name:'[JOB LIST '+r.L.length+' jobs] Callback request',phone:phone,
    message:'Job list from the website job builder:\n- '+listText(r,'\n- ')+'\n\nEstimate shown: '+tot+'\nPlease call back.',reply_to:phone})
  .then(function(){$(boxId).innerHTML='<div class="form2-ok">✓ Got it! Andrew will call you back about your list shortly.</div>'})
  .catch(function(){btn.innerHTML=label;btn.disabled=false;alert('Something went wrong. Please call directly at (656) 231-1836')});
};
render();
})();
'''

def builder_page():
    import builder_data as JB
    url = f'{DOMAIN}/{JB.SLUG}/'
    items = [{k: v for k, v in it.items() if k not in ('icon','tag','note')} for it in JB.ITEMS]
    cfg = json.dumps({'tiers': CD.TIERS, 'masonry': CD.MASONRY_PCT, 'addons': CD.ADDONS, 'lft': JB.LIGHTS_PER_FT,
                      'lmin': JB.LIGHTS_MIN, 'media': JB.MEDIA, 'items': items, 'tel': PHONE_TEL})
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in JB.FAQ)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in JB.FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Handyman job builder","item":url}]}
    app = {"@context":"https://schema.org","@type":"WebApplication","name":"Handyman job builder","url":url,"applicationCategory":"BusinessApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"provider":{"@id":DOMAIN+"/#business"}}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (app, fq, bc))
    paras = lambda L: ''.join(f'<p class="rl-p">{esc(x)}</p>' for x in L)
    ic = lambda f: f'<img class="jb-ic" src="/images/services/{f}" alt="" width="40" height="40" loading="lazy">'
    def head_(k, name, f, tag, href):
        return (f'<label class="jb-head"><input type="checkbox" class="jb-chk" data-k="{k}">{ic(f)}'
                f'<span class="jb-name"><b>{esc(name)}</b><i>{tag}</i></span><span class="jb-tick" aria-hidden="true"></span></label>')
    # TV card
    tvrows = ''.join(f'<div class="jb-row"><span>{esc(t["label"])} <em>${t["price"]}</em></span><span class="jb-stepper"><button type="button" class="jb-step" data-k="tv-{i}" data-d="-1" aria-label="Fewer">−</button><b id="jb-tvn-{i}">0</b><button type="button" class="jb-step" data-k="tv-{i}" data-d="1" aria-label="More">+</button></span></div>' for i, t in enumerate(CD.TIERS))
    tvadds = ''.join(f'<label class="jb-mini"><input type="checkbox" class="jb-tvadd" value="{a["id"]}"> {esc(a["name"])} <em>+${a["price"]}</em></label>' for a in CD.ADDONS)
    tv = (f'<div class="jb-item jb-wide">{head_("tv","TV mounting","tv.png","Fixed price by screen size","/services/tv-shelf-mounting/")}'
          f'<div class="jb-body">{tvrows}<div class="jb-seg"><button type="button" class="jb-wall on" data-w="drywall">Drywall</button><button type="button" class="jb-wall" data-w="masonry">Concrete, brick or block +{CD.MASONRY_PCT}%</button></div>'
          f'<div class="jb-minis">{tvadds}</div><a class="jb-link" href="/{CD.SLUG}/">Need TV dimensions and height? Full TV calculator →</a></div></div>')
    lights = (f'<div class="jb-item">{head_("lights","Christmas lights","christmas-lights.svg",f"${JB.LIGHTS_PER_FT} per foot, min ${JB.LIGHTS_MIN}","/services/christmas-light-installation/")}'
              f'<div class="jb-body"><label class="jb-row">Roofline length <span><input id="jb-feet" type="number" min="0" max="2000" value="150" inputmode="numeric"> ft</span></label>'
              f'<p class="jb-hint">Install, January takedown and free storage included.</p></div></div>')
    media = (f'<div class="jb-item">{head_("media","Media or accent wall","media-wall.svg","Priced by the kind of build","/services/media-accent-walls/")}'
             '<div class="jb-body">' + ''.join(f'<label class="jb-mini"><input type="radio" name="jb-media" class="jb-media" value="{m["id"]}"{" checked" if i==0 else ""}> {esc(m["label"])} <em>{"$"+format(m["lo"],",")+("–$"+format(m["hi"],",") if m["hi"] else "+")}</em></label>' for i, m in enumerate(JB.MEDIA)) + '</div></div>')
    def per(it):
        if it.get('tag'): return esc(it['tag'])
        if it['lo'] is None: return 'Price after a photo'
        one = it['unit'].replace('ches', 'ch').rstrip('s') if it.get('unit') else 'job'
        return f"${it['lo']}" + (f"–${it['hi']}" if it['hi'] != it['lo'] else '') + f" per {esc(one.split(' or ')[0])}"
    def card(it):
        k = it['kind']; body = ''
        if k == 'sqft':
            body = '<label class="jb-row">Area to paint <span><input id="jb-sqft" type="number" min="0" max="20000" value="200" inputmode="numeric"> sq ft</span></label>'
        elif k in ('count', 'table'):
            body = f'<div class="jb-row"><span>How many {esc(it["unit"])}?</span><span class="jb-stepper"><button type="button" class="jb-step" data-k="{it["id"]}" data-d="-1" aria-label="Fewer">−</button><b id="jb-qn-{it["id"]}">1</b><button type="button" class="jb-step" data-k="{it["id"]}" data-d="1" aria-label="More">+</button></span></div>'
            if it.get('max'): body += f'<p class="jb-hint">More than {it["max"]}? Mention it when I call, the price is confirmed after a photo.</p>'
        if it.get('note'): body += f'<p class="jb-fine">{esc(it["note"])}</p>'
        body = f'<div class="jb-body">{body}</div>' if body else ''
        return f'<div class="jb-item">{head_(it["id"], it["name"], it["icon"], per(it), "")}{body}</div>'
    pcards = ''.join(card(it) for it in JB.ITEMS if it.get('lo') is not None or it['kind'] in ('sqft', 'table'))
    qcards = ''.join(card(it) for it in JB.ITEMS if it.get('lo', 0) is None)
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Job builder</div>
      <h1 class="sp-h1">{JB.H1}</h1>
      <p class="sp-lead">{esc(JB.LEAD)}</p>
    </div>
  </div>
</section>
<section class="sp-sec"><div class="section-wrap">
 <div class="jb-grid">
  <div>
   <h2 class="jb-h2">Jobs with a price</h2>
   <div class="jb-list">{tv}{pcards}{lights}{media}</div>
   <h2 class="jb-h2">Bigger repairs <span>free estimate after a photo</span></h2>
   <div class="jb-list">{qcards}</div>
  </div>
  <aside class="tc-right" id="jb-summary">
   <div class="tc-result">
    <div class="jb-top"><span>Your list</span><b id="jb-count">0</b></div>
    <ul class="jb-lines" id="jb-lines"></ul>
    <div class="tc-total-l" id="jb-total-l">Your estimate</div>
    <div class="tc-total jb-total" id="jb-total">$0</div>
    <p class="jb-more" id="jb-more"></p>
    <p class="tc-note">One visit, one flat price for the whole list, confirmed before any work starts.</p>
   </div>
   <section class="form2-band jb-form" id="callback">
    <div class="form2-inner">
     <div><h2 class="form2-title">Want a free estimate?</h2><p class="form2-sub">Leave your number and I'll call you back about your list.</p></div>
     <div class="form2-box" id="form2Box">
      <div class="form2-row"><input class="f-input" type="tel" id="fphone2" placeholder="(813) 000-0000" autocomplete="tel" inputmode="tel" aria-label="Your phone number"><button class="btn-send" onclick="submitForm('fphone2',this,'form2Box')">📞 Call Me Back</button></div>
      <div class="f-quick"><a class="f-q f-q-text" id="jb-sms" href="sms:{PHONE_TEL}">💬 Text me</a><a class="f-q f-q-call" href="tel:{PHONE_TEL}">📞 Call me</a></div>
     </div>
    </div>
   </section>
  </aside>
 </div>
</div></section>
<a class="jb-bar" id="jb-bar" href="#jb-summary"><span><b id="jb-bar-n">0</b> on your list · <b id="jb-bar-t"></b></span><em>Send the list ↓</em></a>
<section class="sp-sec sp-alt"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">One visit, whole list</div><h2 class="section-title">Why send the <em>whole list</em></h2></div>{paras(JB.INTRO)}<p class="rl-p">Curious how I price a visit? Read <a href="/guides/handyman-hourly-rate-vs-flat-rate/">why I quote a flat price instead of an hourly rate</a>.</p></div></section>
<section class="sp-sec"><div class="section-wrap rl-wrap"><div class="reveal"><div class="section-tag">FAQ</div><h2 class="section-title">Job list <em>questions</em></h2></div><div class="sp-faq">{faq}</div></div></section>
</main>
{footer_html()}
<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>
<script>emailjs.init({{ publicKey: "AWfp-WF5xgbFiPQ3a" }});</script>
<script>{JB_JS.replace('__CFG__', cfg)}</script>
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(JB.TITLE, JB.DESC, url, extra) + body


# ---------------------------------------------------------------- Home page blog carousel
def home_blog_section():
    items = [(a['date'], f'/guides/{a["slug"]}/', a['title'], a['lead'], f'/images/{a["hero"]}', a['hero_alt'], 'Guide', 'Read the guide →') for a in AD.ARTICLES]
    items.append((GD.DATE, f'/guides/{GD.SLUG}/', GD.TITLE, GD.LEAD, '/images/hero-andrew.jpg', 'Andrew, handyman in Wesley Chapel', 'Guide', 'Read the guide →'))
    items += [(p['date'], f'/posts/{p["slug"]}/', p['title'], p['svc_name'], f'/images/{p["photos"][0][0]}', p['photos'][0][1], 'Project', 'See the project →') for p in PD.PROJECTS if p.get('photos')]
    items.sort(key=lambda x: x[0], reverse=True)
    cards = ''.join(f'<a class="blog-card" href="{u}"><img src="{i}" alt="{esc(al)}" width="600" height="400" loading="lazy"{SVGSTYLE if i.endswith(".svg") else ""}><div class="blog-card-b"><span class="blog-tag">{tag}</span><h3>{esc(t)}</h3><p>{esc(l)}</p><span class="blog-more">{more}</span></div></a>' for _, u, t, l, i, al, tag, more in items)
    return ('<section class="pad" id="from-blog"><div class="section-wrap"><div class="rev-block bc-block reveal"><div class="rev-block-head">'
            '<div><div class="section-tag">From the blog</div><h2 class="section-title">Guides from <em>real jobs</em></h2></div>'
            '<div class="rev-head-right"><a class="rev-ext" href="/blog/">All guides &amp; projects →</a>'
            '<button class="rev-arrow" data-dir="-1" aria-label="Previous articles">&#8592;</button><button class="rev-arrow" data-dir="1" aria-label="Next articles">&#8594;</button></div></div>'
            f'<div class="rev-track bc-track">{cards}</div></div></div>'
            '<script>(function(){var b=document.querySelector(".bc-block"),t=b.querySelector(".bc-track");b.querySelectorAll(".rev-arrow").forEach(function(a){a.addEventListener("click",function(){t.scrollBy({left:(+a.dataset.dir)*t.clientWidth*0.9,behavior:"smooth"})})})})();</script></section>')

def patch_home():
    import re as _re
    h = open('index.html', encoding='utf-8').read()
    new = home_blog_section()
    h2, n = _re.subn(r'<section class="pad" id="from-blog">.*?</section>', lambda m: new, h, count=1, flags=_re.S)
    if n != 1: raise SystemExit('home: #from-blog section not found')
    if h2 != h: open('index.html', 'w', encoding='utf-8').write(h2)

def subscription_page():
    url = f'{DOMAIN}/subscription/'
    title = 'Handyman Subscription Wesley Chapel FL – Monthly Plans from $99'
    desc = 'Handyman subscription in Wesley Chapel, FL: monthly plans from $99 for repairs, installs and home upkeep. Hours roll over. Andrew Handyman Services.'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in SUB_FAQ)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in SUB_FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Handyman subscription","item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (fq, bc))
    why = [("🧰","Nothing to search for","No more hunting for a handyman, comparing quotes or waiting for callbacks. You send a request and it is handled."),
           ("📅","Visits on your schedule","Book a time when you need it, or fix one day every month and I come by on that date."),
           ("💵","Predictable monthly cost","One flat price a month instead of a surprise bill each time. Unused hours roll over, so nothing goes to waste."),
           ("🏠","One person who knows your home","The same handyman every time. I already know your house, so small problems get caught early."),
           ("👪","Great for family","Set it up for a parent or relative and keep their home in order, even if you live far away."),
           ("🎯","Big job? Save up","Hours roll over for up to 3 months, so even the smallest plan can cover a larger project.")]
    def order_btn(k):
        link = SUB_LINKS.get(k)
        if link: return f'<a href="{link}" class="btn-cta" target="_blank" rel="noopener">Order now</a>'
        return f'<a href="tel:{PHONE_TEL}" class="btn-cta">Order now</a>'
    wc = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{i}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for i,t,p in why)
    steps = [("1","Pick a plan","Basic, Plus or Home, whichever fits your house. You can change plans later."),
             ("2","Send your list","Text or call with what needs doing. Photos help. We pick the time, or a fixed day each month."),
             ("3","I come and fix it","I show up, take care of the list, check the little things and keep your home in order.")]
    sc = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{n}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for n,t,p in steps)
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Handyman subscription</div>
      <h1 class="sp-h1">Your home, taken care of. <em>Every month.</em></h1>
      <p class="sp-lead">Handyman subscription in Wesley Chapel, FL. Send a request, pick a time, and it is done. Or choose one day each month and I come by to fix, check and tighten whatever your home needs. Plans start at $99 a month.</p>
      <div class="sp-actions">
        <a class="btn-cta" href="tel:{PHONE_TEL}">📞 Call {PHONE_DISPLAY}</a>
        <a class="btn-ghost-cta" href="sms:{PHONE_TEL}">💬 Text to start</a>
      </div>
    </div>
    <div class="sp-hero-icon"><img src="/images/hero-andrew.jpg" alt="Andrew, owner of Andrew Handyman Services, giving a thumbs up" width="280" height="301" style="border-radius:22px;width:min(280px,100%);height:auto"></div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">Why a subscription</div><h2 class="section-title">Stop searching. <em>Start relaxing.</em></h2></div>
    <p class="sp-intro">Most homes do not need one big repair. They need a steady trickle of small ones: a loose door, a burnt-out bulb, a TV to mount, a shelf, a patch of paint. People put them off because finding someone each time is a hassle. With a subscription it is one number to text and one person who already knows your house.</p>
    <div class="sp-why">{wc}</div>
  </div>
</section>
<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">Plans</div><h2 class="section-title">Pick your <em>monthly plan</em></h2></div>
    <div class="sub-plans">
      <div class="sub-plan">
        <h3>Basic</h3>
        <div class="sub-price">$99<small> / month</small></div>
        <div class="sub-hours">Up to 2 hours a month</div>
        <ul><li>1 visit a month</li><li>A look at what needs fixing</li><li>Small repairs and installs</li></ul>
        {order_btn('basic')}
      </div>
      <div class="sub-plan pop">
        <h3>Plus</h3>
        <div class="sub-price">$199<small> / month</small></div>
        <div class="sub-hours">Up to 4 hours a month</div>
        <ul><li>Up to 2 visits a month</li><li>A look at what needs fixing</li><li>Small repairs and installs</li></ul>
        {order_btn('plus')}
      </div>
      <div class="sub-plan">
        <h3>Home</h3>
        <div class="sub-price">$299<small> / month</small></div>
        <div class="sub-hours">Up to 6 hours a month</div>
        <ul><li>Up to 3 visits a month</li><li>Or one larger job</li><li>Small repairs and installs</li></ul>
        {order_btn('home')}
      </div>
    </div>
    <p class="sp-intro"><strong>Hours roll over.</strong> Unused hours carry over to the next month, for up to 3 months in a row, so you can save up for a bigger job on any plan. Extra hours beyond your plan are agreed in advance, depending on the cost of the work.</p>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">How it works</div><h2 class="section-title">Three steps, <em>zero hassle</em></h2></div>
    <div class="sp-why">{sc}</div>
  </div>
</section>
<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">A monthly visit</div><h2 class="section-title">What I can do <em>on my visit</em></h2></div>
    <article class="post">
      <p>On a set day each month I come by and go through your list. Typical jobs: changing light bulbs, tightening loose handles, hinges and hardware, <a href="/services/tv-shelf-mounting/">mounting a TV or shelf</a>, <a href="/services/picture-hanging/">hanging pictures</a>, <a href="/services/furniture-assembly/">assembling furniture</a>, fixing a sticking <a href="/services/door-installation/">door</a>, patching small holes in <a href="/services/drywall-repair/">drywall</a> and <a href="/services/painting/">painting touch-ups</a>. I also look around for small problems before they grow. Jobs that legally require a licensed electrician or plumber are not part of the plans.</p>
    </article>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">FAQ</div><h2 class="section-title">Questions <em>about plans</em></h2></div>
    <div class="sp-faq">{faq}</div>
  </div>
</section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Ready to stop worrying about repairs?</h2>
    <p class="cta-text">Call or text, pick your plan and your day. I will take it from there.</p>
    <div class="cta-btns">
      <a href="tel:{PHONE_TEL}" class="btn-cta">📞 Call {PHONE_DISPLAY}</a>
      <a href="sms:{PHONE_TEL}" class="btn-ghost-cta">💬 Text to start</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body

# Stripe Payment Links for gift certificates (after payment, redirect each to /gift/redeem/?amount=<value>)
GIFT_AMOUNTS = [147, 287, 478]
GIFT_LINKS = {147: 'https://square.link/u/phVZ0ckb', 287: 'https://square.link/u/q0mDjQrB', 478: 'https://square.link/u/CIaVHAZW'}
GIFT_FAQ = [
 ("How does a gift certificate work?","You buy a certificate for $147, $287 or $478. Right after payment you fill in a short form with the address where the work will be done and what help is needed, and I contact the person to schedule a time. It works like a regular request, except the work is already paid for."),
 ("Who fills in the form, me or the person receiving the gift?","Either. You can fill it in right after you pay, or pass the link to the person you are gifting and they fill in their own address and details."),
 ("What can the certificate be used for?","Everyday handyman work: TV and shelf mounting, picture hanging, furniture assembly, door and drywall repairs, painting touch-ups and similar jobs. Work that legally needs a licensed electrician or plumber is not included."),
 ("What if the job costs more than the certificate?","I tell you what the job needs before I start. If it costs more, the difference is agreed in advance. No surprises."),
 ("Is this a good gift for a parent or an older relative?","Yes, it is one of the main reasons for it. It helps someone who needs a hand around the house without them having to look for a handyman or ask for favors."),
]

def gift_page():
    url = f'{DOMAIN}/gift/'
    title = 'Handyman Gift Certificate Wesley Chapel FL – $147, $287, $478'
    desc = 'Give the gift of a fixed-up home: handyman gift certificates in Wesley Chapel, FL for parents, family and friends. Andrew Handyman Services.'
    faq = ''.join(f'<details class="sp-q"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in GIFT_FAQ)
    fq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in GIFT_FAQ]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},{"@type":"ListItem","position":2,"name":"Gift certificates","item":url}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (fq, bc))
    def buy(a):
        l = GIFT_LINKS.get(a)
        if l: return f'<a href="{l}" class="btn-cta" target="_blank" rel="noopener">Buy now</a>'
        return f'<a href="tel:{PHONE_TEL}" class="btn-cta">Buy now</a>'
    cards = ''.join(f'''<div class="sub-plan{' pop' if a==287 else ''}"><h3>Gift certificate</h3><div class="sub-price">${a}</div><div class="sub-hours">toward handyman work</div><ul><li>Any everyday repair or install</li><li>Pay now, schedule later</li><li>For one address of your choice</li></ul>{buy(a)}</div>''' for a in GIFT_AMOUNTS)
    why = [("🎁","A gift that actually helps","No more socks. Give someone a fixed door, a mounted TV or a finished to-do list."),
           ("👪","Perfect for parents","Help a parent or grandparent who needs a hand around the house, even if you live far away."),
           ("🏡","New homeowners","Housewarming present for people who just moved in and have a list of small jobs."),
           ("🤝","No searching for anyone","The person you gift does not have to find or vet a handyman. I take care of it.")]
    wc = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{i}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for i,t,p in why)
    steps = [("1","Choose an amount","$147, $287 or $478, toward any everyday handyman job."),
             ("2","Pay online","Secure checkout. Right after payment you are taken to a short form."),
             ("3","Add the address","Fill in where the work is and what is needed, or pass the link to the person you are gifting. I contact them and schedule a time.")]
    sc = ''.join(f'<div class="sp-why-card reveal"><div class="wc-icon">{n}</div><b>{esc(t)}</b><p>{esc(p)}</p></div>' for n,t,p in steps)
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> Gift certificates</div>
      <h1 class="sp-h1">Give the gift of a <em>fixed-up home</em></h1>
      <p class="sp-lead">A handyman gift certificate for family, friends or anyone who could use a hand around the house. Pick an amount, pay online, and I take care of the rest.</p>
      <div class="sp-actions"><a class="btn-cta" href="#amounts">Choose an amount</a><a class="btn-ghost-cta" href="tel:{PHONE_TEL}">📞 {PHONE_DISPLAY}</a></div>
    </div>
    <div class="sp-hero-icon"><img src="/images/hero-andrew.jpg" alt="Andrew, owner of Andrew Handyman Services, giving a thumbs up" width="280" height="301" style="border-radius:22px;width:min(280px,100%);height:auto"></div>
  </div>
</section>
<section class="sp-sec" id="amounts">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">Certificates</div><h2 class="section-title">Pick an <em>amount</em></h2></div>
    <div class="sub-plans">{cards}</div>
  </div>
</section>
<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">Why give it</div><h2 class="section-title">A present <em>that gets used</em></h2></div>
    <div class="sp-why">{wc}</div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">How it works</div><h2 class="section-title">Three steps, <em>zero hassle</em></h2></div>
    <div class="sp-why">{sc}</div>
  </div>
</section>
<section class="sp-sec sp-alt">
  <div class="section-wrap">
    <div class="reveal"><div class="section-tag">FAQ</div><h2 class="section-title">Questions <em>about gifts</em></h2></div>
    <div class="sp-faq">{faq}</div>
  </div>
</section>
<section class="cta-wrap">
  <div class="cta-inner">
    <h2 class="cta-title">Know someone who needs a hand?</h2>
    <p class="cta-text">Questions about a gift? Call or text and I will help.</p>
    <div class="cta-btns">
      <a href="#amounts" class="btn-cta">Choose an amount</a>
      <a href="sms:{PHONE_TEL}" class="btn-ghost-cta">💬 Text me</a>
    </div>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
'''
    return head(title, desc, url, extra) + body

def redeem_page():
    url = f'{DOMAIN}/gift/redeem/'
    extra = '''<meta name="robots" content="noindex, nofollow">
<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>
<script>emailjs.init({ publicKey: "AWfp-WF5xgbFiPQ3a" });</script>
<style>.gf label{display:block;font-weight:600;margin:14px 0 6px}.gf input,.gf textarea,.gf select{width:100%;padding:12px 14px;border:1px solid #d9cfbd;border-radius:10px;font:inherit;background:#fff}.gf textarea{min-height:110px}.gf .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:640px){.gf .row{grid-template-columns:1fr}}.gf .btn-cta{border:0;cursor:pointer;margin-top:22px}.gf-ok{display:none;padding:24px;border-radius:14px;background:#e8f5ec;border:1px solid #bfe3c9}</style>
'''
    body = f'''<body>
{nav_html()}
<main>
<section class="sp-hero">
  <div class="section-wrap sp-hero-inner">
    <div>
      <div class="sp-crumbs"><a href="/">Home</a> <span>›</span> <a href="/gift/">Gift certificates</a></div>
      <h1 class="sp-h1">Schedule your <em>gift certificate</em></h1>
      <p class="sp-lead">Thank you! Tell me where the work will be done and what is needed, and I will contact you to schedule a time. <span id="gAmt"></span></p>
    </div>
  </div>
</section>
<section class="sp-sec">
  <div class="section-wrap">
    <div id="gOk" class="gf-ok"><h2>Request received</h2><p>Thank you. I will contact you soon to schedule a time. If you need me sooner, call or text {PHONE_DISPLAY}.</p></div>
    <form id="gForm" class="gf" onsubmit="return gSend(event)" style="max-width:720px">
      <div class="row">
        <div><label for="gbuyer">Your name (who bought the certificate)</label><input id="gbuyer" required></div>
        <div><label for="gbemail">Your email (used at checkout)</label><input id="gbemail" type="email" required></div>
      </div>
      <div class="row">
        <div><label for="gwho">Who will receive the service (name)</label><input id="gwho" required></div>
        <div><label for="gphone">Phone number for scheduling</label><input id="gphone" type="tel" required></div>
      </div>
      <label for="gaddr">Address where the work will be done</label><input id="gaddr" required placeholder="Street, city, ZIP">
      <label for="gneed">What help is needed</label><textarea id="gneed" required placeholder="For example: mount a TV, hang shelves, fix a door"></textarea>
      <label for="gtime">Preferred days or times (optional)</label><input id="gtime">
      <button class="btn-cta" type="submit" id="gBtn">Send my request</button>
    </form>
  </div>
</section>
</main>
{footer_html()}
<script src="/site.js?v={VER}" defer></script>
<script>
var AM={{147:1,287:1,478:1}}, q=new URLSearchParams(location.search).get('amount'), amt=AM[q]?q:'';
if(amt)document.getElementById('gAmt').textContent='Certificate: $'+amt+'.';
function gSend(e){{e.preventDefault();var b=document.getElementById('gBtn');b.disabled=true;b.textContent='Sending...';
var v=function(i){{return document.getElementById(i).value.trim()}};
var msg='*** PAID GIFT CERTIFICATE'+(amt?' $'+amt:'')+' (confirm payment in Stripe by buyer email) ***\\n\\nBuyer: '+v('gbuyer')+' <'+v('gbemail')+'>\\nRecipient: '+v('gwho')+'\\nPhone: '+v('gphone')+'\\nAddress: '+v('gaddr')+'\\nPreferred time: '+(v('gtime')||'not specified')+'\\n\\nHelp needed:\\n'+v('gneed');
emailjs.send('service_984008h','template_5dybn6g',{{from_name:'[GIFT'+(amt?' $'+amt:'')+' PAID] '+v('gwho'),phone:v('gphone'),message:msg,reply_to:v('gbemail')}})
.then(function(){{document.getElementById('gForm').style.display='none';document.getElementById('gOk').style.display='block';window.scrollTo(0,0)}})
.catch(function(){{b.disabled=false;b.textContent='Send my request';alert('Something went wrong. Please call us directly at {PHONE_DISPLAY}')}});return false}}
</script>
</body>
</html>
'''
    return head('Schedule Your Gift Certificate | Andrew Handyman Services', 'Schedule your handyman gift certificate.', url, extra) + body

def main():
    for s in S:
        d = os.path.join('services', s['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(with_cities(page(s)))
    for l in LOCS:
        d = os.path.join('locations', l['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(loc_page(l))
    os.makedirs('about', exist_ok=True)
    open('about/index.html','w',encoding='utf-8').write(about_page())
    os.makedirs('guides/'+GD.SLUG, exist_ok=True)
    open('guides/'+GD.SLUG+'/index.html','w',encoding='utf-8').write(with_cities(guide_page()))
    for a in AD.ARTICLES:
        os.makedirs('guides/'+a['slug'], exist_ok=True)
        open('guides/'+a['slug']+'/index.html','w',encoding='utf-8').write(with_cities(article_page(a)))
    os.makedirs('blog', exist_ok=True)
    open('blog/index.html','w',encoding='utf-8').write(blog_page())
    os.makedirs('gift/redeem', exist_ok=True)
    open('gift/index.html','w',encoding='utf-8').write(gift_page())
    open('gift/redeem/index.html','w',encoding='utf-8').write(redeem_page())
    os.makedirs(RD.SLUG, exist_ok=True)
    open(RD.SLUG+'/index.html','w',encoding='utf-8').write(realtors_page())
    for _loc, _city, _pages in SETS:
      for _d in _pages:
        os.makedirs(f'locations/{_loc}/{_d["slug"]}', exist_ok=True)
        open(f'locations/{_loc}/{_d["slug"]}/index.html','w',encoding='utf-8').write(loc_service_page(_d, _loc, _city, _pages))
    os.makedirs(CD.SLUG, exist_ok=True)
    open(CD.SLUG+'/index.html','w',encoding='utf-8').write(calc_page())
    import builder_data as JB
    os.makedirs(JB.SLUG, exist_ok=True)
    open(JB.SLUG+'/index.html','w',encoding='utf-8').write(builder_page())
    patch_home()
    os.makedirs('subscription', exist_ok=True)
    open('subscription/index.html','w',encoding='utf-8').write(subscription_page())
    os.makedirs('posts', exist_ok=True)
    open('posts/index.html','w',encoding='utf-8').write(posts_index())
    for pr in PD.PROJECTS:
        os.makedirs('posts/'+pr['slug'], exist_ok=True)
        open('posts/'+pr['slug']+'/index.html','w',encoding='utf-8').write(post_page(pr))
    os.makedirs('faq', exist_ok=True)
    open('faq/index.html','w',encoding='utf-8').write(faq_page())
    urls = [DOMAIN + '/', DOMAIN + '/faq/', DOMAIN + '/about/', f'{DOMAIN}/guides/{GD.SLUG}/',] + [f'{DOMAIN}/guides/{a["slug"]}/' for a in AD.ARTICLES] + [f'{DOMAIN}/blog/', f'{DOMAIN}/subscription/', f'{DOMAIN}/gift/', f'{DOMAIN}/{RD.SLUG}/', f'{DOMAIN}/{CD.SLUG}/', f'{DOMAIN}/handyman-job-builder/', f'{DOMAIN}/posts/'] + [f'{DOMAIN}/posts/{p["slug"]}/' for p in PD.PROJECTS] + [f'{DOMAIN}/services/{s["slug"]}/' for s in S] + [f'{DOMAIN}/locations/{l["slug"]}/' for l in LOCS] + [f'{DOMAIN}/locations/{_l}/{d["slug"]}/' for _l,_c,_p in SETS for d in _p]
    import re as _re, html as _html
    _LM = {f'{DOMAIN}/guides/{a["slug"]}/': a['date'] for a in AD.ARTICLES}
    _LM.update({f'{DOMAIN}/posts/{p["slug"]}/': p['date'] for p in PD.PROJECTS})
    _LM.update({f'{DOMAIN}/locations/{c}/': '2026-12-24' for c in ('zephyrhills','dade-city','land-o-lakes','wesley-chapel/wallpaper-installation')})
    def _imgs(u):
        path = u.replace(DOMAIN, '').strip('/')
        f = os.path.join(path, 'index.html') if path else 'index.html'
        try: h = open(f, encoding='utf-8').read()
        except OSError: return ''
        seen, out = set(), ''
        for tag in _re.findall(r'<img[^>]*>', h):
            s = _re.search(r'src="/?(images/[^"]+\.jpg)"', tag); a = _re.search(r'alt="([^"]*)"', tag)
            if not s or s.group(1) in seen or s.group(1).endswith('-sq.jpg'): continue
            seen.add(s.group(1))
            cap = f'<image:title>{_html.escape(_html.unescape(a.group(1)))}</image:title>' if a and a.group(1) else ''
            out += f'<image:image><image:loc>{DOMAIN}/{s.group(1)}</image:loc>{cap}</image:image>'
        return out
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{_LM.get(u, "2026-11-19")}</lastmod>{_imgs(u)}</url>\n' for u in urls) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)

    # --- AI / search discovery files ---
    svc_lines = '\n'.join(f'- [{x["name"]}]({DOMAIN}/services/{x["slug"]}/): {x["lead"]}' for x in S if not x.get('hidden'))
    loc_lines = '\n'.join(f'- [{l["city"]}]({DOMAIN}/locations/{l["slug"]}/)' for l in LOCS)
    art_lines = '\n'.join(f'- [{a["title"]}]({DOMAIN}/guides/{a["slug"]}/)' for a in AD.ARTICLES)
    post_lines = '\n'.join(f'- [{o["title"]}]({DOMAIN}/posts/{o["slug"]}/)' for o in PD.PROJECTS)
    city_lines = '\n'.join(f'- [{d["title"].split(" | ")[0]}]({DOMAIN}/locations/{_l}/{d["slug"]}/)' for _l,_c,_p in SETS for d in _p)
    llms = f"""# Andrew Handyman Services

> Handyman services in Wesley Chapel, Florida and the northern Tampa Bay area (Land O' Lakes, Zephyrhills, Dade City, New Tampa, Lutz, Odessa, Tampa, plus St. Petersburg and Clearwater). Run by Andrew, a local handyman, based in Wesley Chapel. Rated 4.7 on Google (28 reviews); 50 reviews across Google, Facebook, Yelp and Thumbtack. Free estimates. Phone and text: {PHONE_DISPLAY}. Website: {DOMAIN}/

Notes: Andrew does not do work that legally requires a licensed electrician or plumber. Prices are listed only where stated below; otherwise estimates are free.

## Services
{svc_lines}

## Pricing published on the site
- TV mounting (standard drywall): $80 up to 55 inches, $120 for 56 to 65 inches, $150 for 66 to 85 inches, $250 for 86 inches and larger. Concrete, brick or block walls add 10 percent. Instant price: {DOMAIN}/{CD.SLUG}/
- Several jobs in one visit: build the whole to-do list and send it in one request at {DOMAIN}/handyman-job-builder/
- Christmas light installation (professional C9 lights): $7 per linear foot, minimum order $400, a typical whole-roofline home from about $700. Includes installation, takedown in January and storage; the lights belong to the customer. Putting the same lights up again the next year is $5 per foot. 4-year guarantee: burned-out bulbs are replaced free. Price calculator and photos: {DOMAIN}/services/christmas-light-installation/#costcalc
- Media & accent walls: accent wall with TV mounting and mantel from $1,500; full media wall typically $3,500 to $4,000; large custom projects $6,000 to $10,000+. See {DOMAIN}/services/media-accent-walls/
- Handyman subscription: Basic $99/month (up to 2 hours), Plus $199/month (up to 4 hours), Home $299/month (up to 6 hours). Unused hours roll over for up to 3 months. See {DOMAIN}/subscription/
- Gift certificates: $147, $287 or $478 toward handyman work. See {DOMAIN}/gift/
- For realtors, property managers, landlords and senior move agencies: move-in, move-out and turnover repairs, post-inspection fixes, TV and picture hanging, furniture assembly. See {DOMAIN}/{RD.SLUG}/

## Service areas
{loc_lines}

## City service pages (prices, FAQ, local details)
{city_lines}

## Guides and recent projects
- [How to find a handyman in Wesley Chapel]({DOMAIN}/guides/{GD.SLUG}/)
{art_lines}
- [Christmas light installation guide and cost calculator]({DOMAIN}/services/christmas-light-installation/#guide)
- [Blog]({DOMAIN}/blog/)
- [Recent projects]({DOMAIN}/posts/)
{post_lines}

## About and contact
- [About Andrew]({DOMAIN}/about/)
- [FAQ]({DOMAIN}/faq/)
- [Google Business Profile]({GBP_URL})
- Phone and text: {PHONE_DISPLAY}
"""
    open('llms.txt', 'w', encoding='utf-8').write(llms)
    bots = ['OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Applebot-Extended', 'Bingbot', 'Googlebot']
    rb = 'User-agent: *\nAllow: /\n\n' + ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + f'Sitemap: {DOMAIN}/sitemap.xml\n'
    open('robots.txt', 'w').write(rb)
    open('tools/_nav.html', 'w', encoding='utf-8').write(nav_html())
    open('tools/_footer.html', 'w', encoding='utf-8').write(footer_html())
    print('built', len(S), 'service pages')

if __name__ == '__main__':
    main()
