# "Build your job list" page. One visit, many small jobs.
# Only prices Andrey has confirmed are shown. Jobs without a price are listed as "priced after a photo".
SLUG = 'handyman-job-builder'
TITLE = 'Handyman Job Builder: Build Your To-Do List & Price – Wesley Chapel, FL'
DESC = 'Pick every job on your list, from TV mounting and drywall patches to furniture assembly and Christmas lights, see the prices that are fixed and send the whole list in one request. Wesley Chapel and Tampa Bay.'
H1 = 'Build your <em>job list</em>'
LEAD = 'Tick everything that needs doing around the house, set how many, and send the whole list in one go. Most jobs show a price range right away. The rest get a free estimate after a quick photo.'

# Christmas lights (source: Andrey): $7 per linear foot, minimum order $400.
LIGHTS_PER_FT = 7
LIGHTS_MIN = 400
# Media & accent walls (source: Andrey).
MEDIA = [
    {'id': 'accent', 'label': 'Accent wall + TV mount + mantel', 'lo': 1500, 'hi': None},
    {'id': 'full',   'label': 'Full media wall with shelves or cabinets', 'lo': 3500, 'hi': 4000},
    {'id': 'large',  'label': 'Large custom build', 'lo': 6000, 'hi': 10000},
]

# Per-unit prices from Andrey (2026-12-15). lo/hi are per unit; lo=None means "priced after a photo".
# kind: count (stepper), sqft (area input), table (fixed price by count, see 'table'), none (just a tick).
FAN_NOTE = 'Assembly only. Wiring and connection to power are done by a licensed electrician.'
ITEMS = [
    dict(id='furniture-assembly', name='Furniture assembly', icon='furniture.svg', kind='count', unit='pieces', lo=60, hi=100),
    dict(id='drywall-repair', name='Drywall hole repair', icon='drywall.svg', kind='count', unit='holes', lo=50, hi=100, tag='$50 small to $100 large hole'),
    dict(id='picture-hanging', name='Pictures, mirrors and art', icon='pictures.svg', kind='count', unit='items', lo=60, hi=80),
    dict(id='curtain-blind-installation', name='Curtains, blinds and shades', icon='curtain.svg', kind='count', unit='windows', lo=60, hi=80),
    dict(id='ceiling-fan', name='Ceiling fan assembly', icon='fan.svg', kind='table', unit='fans', table={1: 150, 2: 200}, max=2, note=FAN_NOTE, tag='$150 for one, $200 for two'),
    dict(id='light-fixture', name='Light fixture assembly', icon='light.svg', kind='count', unit='fixtures', lo=120, hi=150, note=FAN_NOTE),
    dict(id='lock', name='Door lock replacement', icon='lock.svg', kind='count', unit='locks', lo=150, hi=150),
    dict(id='door-installation', name='Door installation', icon='door.svg', kind='count', unit='doors', lo=150, hi=150),
    dict(id='door-painting', name='Door painting', icon='painting.svg', kind='count', unit='doors', lo=100, hi=100),
    dict(id='painting', name='Interior or exterior painting', icon='painting.svg', kind='sqft', rate=2, tag='From $2 per sq ft + materials', note='Plus paint and materials. Final square footage is confirmed on site.'),
    dict(id='garage-storage', name='Garage overhead storage rack (4x8)', icon='shelving.svg', kind='count', unit='racks', lo=200, hi=200),
    dict(id='window', name='Window replacement', icon='window.svg', kind='count', unit='windows', lo=200, hi=200),
    # priced after a photo
    dict(id='closet-shelving', name='Closet shelving', icon='shelving.svg', kind='none', lo=None),
    dict(id='baseboard-molding-trim', name='Baseboard, molding and trim', icon='trim.svg', kind='none', lo=None),
    dict(id='grab-bars-handrails-ramps', name='Grab bars, handrails and ramps', icon='grabbar.svg', kind='count', unit='bars or rails', lo=None),
    dict(id='window-screen-repair', name='Window and door screens', icon='screen.svg', kind='count', unit='screens', lo=None),
    dict(id='wood-rot-repair', name='Wood rot and damage repair', icon='wood.svg', kind='none', lo=None),
    dict(id='appliance-repair', name='Appliance repair or replacement', icon='appliance.svg', kind='count', unit='appliances', lo=None),
    dict(id='cabinet-painting-renovation', name='Cabinet painting and renovation', icon='cabinets.svg', kind='none', lo=None),
    dict(id='flooring-installation', name='Flooring installation', icon='floor.svg', kind='none', lo=None),
    dict(id='fence-repair', name='Fence repair', icon='fence.svg', kind='none', lo=None),
    dict(id='deck-repair', name='Deck repair', icon='deck.svg', kind='none', lo=None),
    dict(id='hurricane-shutters', name='Hurricane shutters', icon='shutters.svg', kind='count', unit='windows or doors', lo=None),
    dict(id='mailbox-replacement-repair', name='Mailbox replacement or repair', icon='mailbox.svg', kind='none', lo=None),
    dict(id='leather-vinyl-repair', name='Leather and vinyl repair', icon='leather.svg', kind='count', unit='items', lo=None),
    dict(id='new-kitchen-installation', name='New kitchen installation', icon='kitchen.svg', kind='none', lo=None),
]

INTRO = [
 "Most people do not call a handyman for one thing. They call when the list on the fridge gets long enough: a TV that still sits on the floor, a hole in the drywall from the old towel bar, a bookcase in a box, blinds that never went up. This page turns that list into one request, so I can plan the visit, bring the right tools and materials, and do as much as possible in a single trip.",
 "Most everyday jobs show a price range as soon as you tick them: TV mounting by screen size, furniture by the piece, drywall by the hole, pictures and curtains by the item, painting by the square foot. Bigger repairs depend on what I find on site, so those go on the list without a number, and I send you a flat price for the whole visit after a photo or a quick look. I do not charge by the hour, and the estimate is free.",
]

FAQ = [
 ("Can you do several small jobs in one visit?", "Yes, and that is the cheapest way to book. One trip, one set-up and one flat price for the whole list costs less than separate visits for each job."),
 ("Why do some jobs show a range and others no price at all?", "Small jobs like furniture assembly or a drywall hole have a usual range, and where you land in it depends on the size and how tricky the job is. Bigger repairs such as wood rot, fences or decks depend on what I find, so I price them after a photo or a short look. The estimate is free."),
 ("Do you wire ceiling fans and light fixtures?", "No. I assemble fans and fixtures. Wiring and connecting them to power is electrical work, and that part is done by a licensed electrician."),
 ("Is the total on this page final?", "It is an estimate. I confirm the final flat price for the whole list before any work starts, so there are no surprises."),
 ("Do you charge by the hour?", "No. You get one flat price for the list. If something hidden changes the job, I tell you before I go on."),
 ("What if my job is not on the list?", "Leave your number and mention it when I call back, or text me a photo. If it does not need a licensed electrician or plumber, there is a good chance I do it."),
]
