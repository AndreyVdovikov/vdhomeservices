# City + service pages for St. Petersburg and Clearwater (same scheme as zeph_data.py).
FAQ_EST = None

def _tv(city, loc, intro, paras, cards, faq):
    return dict(slug='tv-mounting', svc='tv-shelf-mounting',
        title=f'TV Mounting in {city}, FL – From $80 | Andrew Handyman',
        desc=f'TV mounting in {city}, FL: drywall, block and concrete walls, cords hidden, lanai TVs. Prices from $80, free estimate: (656) 231-1836.',
        h1=f'TV Mounting in <em>{city}, FL</em>', lead=intro, tag='TV mounting',
        h2='A TV on the wall, <em>done right the first time</em>', paras=paras, cards=cards,
        links=[('/tv-mounting-cost-calculator/', 'TV mounting cost calculator'), ('/services/tv-shelf-mounting/', 'TV, shelf & curtain rod mounting'), ('/guides/how-to-mount-a-tv-height-wall-types/', 'Guide: TV height and wall types')], faq=faq)

def _paint(city, loc, intro, paras, cards, faq):
    return dict(slug='painting', svc='painting',
        title=f'House Painting in {city}, FL | Andrew Handyman',
        desc=f'Interior and exterior painting in {city}, FL: repairs first, clean edges, cabinets and trim. Free estimate: (656) 231-1836.',
        h1=f'House Painting in <em>{city}, FL</em>', lead=intro, tag='Painting',
        h2='Paint that lasts, <em>prepared properly</em>', paras=paras, cards=cards,
        links=[('/services/painting/', 'Interior & exterior painting'), ('/services/cabinet-painting-renovation/', 'Cabinet painting & renovation'), ('/services/wood-rot-repair/', 'Wood rot & damage repair')], faq=faq)

def _xmas(city, loc, intro, paras, cards, faq):
    return dict(slug='christmas-lights', svc='christmas-light-installation',
        title=f'Christmas Light Installation in {city}, FL – $7/ft | Andrew Handyman',
        desc=f'Christmas light installation in {city}, FL: professional C9 lights, $7 per foot, installed, taken down in January and stored. 4-year bulb guarantee. Free estimate: (656) 231-1836.',
        h1=f'Christmas Light Installation in <em>{city}, FL</em>', lead=intro, tag='Christmas lights',
        h2='Lights up, taken down, <em>stored for next year</em>', paras=paras, cards=cards,
        links=[('/services/christmas-light-installation/', 'Christmas light installation: prices and photos'), ('/services/christmas-light-installation/#costcalc', 'Christmas lights price calculator'), ('/#reviews', 'Customer reviews')], faq=faq)

def _shut(city, loc, intro, paras, cards, faq):
    return dict(slug='hurricane-shutters', svc='hurricane-shutters',
        title=f'Hurricane Shutter Installation in {city}, FL | Andrew Handyman',
        desc=f'Custom-fit hurricane shutter installation in {city}, FL. Book before storm season, free estimate: (656) 231-1836.',
        h1=f'Hurricane Shutter Installation in <em>{city}, FL</em>', lead=intro, tag='Hurricane shutters',
        h2='Ready before the storm, <em>not during it</em>', paras=paras, cards=cards,
        links=[('/services/hurricane-shutters/', 'Hurricane shutter installation'), ('/services/window-screen-repair/', 'Window & door screen repair'), ('/services/wood-rot-repair/', 'Wood rot & damage repair')], faq=faq)

XM_CARDS = [('🎄', 'Installed, taken down, stored', 'I put the lights up, take them down in January and store them until next season. Nothing is left on your roof.'), ('💰', '$7 per foot, from $400', 'Installation, takedown and storage included. A typical whole-roofline home starts at about $700. Next year the same lights go back up for $5 per foot.'), ('🛡️', '4-year bulb guarantee', 'If a bulb burns out within four years, I replace it at no charge. The lights are yours.'), ('📸', 'Photo estimate', 'Text a photo of the house and I will measure the roofline from it and tell you the price.')]
XM_FAQ_COMMON = [('How much does Christmas light installation cost?', 'Professional C9 installation is $7 per linear foot, including January takedown and storage, with a minimum order of $400. A typical home with a full roofline starts at about $700. Text a photo for an exact price.'), ('Who owns the lights?', 'You do. After the season I store them for you, and next year they go back up for $5 per foot.')]

CITIES = [
 dict(LOC='st-petersburg', CITY='St. Petersburg', PAGES=[
  _tv('St. Petersburg', 'st-petersburg',
      'I mount TVs in St. Petersburg houses, condos and townhomes. Pick your TV size in the price calculator, or text a photo of the wall and I will confirm the price.',
      ['St. Pete has a lot of older concrete block houses and bungalows, plus many condos and townhomes. The wall decides the method: drywall on studs is the quickest, while block and concrete need masonry anchors and a little more time, which is why those walls add ten percent. In a condo I check the building rules and work quietly and cleanly.',
       'Many homes here have a TV on a screened lanai or in a Florida room. Use an outdoor-rated set or a protected spot, and tell me the wall type when you ask for a price. I can hide the cables with a paintable cord cover, or run low-voltage cables inside the wall.'],
      [('📏', 'Priced by screen size', '$80 up to 55 inches, $120 to 65 inches, $150 to 85 inches, $250 for larger screens. The calculator shows your number.'), ('🧱', 'Block, concrete or drywall', 'Anchors chosen for your actual wall. Masonry walls add ten percent.'), ('🔌', 'Clean cables', 'Cord cover or in-wall routing for HDMI and similar low-voltage cables. No electrical work.')],
      [('How much does TV mounting cost in St. Petersburg?', 'For drywall, $80 up to 55 inches, $120 for 56 to 65 inches, $150 for 66 to 85 inches and $250 for larger screens. Concrete block and brick walls add ten percent. The calculator on my site shows your exact price.'), ('Can you mount a TV in a condo?', 'Yes. Check your association rules about drilling and work hours first, and tell me the wall type so I bring the right anchors.'), ('Do you mount TVs on a lanai?', 'Yes, with an outdoor-rated TV or a protected spot. Tell me the wall type when you ask for the price.')]),
  _paint('St. Petersburg', 'st-petersburg',
      'Interior and exterior painting in St. Petersburg: older bungalows, block homes, condos and townhomes. I repair first, then paint, and text photos get you a clear estimate.',
      ['Sun, salt air and humidity are hard on paint near the water. Peeling trim, chalky stucco and soft wood at window sills are common in older St. Pete homes. Painting over damage hides it for a season, so I check the surface before I quote and tell you what to repair first.',
       'Inside, the usual jobs are repainting after a move, covering old patches, refreshing a kitchen or living room and painting trim and doors. I patch and sand holes so the repair disappears, and I can paint dated kitchen cabinets for a big change at a fraction of the cost of replacing them.'],
      [('🪵', 'Repair first', 'Rotted trim, cracks and damaged drywall are fixed before painting so the paint does not fail.'), ('🏠', 'Interior and exterior', 'Rooms, ceilings, trim, doors and exterior touch-ups.'), ('🍽️', 'Cabinet painting', 'A new look for dated cabinets without replacing them.'), ('🎨', 'Clean, tidy work', 'Furniture protected, edges taped, mess gone when I leave.')],
      [('How much does house painting cost in St. Petersburg?', 'Estimates are free. The price depends on the size, the condition of the surfaces and the repairs needed first. Text photos to (656) 231-1836 and I will tell you what to expect.'), ('Can you paint just one room or the trim?', 'Yes. Many jobs are a single room, trim, a door or cabinets. You do not need to paint the whole house.'), ('Do you repair rotted trim before painting?', 'Yes. I replace the damaged section first, then prime and paint it.')]),
  _xmas('St. Petersburg', 'st-petersburg',
      'Professional C9 Christmas lights for St. Petersburg homes: installed, taken down in January and stored until next year, at $7 per foot.',
      ['Putting lights on a roof is slow, risky work, and most people give up after one tangled season. I measure your roofline, cut the lights to fit and clip them on neatly, so you get clean straight lines and no leftover cut ends. In St. Pete I schedule a planned visit with a time window and confirm the price from photos before I come.',
       'You own the lights. In January I take them down and store them, and next season they go back up for $5 per foot. A 4-year guarantee covers any bulb that burns out.'],
      XM_CARDS, [('Do you install Christmas lights in St. Petersburg?', 'Yes. Text a photo of the house to (656) 231-1836 and I will confirm the price and the date.')] + XM_FAQ_COMMON),
  _shut('St. Petersburg', 'st-petersburg',
      'Custom-fit hurricane shutters for St. Petersburg homes. Booking before storm season gives you more choice and avoids the last-minute rush.',
      ['St. Petersburg sits on a peninsula, so storm surge and wind are a real part of owning a home here. Shutters are cheapest and easiest to install when there is no storm in the forecast. I measure each opening, check the wall around it and install the shutters so they fit tight and are ready to close when you need them.',
       'Atlantic hurricane season runs from June 1 to November 30. Booking early means a calm schedule instead of a rush when a storm is already in the Gulf. Send photos of your windows and doors and I will tell you what to expect.'],
      [('📐', 'Measured to fit', 'Each opening measured individually, not guessed.'), ('🧰', 'Solid mounting', 'I check the wall and use anchors suited to it.'), ('🗓️', 'Planned visit', 'A scheduled time window, confirmed ahead.')],
      [('When should I book hurricane shutters?', 'Before the season. Hurricane season runs June 1 to November 30, and booking well ahead gives you more choice and avoids the rush.'), ('Do you serve St. Petersburg?', 'Yes. Call or text (656) 231-1836 with your address and I will confirm the schedule.')]),
 ]),
 dict(LOC='clearwater', CITY='Clearwater', PAGES=[
  _tv('Clearwater', 'clearwater',
      'I mount TVs in Clearwater homes, condos and townhomes. Pick your TV size in the price calculator, or text a photo of the wall and I will confirm the price.',
      ['Clearwater has everything from beach condos to family subdivisions like Countryside. The wall decides the method: drywall on studs is quickest, and block or concrete needs masonry anchors and more time, so those walls add ten percent. In a condo I follow your building rules and keep the work clean and quiet.',
       'Lanai and Florida-room TVs are common here. Use an outdoor-rated set or a protected spot and tell me the wall type when you request a price. I can hide the cables with a paintable cord cover or route low-voltage cables inside the wall.'],
      [('📏', 'Priced by screen size', '$80 up to 55 inches, $120 to 65 inches, $150 to 85 inches, $250 for larger screens.'), ('🧱', 'Block, concrete or drywall', 'Anchors chosen for your real wall. Masonry adds ten percent.'), ('🔌', 'Clean cables', 'Cord cover or in-wall routing for HDMI and similar cables. No electrical work.')],
      [('How much does TV mounting cost in Clearwater?', 'For drywall, $80 up to 55 inches, $120 for 56 to 65 inches, $150 for 66 to 85 inches and $250 for larger screens. Block and brick add ten percent. The calculator shows your exact price.'), ('Can you mount a TV in a beach condo?', 'Yes. Check your association rules about drilling and work hours, and tell me the wall type so I bring the right anchors.'), ('Do you mount TVs outdoors or on a lanai?', 'Yes, with an outdoor-rated TV or a protected spot. Tell me the wall type when you ask for a price.')]),
  _paint('Clearwater', 'clearwater',
      'Interior and exterior painting in Clearwater: repairs first, then clean paint work. Text photos and I will give you a clear estimate.',
      ['Salt air, strong sun and humidity wear paint out faster close to the Gulf. Peeling trim, chalky stucco and soft wood at the sills are the usual signs. I check the surface before I quote and repair what is damaged first, so the new paint lasts.',
       'Inside, I repaint rooms, cover patches, refresh kitchens and living rooms, and paint trim and doors. Dated cabinets can be painted for a big change at a lower cost than replacing them. If your community has an HOA, check the approved colors before exterior painting.'],
      [('🪵', 'Repair first', 'Rotted trim, cracks and damaged drywall fixed before painting.'), ('🏠', 'Interior and exterior', 'Rooms, ceilings, trim, doors and exterior touch-ups.'), ('🍽️', 'Cabinet painting', 'A new look for dated cabinets without replacing them.'), ('🎨', 'Clean, tidy work', 'Edges taped, furniture protected, mess gone when I leave.')],
      [('How much does house painting cost in Clearwater?', 'Estimates are free. The price depends on the size, the condition of the surfaces and the repairs needed first. Text photos to (656) 231-1836.'), ('Can you paint just a few rooms?', 'Yes. Many jobs are one room, the trim, a door or cabinets.'), ('Do you work in communities with an HOA?', 'Yes. Check your approved colors and rules before exterior work, and I will follow them.')]),
  _xmas('Clearwater', 'clearwater',
      'Professional C9 Christmas lights for Clearwater homes: installed, taken down in January and stored until next year, at $7 per foot.',
      ['I measure your roofline, cut the lights to fit and clip them on neatly, so you get clean lines and no tangled wires or leftover ends. In Clearwater I schedule a planned visit with a time window and confirm the price from photos before I come.',
       'You own the lights. In January I take them down and store them, and next year they go back up for $5 per foot. A 4-year guarantee covers any bulb that burns out.'],
      XM_CARDS, [('Do you install Christmas lights in Clearwater?', 'Yes. Text a photo of the house to (656) 231-1836 and I will confirm the price and the date.')] + XM_FAQ_COMMON),
  _shut('Clearwater', 'clearwater',
      'Custom-fit hurricane shutters for Clearwater homes. Booking before storm season gives you more choice and avoids the last-minute rush.',
      ['Clearwater homes close to the water take wind and storm surge seriously. Shutters are easiest and cheapest to install when no storm is in the forecast. I measure each opening, check the wall around it and install the shutters so they fit tight and are ready when you need them.',
       'Atlantic hurricane season runs from June 1 to November 30. Booking early means a calm schedule. Send photos of your windows and doors and I will tell you what to expect, and I can also repair worn window and lanai screens in the same visit.'],
      [('📐', 'Measured to fit', 'Each opening measured individually.'), ('🧰', 'Solid mounting', 'I check the wall and use suitable anchors.'), ('🪟', 'Screens too', 'Window and lanai screen repair in the same visit.')],
      [('When should I book hurricane shutters?', 'Before the season. Hurricane season runs June 1 to November 30, and booking early gives you more choice.'), ('Do you serve Clearwater?', 'Yes. Call or text (656) 231-1836 with your address and I will confirm the schedule.')]),
 ]),
]

# SEO: strengthen the St. Petersburg hurricane shutter page ("St. Pete" is how people search for it)
for _c in CITIES:
    if _c['LOC'] != 'st-petersburg':
        continue
    for _d in _c['PAGES']:
        if _d['slug'] != 'hurricane-shutters':
            continue
        _d['title'] = 'Hurricane Shutter Installation | St. Pete & St. Petersburg FL'
        _d['desc'] = 'Hurricane shutter installation in St. Pete and St. Petersburg, FL: custom-fit, measured and mounted before storm season. Free estimate: (656) 231-1836.'
        _d['h1'] = 'Hurricane Shutter Installation in <em>St. Pete (St. Petersburg), FL</em>'
        _d['paras'] = _d['paras'] + [
            'Before any shutter goes up I look at the wall it is fastened to. Block, stucco and wood walls each need different anchors, and rotted wood around a window frame has to be repaired first or the shutter has nothing solid to hold. If I find soft wood, I tell you and can fix it in the same visit.']
        _d['cards'] = _d['cards'] + [('🪵', 'Rot fixed first', 'Soft wood around windows and doors repaired before shutters are fastened to it.')]
        _d['links'] = _d['links'] + [('/posts/hurricane-shutter-installation/', 'Project: hurricane shutter installation')]
        _d['faq'] = _d['faq'] + [
            ('What do you check before installing hurricane shutters?', 'I measure each opening, check that it is square and look at the wall and frame around it, including any rot or damage. Then I choose anchors that suit the wall and confirm the plan with you.'),
            ('Can you install shutters on block, stucco or wood walls?', 'Yes. The wall type decides the anchors and the method, and I check it before I quote so there are no surprises on installation day.'),
            ('Can you repair rotted wood around my windows before the shutters go on?', 'Yes. Rotted frames and trim can be repaired in the same visit, so the shutters are fastened to solid material.')]
