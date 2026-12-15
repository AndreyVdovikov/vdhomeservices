# "Build your job list" page. One visit, many small jobs.
# Only prices Andrey has confirmed are shown (TV mounting, Christmas lights, media walls).
# Everything else is listed as "priced after a photo" until he gives numbers.
SLUG = 'handyman-job-builder'
TITLE = 'Handyman Job Builder: Build Your To-Do List & Price – Wesley Chapel, FL'
DESC = 'Pick every job on your list, from TV mounting and drywall patches to furniture assembly and Christmas lights, see the prices that are fixed and send the whole list in one request. Wesley Chapel and Tampa Bay.'
H1 = 'Build your <em>job list</em>'
LEAD = 'Tick everything that needs doing around the house, set how many, and send the whole list in one go. Jobs with a fixed price show it right away. The rest get a free estimate after a quick photo.'

# Christmas lights (source: Andrey): $7 per linear foot, minimum order $400.
LIGHTS_PER_FT = 7
LIGHTS_MIN = 400
# Media & accent walls (source: Andrey).
MEDIA = [
    {'id': 'accent', 'label': 'Accent wall + TV mount + mantel', 'lo': 1500, 'hi': None},
    {'id': 'full',   'label': 'Full media wall with shelves or cabinets', 'lo': 3500, 'hi': 4000},
    {'id': 'large',  'label': 'Large custom build', 'lo': 6000, 'hi': 10000},
]

# Jobs priced after a photo. unit = what the quantity counts (None = no counter).
# Order roughly follows how often people ask for them.
QUOTE = [
    ('drywall-repair', 'Drywall repair', 'holes or patches', 'drywall.svg'),
    ('furniture-assembly', 'Furniture assembly', 'pieces', 'furniture.svg'),
    ('picture-hanging', 'Pictures, mirrors and art', 'items', 'pictures.svg'),
    ('curtain-blind-installation', 'Curtains, blinds and shades', 'windows', 'curtain.svg'),
    ('painting', 'Interior or exterior painting', 'rooms or walls', 'painting.svg'),
    ('door-installation', 'Door install or repair', 'doors', 'door.svg'),
    ('baseboard-molding-trim', 'Baseboard, molding and trim', None, 'trim.svg'),
    ('garage-closet-shelving', 'Garage and closet shelving', 'shelving units', 'shelving.svg'),
    ('grab-bars-handrails-ramps', 'Grab bars, handrails and ramps', 'bars or rails', 'grabbar.svg'),
    ('window-screen-repair', 'Window and door screens', 'screens', 'screen.svg'),
    ('wood-rot-repair', 'Wood rot and damage repair', None, 'wood.svg'),
    ('appliance-repair', 'Appliance repair or replacement', 'appliances', 'appliance.svg'),
    ('cabinet-painting-renovation', 'Cabinet painting and renovation', None, 'cabinets.svg'),
    ('flooring-installation', 'Flooring installation', None, 'floor.svg'),
    ('fence-repair', 'Fence repair', None, 'fence.svg'),
    ('deck-repair', 'Deck repair', None, 'deck.svg'),
    ('hurricane-shutters', 'Hurricane shutters', 'windows or doors', 'shutters.svg'),
    ('mailbox-replacement-repair', 'Mailbox replacement or repair', None, 'mailbox.svg'),
    ('leather-vinyl-repair', 'Leather and vinyl repair', 'items', 'leather.svg'),
    ('new-kitchen-installation', 'New kitchen installation', None, 'kitchen.svg'),
]

INTRO = [
 "Most people do not call a handyman for one thing. They call when the list on the fridge gets long enough: a TV that still sits on the floor, a hole in the drywall from the old towel bar, a bookcase in a box, blinds that never went up. This page turns that list into one request, so I can plan the visit, bring the right tools and materials, and do as much as possible in a single trip.",
 "Some jobs have a fixed price, and you see it as soon as you tick them. TV mounting is priced by screen size, Christmas lights by the foot, and media walls by the kind of build. Everything else depends on what I find on site, so those jobs go on the list without a number, and I send you a flat price for the whole visit after a photo or a quick look. I do not charge by the hour, and the estimate is free.",
]

FAQ = [
 ("Can you do several small jobs in one visit?", "Yes, and that is the cheapest way to book. One trip, one set-up and one flat price for the whole list costs less than separate visits for each job."),
 ("Why do some jobs show a price and others do not?", "TV mounting, Christmas lights and media walls have standard prices, so the page shows them right away. Drywall, painting, doors and most repairs depend on the size of the damage and the materials, so I price them after a photo or a short look. The estimate is free."),
 ("Is the total on this page final?", "It is an estimate. I confirm the final flat price for the whole list before any work starts, so there are no surprises."),
 ("Do you charge by the hour?", "No. You get one flat price for the list. If something hidden changes the job, I tell you before I go on."),
 ("What if my job is not on the list?", "Leave your number and mention it when I call back, or text me a photo. If it does not need a licensed electrician or plumber, there is a good chance I do it."),
]
