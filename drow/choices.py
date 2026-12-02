"""All the options shown on the client form.

Edit these lists to change what clients can pick. The form, the server-side
validation and the Excel export all read from here, so there is one place to
change things.
"""

INSIDE_AMENITIES = [
    "Master bedroom with attached bath",
    "Kids' bedroom",
    "Guest bedroom",
    "Living room",
    "Family / upper living",
    "Dining area",
    "Modular kitchen",
    "Work area (back kitchen)",
    "Store room",
    "Prayer room",
    "Home office / study",
    "Home theatre",
    "Home gym",
    "Walk-in wardrobe",
    "Laundry / utility room",
    "Home elevator",
    "Smart home automation",
    "Central air conditioning",
]

OUTER_AMENITIES = [
    "Car porch / parking",
    "Sit-out / veranda",
    "Balcony",
    "Open terrace",
    "Garden & landscaping",
    "Central courtyard",
    "Swimming pool",
    "Kids' play area",
    "Outdoor seating / gazebo",
    "Compound wall & gate",
    "Solar panels",
    "Rainwater harvesting",
    "Well / borewell",
    "CCTV & security",
    "EV charging point",
]

FLOORS = [
    "Ground floor only",
    "G + 1",
    "G + 2",
    "G + 3 or more",
    "Not sure yet",
]

TIMELINES = [
    "Within 6 months",
    "6 - 12 months",
    "12 - 18 months",
    "18 - 24 months",
    "More than 2 years",
    "Not sure yet",
]

ARCH_STYLES = [
    "Contemporary",
    "Modern",
    "Colonial",
    "Traditional Kerala",
    "Minimalist",
    "Tropical",
    "Mediterranean",
    "Industrial",
    "Not sure - help me choose",
    "Other",
]

LAND_STATUS = [
    "I own the land",
    "I am buying the land",
    "I don't have land yet",
]

# "Is the land in your own name?" on the Resources step
LAND_OWNERSHIP = [
    "Yes, in my own name",
    "Joint name (me + family)",
    "No, in a family member's name",
    "No, other",
]

# "Do you have a site plan?" on the Resources step
SITE_PLAN = ["Yes", "No"]

AREA_UNITS = ["Cent", "Sq.ft", "Sq.m", "Acre"]

PLOT_SHAPES = ["Rectangle / square", "Irregular", "Corner plot", "Not sure"]

PLOT_SLOPES = ["Flat", "Gentle slope", "Steep slope", "Not sure"]

CURRENCIES = ["INR", "AED", "USD", "SAR", "QAR", "OMR", "KWD", "BHD", "GBP", "EUR"]

BUDGET_FLEX = [
    "Fixed - cannot go above",
    "Can stretch a little",
    "Flexible for the right home",
]

FUNDING = ["Own funds", "Home loan", "Own funds + home loan", "Not decided"]

CONTACT_METHODS = ["WhatsApp", "Phone call", "Email"]

STATUSES = [
    "New",
    "Under review",
    "Options shared",
    "Way forward agreed",
    "Closed",
]


# What the client sees on the status page for each team status
CLIENT_STATUS = {
    "New": ("Received", "We have received your DROW. Our team will review it soon."),
    "Under review": ("Under review", "Our technical team is studying your Dream and Resources."),
    "Options shared": ("Options shared", "We have shared design options with you."),
    "Way forward agreed": ("Way forward agreed", "We have agreed the way forward together."),
    "Closed": ("Closed", "This enquiry is closed. Thank you for choosing Intelligent House Owner."),
}

# How the client can answer a message on the status page
REPLY_KINDS = {
    "": "No reply needed",
    "1": "YES / No buttons",
    "slots": "3 preferred meeting times",
    "invites": "OK + pick a slot for each meeting in the message",
}

# Last choice under every meeting of an "invites" message
INVITE_NONE = "None of these times suit me, please call me"

# Ready-made messages the team can drop into "Message to client" and then edit.
# (name, text, reply kind). [Client's Name] is filled in automatically.
# For the "invites" reply, the client's choices are read from the message itself:
# a line "Invitation 1: Title (...)" starts a meeting, and each "Option 1: date, time"
# line below it is one choice. So the team can change the dates for each client.
MESSAGE_TEMPLATES = [
    ("Land surveyed - architect & blueprint meeting invitations", """Your dream home just got one step closer 🏡

Dear [Client's Name],

Your land has been surveyed, and the exciting part begins now.

Intelligent House Owner makes one promise to everyone who dreams of a home: we save your time, money and effort, at every stage.

Today you get your very first chance to check that promise for yourself.

How it starts
Our architect first sketches a rough layout plan shaped around your dream. If you love it, your detailed drawings cost just ₹38 per sq ft, and they include:

• Floor plan
• 3D elevations
• Sections
• Materials details
• Doors & windows details
• First floor and second floor slab electrical drawing

Not feeling the saving? You are free to stop right here, with our heartfelt thanks. No pressure at all.

But if you feel it, two invitations are waiting for you:

✨ Invitation 1: Meet Your Architect (about 45 minutes)
Before the rough layout plan, we sit down to discuss your requirements, so the plan is built around the way you want to live.

Please choose a slot:

• Option 1: Friday, 4 December 2026, 3:00 PM - 3:45 PM
• Option 2: Saturday, 5 December 2026, 3:00 PM - 3:45 PM
• Option 3: Sunday, 6 December 2026, 3:00 PM - 3:45 PM

🔑 Invitation 2: Your Journey Blueprint Meeting (about 3 hours)
A step-by-step walkthrough of your entire journey:

1. Journey blueprint: every step from design to key handover
2. Expertise: the experts who will work on your home
3. Profiles: who they are and what they have built
4. Budget: your total budget and the budget for each phase
5. Time: completion time for each phase
6. Three irresistible benefits of building with Intelligent House Owner
7. Your bonus: what we are providing on top

You will also see Next Track, where you follow your home's progress yourself.

Please choose a slot:

• Option 1: Friday, 11 December 2026, 3:00 PM - 6:00 PM
• Option 2: Saturday, 12 December 2026, 3:00 PM - 6:00 PM
• Option 3: Sunday, 13 December 2026, 3:00 PM - 6:00 PM

To step in, simply reply "OK" with your preferred slots.

We can't wait to start building your dream with you.

Warm regards,
Team Intelligent House Owner""", "invites"),
    ("After site visit - schedule online meeting", """Dear [Client's Name],

Greetings from Intelligent House.

Our architect recently visited your site and completed the preliminary analysis. We would like to schedule an online meeting via Google Meet (lasting up to 45 minutes) to discuss our initial findings and outline the next steps for your project.

Could you please share three preferred time slots that work best for you over the coming days? Once you confirm, we will send over the meeting link accordingly.

1. Option 1: [Date & Time]
2. Option 2: [Date & Time]
3. Option 3: [Date & Time]

Looking forward to your response.

Best regards,
Team Intelligent House""", "slots"),
    ("Minutes of meeting - next steps & charges", """Dear [Client's Name],

Thank you for your time in today's meeting. Please find the minutes and the next steps below.

Minutes of the meeting
• [Point discussed 1]
• [Point discussed 2]
• [Point discussed 3]

Next steps

1. From your side - Documentation and Site Survey
• Please arrange the land documents: [list of documents].
• Please get the site plan survey done by a licensed surveyor and share the survey drawing with us.
• Survey charges: [Amount] (paid directly to the surveyor).

2. Designing
• Once we receive the survey, our architect will start the design based on your Dream and Resources.
• Design charges: [Amount]

3. Detail drawings
• After you approve the design, we will prepare the detail drawings ([e.g. working, structural, electrical, plumbing]).
• Detail drawing charges: [Amount]

[Other stages / charges]

If you are happy to go ahead as above, please reply "YES".

Best regards,
Team Intelligent House""", "1"),
    ("Resources gap - confirm before site visit", """Dear Sir,

As per our standard process, the next step is to schedule a site visit by our architect.

However, based on our preliminary analysis of your Dream and the Resources you've shared, we noticed that your proposed home (approximately 4,500-5,000 sq. ft.) may not be achievable within your current resources.

Before proceeding with the site visit, we would like to confirm one important point.

You may choose either to:

• Align your dream with your current resources, or
• Enhance your resources to achieve your dream.

If you're willing to proceed with either of these, simply reply "YES".

Our architect will visit your site and present the best possible design options based on your Dream and Resources. You can then choose the option that best suits your priorities. We will also prepare a rough conceptual plan for your selected option.

This entire process, including the site visit, option presentation, and rough conceptual plan, is complimentary.

If neither is an option, we completely understand. Thank you for considering Intelligent House Owner. We sincerely appreciate the opportunity and wish you all the very best.""", "1"),
]
