# The "Pro Enough" Guide to Ham Radio & Emergency Communications

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! This guide is for anyone who has ever watched the bars on their phone drop to "SOS only" during a storm and thought, *I should have a plan for this.* Maybe you're a student who's curious about radio, a parent who wants the family to be able to find each other after a power outage, or someone who keeps hearing that "ham radio is what works when everything else fails" and wants to know whether that's true (mostly yes, with some important fine print).

Here's the good news. You don't need to be an electrical engineer, own a backyard tower, or memorize Morse code to be useful when the phones go quiet. You need to be **Pro Enough**: you know which tool fits which job, you've set up and practiced with a radio before you need it, you know the rules well enough to stay legal, and you can pass a short, clear message to someone who can act on it. That's it. Calm, competent, useful.

The guide climbs a ladder. **Part 1** covers why phones fail in disasters and the options that need no license at all: texting smartly, alerts, family plans, FRS and GMRS radios, and satellite messaging. **Part 2** explains how radio actually works, with just enough algebra to calculate an antenna length. **Part 3** gets you through the Technician license exam. **Part 4** puts you on the air: repeaters, programming, nets, message formats, digital modes and power. **Part 5** is the running scenario, *Jordan's First Storm*: one reader goes from zero to a licensed Technician, sets up a handheld and a simple home station, joins a local net, and then serves during a regional storm that knocks out cell service for a day. **Part 6** covers mesh networks, a neighborhood plan, and a "Nobody can hear me" troubleshooting playbook. The appendices hold a cheat sheet you can tape inside a closet door, a glossary, places to learn more, and answers to the exercises.

> [!IMPORTANT]
> **What this guide can't do for you.** It's not a substitute for a licensed exam, for your local ARES or CERT group's training, or for practice on the air. Radio rules are set by the FCC (in the US) and change from time to time; when this guide and the current rules disagree, the rules win. And if a life is at risk and 911 works, **call 911 first**. Radio is the backup, not the first move.

*Last updated: December 2026. FCC fees, the exam question pools, phone satellite features and Meshtastic defaults all changed in 2025–2026 and will keep moving; check the sources in Appendix C before you pay a fee or rely on a feature.*

---

## Part 1: When the Phones Go Quiet

### 1. Why This Guide Exists (and the 90-Second History of Radio to the Rescue)

Most days, communication is invisible. You text, it arrives. You call, someone answers. Then a hurricane, a derecho, an ice storm or a wildfire takes out power for a region, and you discover how many invisible pieces were holding that up: the cell tower, its backup battery, the fiber line behind it, the data center behind *that*, and the electric grid under all of it.

Emergency communications is simply the skill of having a next step when one of those pieces breaks. Sometimes the next step is trivial (send a text instead of calling). Sometimes it's a handheld radio and a friend three streets over. Occasionally it's a licensed amateur radio operator in a school gym relaying a list of what the shelter needs to the county emergency operations center. This guide covers the whole range, because the right answer is usually the simplest one that works.

#### The 90-second history

1. **Early 1900s: wireless arrives.** Spark-gap transmitters made it possible to send Morse code without wires. Ships carried radio operators, and the Titanic disaster in 1912 helped push the US Radio Act of 1912, which required stations and operators to be licensed. Amateurs were pushed to the "useless" short wavelengths.
2. **1914: hams organize.** Hiram Percy Maxim and Clarence Tuska founded the American Radio Relay League (ARRL) to relay messages across the country station by station, which is where the "relay" in the name comes from. Those "useless" short waves turned out to cross oceans, and amateurs proved it.
3. **Mid-century: public service becomes a tradition.** Amateur operators formed organized emergency networks. The Amateur Radio Emergency Service (ARES) and the government-sponsored Radio Amateur Civil Emergency Service (RACES) grew out of this era.
4. **The phone era didn't end it.** Every big disaster still produces stories of hams filling gaps. After Hurricane Maria in 2017, the American Red Cross asked ARRL for help, and a volunteer team drawn from hundreds of applicants (nicknamed the "Force of 50") deployed to Puerto Rico to pass shelter and welfare traffic while normal networks were down.
5. **Today: more tools than ever.** Phones get wireless emergency alerts and, on many recent models, satellite texting. Families use inexpensive FRS and GMRS radios. Hams send email over radio with Winlink, run mesh networks, and still keep plain voice nets running on battery-powered repeaters.

#### What "Pro Enough" means here

Being Pro Enough at emergency communications means you can:

- explain why the phone network fails and choose the right fallback for the situation;
- receive official alerts reliably, even with the power out;
- run a family communications plan that works without any special gear;
- use license-free and licensed radios legally, and know the difference;
- hold a Technician license (or be well on your way), program a radio, and use a repeater;
- check into a net and pass a short written message accurately; and
- keep your gear powered for a day or two without the grid.

You don't need to know everything about antennas, propagation or digital signal processing. Plenty of people in the hobby spend decades on those, happily. You need enough to be useful, and the curiosity to keep going if you enjoy it.

> **Try It Yourself (5 mins):** Write down, on paper, the three people you'd most need to reach after a disaster, and their phone numbers. No looking at your phone. How many could you write from memory? (Keep the paper. You'll use it in §5.)

---

### 2. Why Communications Fail in a Disaster

Before you pick a backup, it helps to know what actually breaks. Communications fail for three main reasons, often all at once: **power**, **congestion** and **physical damage**.

#### Power: the silent single point of failure

A cell site is a radio, a computer and a network connection, and all three need electricity. Most sites have backup batteries, and some have generators, but backup varies widely from site to site and carrier to carrier. When the grid is down for longer than the backup lasts, sites go dark one by one. That's why outages often get *worse* several hours after a storm passes, not better.

The same is true at your end. Your home Wi-Fi router, cable or fiber modem, and cordless phone base all need wall power. A phone with a dead battery is a paperweight. Even many modern "landlines" are really internet phone service that stops when the power stops. Power is the first thing to plan for, which is why this guide has a whole section on it (§27).

#### Congestion: everyone calls at once

A cell network is built for a normal day, when only a fraction of people use it at the same moment. After an earthquake or a big storm, everyone tries to call at once, often while some towers are already down. Calls fail with a fast busy signal or just "Call failed." Hitting redial over and over makes it worse for everyone.

Text messages are much lighter on the network. They're small, and the network can store them and deliver them when it has a moment. The FCC and FEMA have long advised the public to **text instead of calling** for non-emergency communication during a disaster, keep any calls short, and save voice capacity for emergency calls. Texts may be delayed, but they very often get through when calls don't.

#### Damage: towers, lines and the stuff in between

Wind takes down antennas and the poles carrying fiber. Floods drown equipment rooms. Wildfires burn through fiber routes and power lines. Ice storms bring down both. Sometimes the tower in your neighborhood is fine but the fiber line connecting it to the rest of the network was cut 20 miles away, and the tower is an island.

#### Why radio survives

A simplex radio contact (radio to radio, no infrastructure) needs exactly three things: two radios, two antennas and two batteries. A ham repeater on a hilltop adds one more box, and many are deliberately built with batteries, solar or generators because their owners expect to be needed in exactly these moments. Radio isn't magic. A cheap handheld in a basement still won't reach anyone. But a radio system has far fewer pieces that can break, and you can own and test all of them yourself.

```mermaid
flowchart LR
    A["Storm or disaster"] --> P["Power out"]
    A --> D["Physical damage"]
    A --> C["Everyone calls at once"]
    P --> T["Cell sites run on backup, then go dark"]
    P --> H["Home router, modem, phone base die"]
    D --> F["Fiber and towers cut"]
    C --> B["Calls fail, texts delayed"]
    T --> X["You can't reach family"]
    H --> X
    F --> X
    B --> X
```

> [!TIP]
> **The 911 rule of thumb:** if you have an emergency, **call 911** even when the network is struggling. A phone will use any carrier's working tower for a 911 call, so 911 can sometimes connect when ordinary calls to friends fail. If you can't call, try **text-to-911** where it's offered (many areas, not all). Your local 911 or emergency management website says whether it's available where you live.

> **Try It Yourself (10 mins):** Find out what keeps your home connected. Look at your router and modem: what powers them? If you have a landline, is it copper from the phone company or a phone plugged into an internet box? Then check whether text-to-911 is available in your county (search "text to 911" plus your county name, and look for an official government page).

---

### 3. The Communications Ladder

Emergency communication isn't one tool, it's a ladder. Start on the lowest rung that works, and climb only as far as you need. Each rung is a bit harder to set up but depends on less of the normal infrastructure.

| Rung | Tool | Needs | Good for | Limits |
|---|---|---|---|---|
| 1 | Text messages | Some cell service | "We're OK," short updates | Delayed under congestion; dead if towers are down |
| 2 | Social "I'm safe" posts, family group chat | Some data service | Reaching many people at once | Same as above, plus data needs more capacity than SMS |
| 3 | Out-of-area contact | Any working link to them | Relaying for your family | Only as good as your ability to reach them |
| 4 | Alerts (WEA, NOAA Weather Radio, broadcast radio) | Receiver and batteries | Knowing what's happening | One-way only |
| 5 | FRS / GMRS radios | Radios and batteries | Family and neighbors within a mile or few | Short range on FRS; GMRS needs a license |
| 6 | Amateur (ham) radio | License, radio, antenna, power | Neighborhood to county (and further) via repeaters and nets | Needs training and practice |
| 7 | Satellite messaging | Phone or device with clear sky | Remote areas, total local outage | Slow; feature and plan dependent |

Notice that rungs 1–3 need no new gear at all. Most families' biggest improvement doesn't come from buying a radio; it comes from agreeing on a plan.

```mermaid
flowchart TD
    S["Need to communicate"] --> E{"Life-threatening emergency?"}
    E -- Yes --> N["Call 911. If no call, try text-to-911"]
    N --> NR{"Still no way through?"}
    NR -- Yes --> R["Radio: net or emergency channel, satellite SOS if remote"]
    E -- No --> T["Text, don't call"]
    T --> TT{"Text gets through?"}
    TT -- Yes --> Done["Done. Keep it brief"]
    TT -- No --> O["Try out-of-area contact or social check-in"]
    O --> OO{"Works?"}
    OO -- No --> FR["FRS/GMRS to family and neighbors"]
    FR --> H["Ham net for anything beyond the neighborhood"]
```

The ladder also works in reverse as a *preparation* list. You'll get the most value per hour from writing down phone numbers (rung 3), then setting up alerts (rung 4), then getting FRS/GMRS radios for the household (rung 5), then studying for a ham license (rung 6).

> **Try It Yourself (5 mins):** Mark where your household is on the ladder today. Which rungs could you use right now, with no shopping? Which one would be the cheapest to add?

---

### 4. Alerts You Receive: WEA, EAS and NOAA Weather Radio

The most important emergency message you'll ever get is probably one you *receive*, not one you send: a tornado warning, a flash flood warning, an evacuation order. Alerts are rung 4 on the ladder, and they deserve a few minutes of setup.

#### Wireless Emergency Alerts (WEA)

WEA messages are the loud, distinctive alerts that pop up on cell phones. Authorized officials (the National Weather Service, state and local emergency managers, law enforcement for AMBER Alerts) send them through FEMA's **Integrated Public Alert and Warning System (IPAWS)**, and carriers broadcast them to every compatible phone in the target area. Key facts:

- **They're broadcast, not texted.** WEA uses a cell broadcast channel, so it isn't slowed by the texting congestion described in §2. You still need to be in range of a working cell site.
- **No sign-up needed**, but check your settings. On iPhone and Android, look under notifications for "Emergency alerts" or "Government alerts." Most categories can be toggled; national alerts cannot be turned off.
- **Messages can be up to 360 characters** on newer networks and phones (older ones got 90), and can include a Spanish version shown to phones set to Spanish.

#### The Emergency Alert System (EAS)

EAS is the older sibling that interrupts broadcast TV and radio, cable and satellite TV with alert tones and a message. A battery or hand-crank AM/FM radio is the classic way to hear EAS messages and local news when the power is out. Local AM news stations are often the best source of information during a regional outage.

#### NOAA Weather Radio All Hazards

NOAA Weather Radio (NWR) is a nationwide network of more than 1,000 transmitters run by the National Weather Service. It broadcasts continuous weather information on seven frequencies between **162.400 and 162.550 MHz**, and carries warnings for weather and other hazards. A weather radio receiver sits silently until a warning comes in, then sounds an alarm, which makes it the best tornado alarm you can put next to a bed.

The trick that makes it useful is **SAME** (Specific Area Message Encoding). You program your county's six-digit SAME code into the receiver, and it alarms only for warnings that cover your county instead of every county the transmitter serves. The NWS website lists the SAME code for every county and which transmitter covers you.

| Feature to look for in a weather radio | Why |
|---|---|
| SAME programming | Alarms only for your county |
| Battery backup (and AC power) | Works through outages |
| Alert type selection | Lets you skip low-priority statements at 3 a.m. |
| Accessibility options (strobe, bed shaker jack) | For people who are deaf or hard of hearing |

Many handheld ham and GMRS radios can also *receive* the NOAA weather channels. That's handy, but most can't decode SAME alerts or sound an alarm while you sleep, so a dedicated weather radio is still worth the money (roughly \$25–\$80).

> [!NOTE]
> **Outside the US**, the systems differ: many countries use cell broadcast alerts (EU-Alert in the European Union, Emergency Alerts in the UK) and national weather services with their own warning apps. Look up your national emergency management agency.

> **Try It Yourself (15 mins):** (1) Check that emergency alerts are turned on in your phone's settings. (2) Look up your county's SAME code and the nearest NOAA Weather Radio transmitter on the NWS website. (3) If you own any radio that receives the weather band, tune to each of the seven frequencies and note which one comes in clearest at your home.

---

### 5. Your Family Communications Plan

If you only do one thing from this guide, do this. A family communications plan costs nothing, needs no gear, and fixes the most common problem after a disaster: people who are probably fine but can't find each other.

#### The five parts of a good plan

1. **A contact card for everyone.** Paper, in each wallet, backpack and go-bag. Phones die and phone contacts are useless when the phone is. Include each family member's number, a work or school number, a neighbor's number and your out-of-area contact.
2. **An out-of-area contact.** Pick a relative or friend who lives far enough away that they won't be hit by the same disaster. Local calls may fail while long-distance ones still connect, and it's far easier for five scattered family members to each reach one person than to reach each other. That person becomes the family switchboard.
3. **Meeting places.** One right outside the home (for a fire), one in the neighborhood (if you can't get home), and one out of the area (if the neighborhood is evacuated).
4. **A check-in rule.** For example: "After any big event, text the family group chat and the out-of-area contact *'OK + where you are'*. If you can't, try again on the hour. If radios are out, listen on FRS channel 5 at the top of each hour for five minutes." Specific beats vague.
5. **Special needs written down.** Medications and dosages, medical devices that need power, mobility needs, pets, school and daycare pickup rules, who has keys to whose house.

Ready.gov (FEMA) and the American Red Cross both publish free fill-in-the-blank family plan templates; using one is faster than inventing your own.

#### Texting etiquette in a crisis

- **Text, don't call**, unless it's an emergency.
- **Put everything in one message:** "Mom: I'm OK at Lee's house, 12 Oak St. Phone at 20%. Will check at 6pm." Who, status, where, when you'll next check in.
- **Update your voicemail greeting** or social status if you've been displaced, so people stop trying to call.
- **Save battery:** lower screen brightness, turn off apps you don't need, and use low-power mode. Your phone also burns more battery hunting for a weak signal, so airplane mode between check-ins helps when coverage is spotty.

#### Making it work for everyone

A plan has to fit your real household. If a family member is deaf or hard of hearing, texting and visual alerts matter more than radio. If a grandparent doesn't text, write the plan down for them and practice it with them. If you don't have a car, list who could give you a ride or which bus routes reach the meeting place. Renters: include the landlord's emergency number. And kids need a version they can carry and understand.

```mermaid
flowchart TD
    E["Event happens"] --> S{"Are you safe?"}
    S -- No --> C["Call 911"]
    S -- Yes --> T["Text family group: OK + where + next check-in"]
    T --> O["Text out-of-area contact the same"]
    O --> Q{"Can't reach anyone?"}
    Q -- Yes --> M["Go to the agreed meeting place"]
    Q -- Yes --> R["Listen on the agreed radio channel at the top of the hour"]
    Q -- No --> W["Stay put; check in at the agreed time"]
```

> **Try It Yourself (30 mins, with your household):** Fill in a family communications plan template from Ready.gov or the Red Cross. Pick the out-of-area contact and actually call them to ask. Print a wallet card for each person. Then run a 10-minute drill: everyone texts "OK + location" to the group and the out-of-area contact, and you see how long it takes.

---

### 6. License-Free Radio: FRS, MURS and CB

In the US, the FCC regulates personal radio services in **Part 95** of its rules. Three Part 95 services need no license at all: FRS, MURS and CB. (GMRS is also in Part 95 but needs a license; §7 covers it.) Each one is useful, and each has limits worth understanding before a storm.

#### FRS: the Family Radio Service

FRS radios are the blister-pack "walkie-talkies" sold everywhere. They're simple, cheap and legal for anyone to use with no license.

- **22 channels** in the 462 and 467 MHz UHF band, shared with GMRS.
- **Power:** up to **2 watts** on channels 1–7 and 15–22, and **0.5 watts** on channels 8–14.
- **Fixed antenna:** FRS radios must have permanently attached antennas, so you can't add a bigger one.
- **No repeaters.** FRS is radio-to-radio only.
- **Realistic range:** a few hundred yards in a dense neighborhood or through buildings, maybe a mile or two across open ground or water. Ignore the "up to 35 miles!" printed on the package; that's mountaintop-to-mountaintop under perfect conditions.

**Privacy codes are not private.** FRS radios offer "privacy codes" (really CTCSS or DCS tones, explained in §20). They don't encrypt anything. They just make your radio stay silent unless the other radio sends the same tone, so you stop hearing other users. Anyone on the channel without a code still hears you, and you can still interfere with them.

#### MURS: the Multi-Use Radio Service

MURS uses **five VHF channels** (151.820, 151.880, 151.940, 154.570 and 154.600 MHz) at up to **2 watts**, with no license. Because it's VHF, it can do a bit better than FRS outdoors and in rolling terrain, and MURS allows external antennas. It's less crowded than FRS but also less common, so fewer neighbors will have a radio for it. Farms, businesses and some outdoor groups use it.

#### CB: the Citizens Band Radio Service

CB lives around 27 MHz with **40 channels**. Power limits are **4 watts** for AM (and FM, which became legal on CB in 2021) and **12 watts peak envelope power** for single sideband (SSB). Traditional facts worth knowing:

- **Channel 9** is reserved for emergency communications and traveler assistance only.
- **Channel 19** is the informal highway channel, used by truckers and travelers for road conditions.

CB's long wavelength needs a long antenna to work well, which is why CB is mostly a vehicle radio. On a good day it can cover several miles; with atmospheric "skip" (§11) you may hear stations hundreds of miles away and lose the ones across town. It's useful for road information during an evacuation, less useful for organized neighborhood communication.

| Service | License? | Band | Max power | Repeaters | Typical use |
|---|---|---|---|---|---|
| FRS | No | UHF 462/467 MHz | 2 W (0.5 W on ch. 8–14) | No | Family, short range |
| MURS | No | VHF 151/154 MHz | 2 W | No | Farms, small groups |
| CB | No | HF 27 MHz | 4 W AM/FM, 12 W PEP SSB | No | Vehicles, highways |
| GMRS | Yes, no exam | UHF 462/467 MHz | Up to 50 W on main channels | Yes | Families, neighborhoods |

> [!CAUTION]
> **Buy radios certified for the service you'll use them on.** A radio sold for FRS has an FCC certification for FRS. A radio sold for amateur use (more on this in §7 and §19) is *not* legal to transmit on FRS or GMRS, even if it can tune those frequencies. Look for the FCC ID on the label or in the manual and search it in the FCC's equipment authorization database if you're unsure.

> **Try It Yourself (20 mins, two people):** Take two FRS radios on the same channel and privacy code. One person stays at home; the other walks away, checking in every block until you can't hear each other. Note the range and what was in the way (buildings, hills, trees). Repeat outdoors on channel 1 at 2 W and on channel 8 at 0.5 W and compare.

---

### 7. GMRS: The Family License

The **General Mobile Radio Service (GMRS)** is the step up from FRS. It shares the same 22 channels plus eight repeater channels, allows much more power and better antennas, and needs a license, but **no exam**.

#### The license in one paragraph

You apply online through the FCC's licensing system: register in the FCC's **CORES** system to get an **FCC Registration Number (FRN)**, then apply for a GMRS license and pay the fee. You must be **at least 18**. The license lasts **10 years** and covers you and your **immediate family members** (the rules list spouses, children, parents, siblings, grandparents, grandchildren, aunts, uncles, nieces, nephews, stepfamily and in-laws), who may all operate under your call sign. The FCC fee has been **\$35** since 2022. An FCC inflation-adjustment order released on **December 3, 2026** (FCC 26-85) raises both the GMRS and amateur application fees to **\$45**, effective 30 days after publication in the Federal Register, so check the FCC fee page before you pay. You'll get a call sign (current ones are four letters followed by three digits), which you must say at the end of a transmission or series of transmissions and at least every 15 minutes during a long exchange.

#### What GMRS adds over FRS

| Channels | GMRS power limit | Notes |
|---|---|---|
| 15–22 (462.550–462.725 MHz) "main" | 50 W (mobile, base, repeater) | Also the repeater outputs |
| 1–7 (462 MHz interstitial) | 5 W | Shared with FRS |
| 8–14 (467 MHz interstitial) | 0.5 W | Handhelds only |
| Repeater inputs (467.550–467.725 MHz) | 50 W | Paired 5 MHz above each main channel |

- **More power and detachable antennas.** A GMRS mobile radio in a car or a base radio with a roof antenna can reach several miles; a handheld with a good antenna does noticeably better than an FRS radio.
- **Repeaters.** GMRS repeaters on hills or tall buildings can extend coverage across a town or county. Many are privately owned, so ask the owner's permission (repeater directories list contact info). Some clubs welcome new users; others are closed.
- **Short data.** Some FRS and GMRS radios can send short text messages and GPS locations, which the 2017 rule update allows.

GMRS is a great fit for families and neighborhood groups that want more range than FRS without an exam. It's a *personal* service, though: there's no organized public-service structure like ARES, and channels in busy areas can be crowded.

#### The cheap handheld problem

You'll see inexpensive dual-band handhelds (often around \$25–\$40) sold for amateur radio. Many can be programmed to transmit on almost any VHF or UHF frequency, including FRS and GMRS channels. **That doesn't make it legal.** FRS and GMRS transmitters must have an FCC certification *for that service* (Part 95), and radios certified only for amateur use (or not certified at all) aren't allowed on FRS or GMRS. In 2018 the FCC issued an enforcement advisory warning that importing, selling or using radios that transmit outside their authorized frequencies is illegal.

So the clean rule is:

- **FRS:** use an FRS-certified radio.
- **GMRS:** use a GMRS-certified radio (and hold a license).
- **Amateur:** any radio is fine on amateur bands with an amateur license, but keep it on amateur frequencies.

Some manufacturers sell GMRS-certified versions of their popular handhelds, locked to GMRS channels. Check the FCC ID before you buy: the FCC's equipment authorization search shows which rule parts (Part 95 Subpart E for GMRS, Subpart B for FRS) the radio was certified under.

> [!NOTE]
> **Emergencies:** the GMRS rules allow *anyone* to use a GMRS station when needed to send an emergency message, licensed or not. That's a narrow exception for real emergencies, not a loophole for everyday use.

> **Try It Yourself (15 mins):** Look up the GMRS repeaters near you in a public repeater directory (RepeaterBook and myGMRS are two popular ones). Note the output channel, the tone, and whether the owner allows public use. If you already own a radio, find its FCC ID and look it up in the FCC's equipment authorization database. Which rule part is it certified under?

---

### 8. Satellite Messaging: Phones and Messengers

The newest rung on the ladder is in many people's pockets already. Satellite messaging needs no cell tower at all, only a clear view of the sky, which makes it the best option when you're somewhere remote or every local tower is down.

#### On recent phones

As of late 2026, the main options in the US are:

- **iPhone (14 and later):** *Emergency SOS via satellite* lets you text emergency services when you have no cellular or Wi-Fi coverage; the phone walks you through a short questionnaire and then shows you where to point it. *Messages via satellite* (iOS 18 and later) lets you text friends and family off-grid. Apple has also offered roadside assistance and Find My location sharing by satellite. Check Apple's support pages for current countries, models and any fees.
- **Google Pixel (9 and later, not the 9a):** *Satellite SOS* contacts emergency services through the Skylo satellite network.
- **Carrier services:** Verizon offers satellite texting on several recent Samsung Galaxy and Pixel models. T-Mobile's *T-Satellite* service (using Starlink satellites) supports texting on many recent iPhone, Galaxy, Pixel and Motorola phones and is sold to customers of other carriers too. Plans, prices and supported phones change frequently; check your carrier's compatibility page.

How it works in practice: you go outside, away from trees and buildings, and follow the on-screen prompts to aim. A short text can take anywhere from several seconds to minutes to go through. It's not a phone call, and it's not fast. But it can reach help from a canyon, a ridge, or a town where every tower is dark.

#### Dedicated satellite messengers and beacons

- **Satellite messengers** (two-way devices from companies such as Garmin with its inReach line, and ZOLEO) need a subscription. They send and receive texts, share your location and include an SOS button routed to a 24/7 emergency response center.
- **Personal locator beacons (PLBs)** transmit a distress signal on 406 MHz to the international Cospas-Sarsat satellite system, which alerts search and rescue. They're one-way and SOS-only, need **no subscription**, and in the US must be **registered with NOAA** (free) so rescuers know who you are.

> [!WARNING]
> **Test before you trust.** Practice with your phone's satellite demo mode (iPhone has one) somewhere safe, with a clear sky, *before* you need it. A feature you've never tried is not part of your plan. And don't count on satellite texting to rescue a forgotten family plan: it's slow, one person at a time.

The Wilderness Survival and Camping guides in this series go deeper on carrying a messenger or PLB in the backcountry *(The "Pro Enough" Guide to Wilderness Survival; The "Pro Enough" Guide to Camping & Backpacking)*.

> **Try It Yourself (10 mins):** Find out whether your phone and plan support satellite SOS or satellite texting (check the phone's settings and your carrier's website). If it has a demo mode, go outside and try it. Note how long it took to connect and where you had to point the phone.

---

## Part 2: How Radio Actually Works

### 9. Frequency, Wavelength and the Bands

Every radio conversation starts with one number: the **frequency**. Understanding what that number means, and how it connects to the size of your antenna and how far your signal goes, is the single most useful piece of radio theory you'll learn. It's also on the exam.

#### Waves, in one paragraph

A radio signal is an electromagnetic wave, the same kind of thing as light but with a much longer wavelength. The **frequency** is how many times per second the wave goes through a full cycle, measured in hertz (Hz). Radio frequencies are big numbers, so we use kilohertz (kHz, thousands), megahertz (MHz, millions) and gigahertz (GHz, billions). The **wavelength** is the physical length of one cycle in space. Because radio waves travel at the speed of light (about 300,000,000 meters per second), frequency and wavelength are tied together:

$$
\lambda\ (\text{meters}) = \frac{300}{f\ (\text{MHz})}
$$

So a signal at 146 MHz has a wavelength of about $300/146 \approx 2.05$ meters, and a signal at 7.2 MHz has a wavelength of about 42 meters. That's why hams name bands by wavelength: the **2-meter band** (144–148 MHz), the **70-centimeter band** (420–450 MHz), the **40-meter band** (7.0–7.3 MHz). (The Pro Enough Guide to Physics covers waves properly, if you want the deeper version: *The "Pro Enough" Guide to Physics*.)

#### The big neighborhoods: HF, VHF, UHF

| Range | Frequencies | Wavelengths | How it travels | Who lives there |
|---|---|---|---|---|
| HF (high frequency) | 3–30 MHz | 100–10 m | Can bounce off the ionosphere, hundreds to thousands of miles | CB, ham 80/40/20/15/10 m, shortwave broadcast |
| VHF (very high frequency) | 30–300 MHz | 10–1 m | Mostly line of sight | Ham 6 m and 2 m, MURS, NOAA Weather Radio, FM broadcast |
| UHF (ultra high frequency) | 300–3000 MHz | 1 m–10 cm | Line of sight, better in buildings | Ham 70 cm, FRS/GMRS, LoRa (900 MHz), cell phones |

![Chart of radio services on a log frequency axis from 3 MHz to 1000 MHz: amateur bands from 80 m to 33 cm on the top row, CB, MURS and FRS/GMRS in the middle row, and NOAA Weather Radio and the 902 to 928 MHz LoRa ISM band on the bottom row](figures/fig_spectrum.svg)

*Figure 1. Where the services in this guide live. Amateur bands (top) are scattered across HF, VHF and UHF; the license-free services sit in narrow slices of their own.*

#### Why the band matters to you

- **Antenna size scales with wavelength.** A practical 2-meter antenna is under two feet long; a practical 40-meter antenna is over 60 feet. That's why handhelds are VHF/UHF and HF stations need wire strung between trees.
- **Propagation depends on frequency** (§11). VHF and UHF stay local and predictable, which is perfect for a town or county. HF can reach across a state or a continent, which is what you want for long-distance relays.
- **Buildings and terrain** affect bands differently. UHF slips through windows and doorways inside buildings a little better; VHF bends over gentle hills and through trees a little better. In practice both are "line of sight, more or less."

> **Try It Yourself (5 mins):** Use $\lambda = 300/f$ to find the wavelength of (a) 146.520 MHz, the 2-meter national simplex calling frequency; (b) 7.2 MHz; (c) 446.000 MHz. Which band name does each match? *(Answers in Appendix D.)*

---

### 10. Modulation: How Voice Rides a Radio Wave

A plain radio wave (a **carrier**) carries no information. To send your voice or data, the transmitter changes something about the wave in step with the information. That change is **modulation**. Different modes trade off simplicity, audio quality, bandwidth and how well they work when signals are weak.

#### The modes you'll meet

| Mode | What changes | Bandwidth (roughly) | Where you'll hear it |
|---|---|---|---|
| **CW** (Morse code) | Carrier switched on and off | Under 0.5 kHz | HF, weak-signal work |
| **AM** (amplitude modulation) | Strength of the wave | About 6 kHz | Broadcast AM, CB, aircraft |
| **FM** (frequency modulation) | Frequency, slightly up and down | About 10–16 kHz for voice | VHF/UHF repeaters, FRS/GMRS, MURS |
| **SSB** (single sideband) | A trimmed form of AM with carrier and one sideband removed | About 3 kHz | HF voice, some VHF weak-signal |
| **Digital** | Data encoded into tones or phase shifts | From under 0.1 kHz (FT8) to several kHz | APRS, Winlink, FT8, digital voice |

A few things worth knowing:

- **FM** is the workhorse of local emergency communications. It sounds clean and quiet once the signal is strong enough, and the **capture effect** means the stronger of two signals on the same channel tends to take over completely instead of mixing. The downside: below a threshold, FM falls apart into noise quickly.
- **SSB** is how HF voice works. It packs a voice into about 3 kHz and puts all the transmitter's power into the useful part of the signal, so it goes further on the same power than AM. By convention, hams use **upper sideband (USB)** at 10 MHz and above and **lower sideband (LSB)** below 10 MHz. SSB sounds a bit like "Donald Duck" until you tune it in exactly.
- **CW** (Morse) is the narrowest and most efficient human mode. It's no longer required for any US license, but it's still loved, and Technicians may use it on parts of four HF bands.
- **Digital voice** systems (DMR, D-STAR, System Fusion and others) are popular on repeaters. They're great fun, but radios from different systems usually can't talk to each other, so analog FM remains the common language for emergency nets. Ask your local ARES group which modes they use before you buy.

#### Bandwidth: why it matters

Bandwidth is how much "room" on the dial a signal takes. Narrower signals put the same power into less spectrum, so they can be heard further at the same power and more of them fit in a band. That's why a 5-watt FT8 signal (about 50 Hz wide) can cross oceans while a 5-watt FM voice signal may not reach across town on HF. It's also why you mustn't transmit wide FM on a frequency set aside for narrow modes.

> **Try It Yourself (10 mins):** Tune any radio you have (a car radio counts) across the AM and FM broadcast bands and listen to how each sounds as you tune slightly off a station. On AM the audio gets weaker and noisier; on FM it stays clean and then collapses into hiss. Then answer: about how many 3 kHz SSB signals could fit in the space of one 15 kHz FM voice channel? *(Answer in Appendix D.)*

---

### 11. Propagation: Line of Sight, Repeaters and HF Skip

**Propagation** is how a radio wave gets from your antenna to someone else's. It's the reason a 5-watt handheld can reach 40 miles one minute and fail to reach across the street the next.

#### VHF and UHF: line of sight (mostly)

At VHF and UHF, signals travel in roughly straight lines. They don't follow the curve of the Earth for long, and hills, large buildings and dense terrain block them. The practical range depends mainly on how **high** the antennas are, not how much power you run.

There's a handy estimate for the distance to the **radio horizon** of one antenna (it includes a little bending of radio waves in the lower atmosphere):

$$
d\ (\text{miles}) \approx \sqrt{2\,h\ (\text{feet})}
$$

For two stations, add each antenna's horizon. Two people holding handhelds at about 5 feet get roughly $\sqrt{10} + \sqrt{10} \approx 6$ miles over perfectly flat, open ground, and much less among buildings and trees. A repeater antenna 500 feet up a hill has a horizon of about $\sqrt{1000} \approx 32$ miles all by itself. That's the whole trick of repeaters.

![A handheld on each side of a hill cannot reach the other directly, but both reach a repeater on the hilltop, which retransmits on a different frequency](figures/fig_line_of_sight.svg)

*Figure 2. Two handhelds blocked by a hill can still talk through a repeater on top of it. The repeater listens on one frequency (input) and retransmits on another (output) at the same time.*

#### Repeaters: borrowed height

A **repeater** is an automatic station, usually on a tall building, tower or hill, that receives on one frequency and simultaneously retransmits on another. Your handheld only has to reach the repeater, and the repeater's height and power do the rest. On 2 meters, a good repeater can give handhelds reliable coverage across a county. Section 20 explains how to set your radio up for one.

Repeaters are owned and maintained by clubs and individuals, usually at their own expense, and many have battery or generator backup. They can still fail: they're one box on one hill. That's why you also practice **simplex** (radio to radio, no repeater), so your group can keep talking if the repeater goes down.

#### HF: the ionosphere as a mirror

At HF, something remarkable happens. A layer of the upper atmosphere called the **ionosphere**, ionized by sunlight, can bend HF signals back down to Earth hundreds or thousands of miles away. The signal can then reflect off the ground and go up again for another hop. This is **skywave** or "skip" propagation, and it's why a modest HF station can talk across the country.

![Diagram of a signal leaving a station, bending off the ionosphere, landing far away and hopping again, with a ground wave near the station and a skip zone in between where nothing is heard](figures/fig_skywave.svg)

*Figure 3. HF skywave. Close in, the ground wave covers a short distance; then there's a skip zone where the signal passes overhead; then the signal lands, and may hop again.*

What changes HF conditions:

- **Time of day.** During daylight, a low layer (the D layer) soaks up lower frequencies, so 80 and 40 meters favor shorter ranges by day and open up for long distances at night. Higher bands (20, 15, 10 meters) tend to be best in daylight.
- **The solar cycle.** The Sun's activity rises and falls over roughly 11 years. More sunspots mean a stronger ionosphere and better high-band conditions. The current cycle, Solar Cycle 25, peaked around 2024–2025, so 10 and 15 meters were excellent recently and will gradually become less reliable over the next several years.
- **The skip zone.** HF can be *worse* at mid distances than far ones: the station 2,000 miles away hears you while the one 100 miles away doesn't.

**NVIS** (near vertical incidence skywave) is the HF trick that matters most for emergency work. A low horizontal antenna on 80 or 40 meters (often only 10–20 feet up) sends signals nearly straight up, and they come back down in a circle a few hundred miles across, with no skip zone. That's ideal for statewide and regional emergency nets, and it works over mountains that would block VHF.

#### Other effects you'll hear about

- **Tropospheric ducting:** weather inversions that carry VHF and UHF signals far beyond the horizon, often on warm, still evenings.
- **Sporadic E:** patches of the ionosphere that suddenly make 6 and 10 meters (and sometimes 2 meters) open to stations 500–1,500 miles away, especially in early summer.
- **Multipath and "picket fencing":** a mobile signal fluttering as it bounces off buildings while you drive.

> **Try It Yourself (10 mins):** Use $d \approx \sqrt{2h}$ to estimate (a) the range between two handhelds at 5 feet on flat ground; (b) the radio horizon of a repeater antenna 500 feet above the surrounding terrain; (c) the farthest a handheld at 5 feet could be from that repeater. Then look up the height of a repeater near you (directories often list it) and estimate its coverage. *(Answers in Appendix D.)*

---

### 12. Antennas Matter More Than Watts

If you remember one practical idea from Part 2, make it this: **the antenna is the most important part of any radio station.** It's the only part that actually touches the radio wave. A better antenna helps both transmitting and receiving, while more power only helps transmitting (and you can't use power to fix not hearing the other station).

#### Decibels, the language of "better"

Radio people compare power and gain in **decibels (dB)**, a logarithmic scale. You only need three facts:

- **+3 dB** is about double the power; **−3 dB** is about half.
- **+10 dB** is ten times the power; **+20 dB** is 100 times.
- Receivers show signal strength in **S-units**, and one S-unit is about **6 dB** (four times the power).

$$
\text{dB} = 10 \log_{10}\!\left(\frac{P_2}{P_1}\right)
$$

Going from a 5-watt handheld to a 50-watt mobile is $10\log_{10}(50/5) = 10$ dB, a little under two S-units at the other end. That's a real improvement, but notice: getting your antenna out of the car and up on the roof, or from your hand to a mast 30 feet up, often gains you more than that, and it helps you *hear* better too.

#### The rubber duck problem

The short flexible antenna on a handheld (the "rubber duck") is a compromise built for convenience. It's short for its wavelength and sits next to your head and body, which absorb signal. Cheap upgrades that make a real difference:

- **A longer handheld antenna** (a well-made quarter-wave or longer whip for 2 m/70 cm), usually \$15–\$30.
- **A roll-up "J-pole"** antenna you can hang from a tree branch or curtain rod with a length of coax; often \$20–\$40, or a fun first build.
- **A magnetic-mount mobile antenna** on a car roof or a metal cookie sheet on a windowsill.
- **Height.** Stand on the second floor, go outside, step out from behind the building. Every bit helps at VHF/UHF.

#### Two antennas you can build

![Left: a quarter-wave vertical with sloping radials, about 19 inches tall on 2 meters. Right: a half-wave dipole fed at the center, about 66 feet total on 40 meters](figures/fig_antennas.svg)

*Figure 4. The two classic beginner antennas. A quarter-wave vertical needs a ground plane (radials or a metal car roof); a half-wave dipole is two quarter-wave wires fed in the middle.*

The usual rules of thumb for lengths (they include a small correction for real wire) are:

$$
\text{quarter-wave vertical (ft)} \approx \frac{234}{f\ (\text{MHz})}
\qquad
\text{half-wave dipole (ft)} \approx \frac{468}{f\ (\text{MHz})}
$$

A quarter-wave vertical for 146 MHz is $234/146 \approx 1.6$ feet (about 19 inches). A dipole for 7.2 MHz is $468/7.2 = 65$ feet. Start a little long, measure with an SWR meter or antenna analyzer (§13), and trim.

#### Gain and patterns

Antennas don't create power; they *focus* it. A **gain** antenna squeezes energy toward the horizon (or in one direction) and away from where it's wasted. Gain is quoted in **dBi** (compared to a theoretical antenna that radiates equally in all directions) or **dBd** (compared to a dipole; 0 dBd = 2.15 dBi). Be skeptical of advertising claims for tiny antennas with huge gain numbers. A directional **Yagi** antenna (the classic TV-antenna shape) gives real gain in one direction and is excellent for reaching a distant repeater from a fixed location.

> **Try It Yourself (20 mins):** (a) Calculate a quarter-wave length for 146.0 MHz and a half-wave dipole length for 7.2 MHz. (b) How many dB is going from 5 W to 50 W? From 50 W to 100 W? (c) If you have a handheld, listen to a distant repeater or NOAA weather station indoors, then by a window, then outside, then with a longer antenna. Note the signal-strength reading each time. *(Answers in Appendix D.)*

---

### 13. Feed Lines, SWR, Decibels and a Little Ohm's Law

Between your radio and your antenna sits a **feed line**, almost always **coaxial cable** ("coax"). It looks boring. It's often where a station quietly loses half its power.

#### Coax and loss

Coax has a center conductor, an insulating layer, a braided or foil shield and a jacket. Amateur gear is designed for **50-ohm** coax. Every coax loses some signal as heat, and the loss goes up with length and with frequency. Thin, cheap coax that's fine at HF can waste most of your power at UHF over a long run.

![Bar chart: of 50 watts sent through 100 feet of coax at 146 MHz, roughly 13 W reaches the antenna with RG-58, 18 W with RG-8X, 25 W with LMR-240 and 35 W with LMR-400](figures/fig_coax_loss.svg)

*Figure 5. Where the watts go. Approximate loss for 100 feet of common coax at 146 MHz; check the manufacturer's data sheet for your exact cable and frequency. At 440 MHz the losses are larger.*

Rules of thumb:

- **Keep runs short**, and use better coax for long runs and higher frequencies.
- **Connectors matter.** Common types are **SMA** (small, on most handhelds; note that some imported radios use the reverse gender), **BNC** (bayonet, quick to swap), **PL-259/SO-239** (the "UHF" connector, common on HF and mobile radios, despite the name) and **N** (weatherproof, good at UHF). Adapters work but each adds a small loss and a possible failure point.
- **Weatherproof outdoor connections** with self-amalgamating tape. Water in coax ruins it.

#### SWR: is the antenna matched?

When the antenna's impedance matches the 50-ohm coax and radio, nearly all the power goes into the antenna. When it doesn't, some is **reflected** back toward the radio. **SWR** (standing wave ratio) measures the mismatch:

| SWR | Meaning |
|---|---|
| 1:1 | Perfect match |
| Under 1.5:1 | Excellent |
| Up to about 2:1 | Fine for most radios |
| Above 2:1–3:1 | Investigate; many radios cut power to protect themselves |
| Very high or infinite | Broken coax, bad connector, wrong band, or no antenna at all |

You measure SWR with an **SWR meter** inserted in the feed line or an **antenna analyzer**, a small instrument that sweeps across frequencies and shows where the antenna is best matched. High SWR is a symptom, not a disease: the fix is almost always the antenna (length, connection, placement), not a gadget.

> [!CAUTION]
> **Never transmit without an antenna connected.** With nowhere for the power to go, it reflects back into the radio and can damage the transmitter, especially in mobile and base radios.

#### A little Ohm's law

You need just enough electricity to size a power supply and understand a battery (§27). Three quantities: **voltage** $E$ in volts (electrical "pressure"), **current** $I$ in amperes (flow) and **resistance** $R$ in ohms. Two formulas cover most of what you'll do:

$$
E = I \times R \qquad\qquad P = E \times I
$$

where $P$ is power in watts. A mobile radio running from a 13.8-volt supply and drawing 10 amps while transmitting is using $13.8 \times 10 = 138$ watts of input power to produce about 50 watts of radio output; the rest becomes heat. That's why you'd choose a power supply rated for at least that current, plus margin.

> **Try It Yourself (10 mins):** (a) Your coax loses 3 dB. If your radio puts out 50 W, about how many watts reach the antenna? (b) A radio draws 1.5 A at 7.4 V while transmitting. What input power is that? (c) A 12 V circuit has a current of 2 A. What's the resistance? *(Answers in Appendix D.)*

---

### 14. RF Safety and Interference

Radio is safe when you follow a few common-sense rules. The hazards are real but manageable: radio-frequency (RF) energy near antennas, electricity, and gravity (towers and ladders).

#### RF exposure

RF energy at high enough levels heats body tissue. It's **non-ionizing**, meaning it doesn't break chemical bonds the way X-rays do, but the FCC still sets **maximum permissible exposure** limits for people near transmitting antennas. Since the FCC updated its rules in 2021 (with the transition for existing stations ending in May 2023), the old blanket power exemptions are gone: every amateur station must comply with those exposure limits, and the operator is responsible for checking whether the station meets the FCC's formula-based exemptions or needs an evaluation. Low-power fixed stations well away from people often qualify as exempt, while handhelds held close to the body generally don't qualify for those simple exemptions and rely on manufacturer compliance data or evaluation plus safe operating habits. The ARRL's RF exposure pages include a calculator that does the math for a given power, antenna and distance.

Practical habits:

- **Keep antennas away from people.** Put mobile antennas on the vehicle roof, not on a bumper next to someone standing by the car. Put base antennas up high and outside, not in the room where you sit.
- **Hold a handheld so the antenna is an inch or two from your face**, not touching it, and don't point it at your eyes.
- **Use only the power you need.** Lower power also saves battery and reduces interference.
- **Never touch an antenna while transmitting**, especially at HF with higher power, where you can get an RF burn.

#### Electrical and physical safety

- **Stay far away from power lines** with any antenna, mast or wire. Assume every overhead line is energized, and give it a clearance of more than the length of whatever you're holding, plus a lot. People die every year raising antennas into power lines.
- **Lightning:** disconnect outdoor antennas from the radio when storms threaten, and follow the National Electrical Code's grounding and bonding rules for permanent installations (a licensed electrician can help).
- **Fuse every DC power lead** at the battery end (§27), and use wire heavy enough for the current.
- **Towers and ladders** are a separate skill. If it's higher than a stepladder, learn from someone experienced, use fall protection, and never climb alone.

#### Interference: being a good neighbor

Radio Frequency Interference (RFI) cuts both ways. Your transmitter can get into a neighbor's speakers or TV, and cheap LED bulbs, solar inverters, chargers and power line hardware can fill your receiver with noise. Hams are expected to keep their own signals clean and to cooperate in solving interference politely. The usual tools are ferrite chokes on cables, filters, better antenna placement and patience. ARRL publishes good RFI guides.

> [!WARNING]
> **Public-safety and other services' frequencies are off limits.** Many radios can be programmed to transmit almost anywhere. Transmitting on police, fire, aviation, marine or business frequencies without authorization is illegal and can interfere with life-safety communications. Listening (scanning) is generally legal in the US, though some states restrict scanners in vehicles; check local law.

> **Try It Yourself (10 mins):** Walk through where you'd put an antenna at home. Is it at least several feet from where people sit? Is it clear of power lines by a wide margin in every direction it could fall? Then find the ARRL's RF exposure calculator and run it for a 5 W handheld and a 50 W mobile radio on 2 meters.

---

## Part 3: Getting Your Ham License

### 15. Amateur Radio in One Page

**Amateur radio** ("ham radio") is a radio service the FCC sets aside for people to experiment, learn, talk to each other, and serve the public, **without pay and without business use**. In exchange for that freedom, you pass an exam that shows you know the rules and enough theory to operate safely and without interfering with others. The rules are in **Part 97** of the FCC's regulations, and the very first section lists the purposes of the service, including emergency communications, advancing the radio art, and training a pool of skilled operators.

What a license gets you that FRS and GMRS don't:

- **Far more spectrum**, from below 2 MHz to microwave, with dozens of bands.
- **Much more power** where it's useful (up to 1,500 watts on most bands; you'll rarely need more than 50).
- **Freedom to build and modify your own equipment**, which no other personal service allows.
- **Organized emergency service** through ARES, RACES and similar groups, with established nets and trained people.
- **Digital modes** like APRS and Winlink, and **HF** propagation for long-distance links.

#### What hams can't do

Part 97 is short and readable; skim it once. The headline prohibitions (section 97.113 and nearby) are:

- **No pay and no business.** You can't transmit as part of your job or for financial gain (with narrow exceptions, such as employees taking part in government-run emergency drills, and teachers using a station in class).
- **No hiding the meaning.** Messages encoded to obscure their meaning are prohibited. In practice, that means **no encryption**. Everything you send can be read by anyone. (Standard digital modes are fine because their formats are published.)
- **No music, no obscene or indecent language, no false signals**, and nothing meant to help commit a crime.
- **No broadcasting** to the general public. Hams talk to other hams.
- **Identify your station** with your call sign at least every 10 minutes and at the end of a contact (§18).

#### The emergency exception, explained accurately

Section 97.403 says that nothing in the rules prevents an amateur station from using *any means of radiocommunication at its disposal* to provide essential communication for the **immediate safety of human life and immediate protection of property when normal communication systems are not available.** Section 97.405 says the same for a station in distress.

That exception is real, but read the conditions: *immediate* danger to life or property, and normal systems *not available*. It doesn't make it OK to use a ham radio to chat on GMRS during a power outage, or to call a friend on a business channel because the phones are slow. If you can call 911, call 911. The best emergency preparation is getting the right license and radio *before* the emergency, so you never have to lean on the exception at all.

> **Try It Yourself (15 mins):** Read sections 97.1 (purposes) and 97.113 (prohibited transmissions) on the eCFR website or Cornell's Legal Information Institute. In one sentence each, put three of the prohibitions in your own words.

---

### 16. Technician, General, Extra: What Each License Allows

The US has three amateur license classes available to new applicants. Each requires passing a multiple-choice exam (an **element**), and each builds on the one before.

| License | Exam(s) | Questions / pass mark | Big-picture privileges |
|---|---|---|---|
| **Technician** | Element 2 | 35 questions, 26 correct | All amateur bands **above 50 MHz** (6 m, 2 m, 1.25 m, 70 cm and up); limited HF (below) |
| **General** | Elements 2 + 3 | 35 questions, 26 correct | Most of the HF bands, voice and data, up to 1,500 W on most bands (30 m is CW/data at 200 W; 60 m has lower limits) |
| **Amateur Extra** | Elements 2 + 3 + 4 | 50 questions, 37 correct | Every amateur frequency, including the edges of the HF bands |

No Morse code test is required for any class, and the FCC sets no minimum age. Older Novice and Advanced licenses are no longer issued but can still be renewed by people who hold them.

#### Technician: the emergency-communications license

For local emergency work, Technician is all you need. Nearly all local nets, ARES operations, repeaters, APRS and VHF/UHF Winlink happen on 2 meters and 70 centimeters, and Technicians have full privileges there. On HF, Technicians currently get:

- **CW only** on parts of 80 m (3.525–3.600 MHz), 40 m (7.025–7.125 MHz) and 15 m (21.025–21.200 MHz);
- **10 meters:** CW, RTTY and data (including FT8) from 28.000 to 28.300 MHz, and **SSB voice** from 28.300 to 28.500 MHz;
- a power limit of **200 watts PEP** on those HF segments.

ARRL has petitioned the FCC to give Technicians more HF voice and data privileges. As of December 2026 that hasn't been adopted, so the privileges above still apply. Watch ARRL news for changes.

#### General and Extra

**General** opens most of the HF spectrum to voice and data: regional NVIS nets on 80 and 40 m, nationwide nets, and HF Winlink. If you enjoy Technician, General is the natural next step, and it's what most ARES leaders and HF emergency operators hold. **Extra** adds the remaining slices (mostly the low ends of the HF bands, popular for CW and long-distance contacts) and qualifies you to be a volunteer examiner for every class.

![Band charts for 80, 40, 20, 15 and 10 meters showing segments for Extra, General and Technician: Technicians have CW only on parts of 80, 40 and 15 meters, nothing on 20 meters, and CW, data and a phone segment on 10 meters](figures/fig_hf_privileges.svg)

*Figure 6. Simplified HF privileges by class on five popular bands (Advanced and Novice omitted; some bands, like 60 meters, have extra rules). Technicians are limited to 200 W PEP on all of their HF segments, including 10 meters. The ARRL's printable US band chart is the authoritative one-page version.*

> [!TIP]
> **Plan to upgrade.** Many people pass Technician and General on the same day. You can take as many elements as you like at one session, and most teams let you try the next element free if you pass the first.

> **Try It Yourself (10 mins):** Download ARRL's US amateur band chart (it's free). Find the 2-meter band and the 10-meter band, and list what a Technician may do on each. Then find one HF band where a Technician has no privileges at all.

---

### 17. Studying for the Technician Exam

The Technician exam is 35 multiple-choice questions drawn from a **public question pool**. Every possible question, with its correct answer, is published in advance. That sounds like cheating, but it's how the system is designed: the pool defines exactly what a beginner should know.

#### The question pool in force

The **2026–2030 Technician pool** took effect on **July 1, 2026** and is valid through **June 30, 2030**. It was written by the NCVEC Question Pool Committee (a committee of the Volunteer Examiner Coordinators), released in December 2025, and revised slightly in February 2026 to fix the wording of a few questions. It has **409 questions**, and each exam draws one question from each of 35 groups across ten topic areas:

| Subelement | Topic | Where this guide covers it |
|---|---|---|
| T1 | FCC rules, descriptions and definitions | §6–7, §15–18 |
| T2 | Operating procedures | §20–24 |
| T3 | Radio wave characteristics and propagation | §9, §11 |
| T4 | Amateur radio practices and station setup | §19, §21, §30 |
| T5 | Electrical principles and math | §9, §12–13 |
| T6 | Electronic components and circuits | (study materials) |
| T7 | Station equipment and troubleshooting | §13, §38 |
| T8 | Modulation, digital modes and satellites | §10, §26 |
| T9 | Antennas and feed lines | §12–13 |
| T0 | Safety (electrical, RF, antenna) | §14, §27 |

If you study from a book or app, make sure it says **2026–2030**. Material for the older 2022–2026 pool is out of date. (The General pool in use is the 2023–2027 pool, valid through June 30, 2027; the Extra pool is 2024–2028, valid through June 30, 2028.)

#### Three good ways to study

1. **Read to understand, then drill.** A study guide (ARRL's *Ham Radio License Manual* is a long-standing choice; check that any book is the edition for the 2026–2030 pool) explains *why*, which makes the answers stick and makes you a better operator. Then use a flash-card or practice-exam site to drill.
2. **Drill with spaced repetition.** Free sites such as HamStudy.org show you each question until you get it right consistently, track your weak areas, and give practice exams in the real format.
3. **Take a class.** Many clubs run weekend "ham cram" sessions or multi-week courses ending in an exam. It's also the easiest way to meet the people you'll be talking to on the air.

#### A realistic plan

Most people pass Technician after **10–20 hours** of study over two to four weeks. A schedule that works:

- **Week 1:** read the rules and operating chapters (T1, T2) and do 20 minutes of drilling a day.
- **Week 2:** propagation, electrical principles, components (T3–T6). Do the math questions by hand once; there are only a few formulas.
- **Week 3:** equipment, modes, antennas, safety (T7–T0). Start full practice exams.
- **Week 4:** when you're scoring **85% or better** on several practice exams in a row, book the exam.

> [!NOTE]
> **Memorizing is OK; understanding is better.** You can pass by memorizing answers, and plenty of good operators did. But the questions are chosen because they matter on the air. Every answer you understand now is a problem you won't have to troubleshoot later.

> **Try It Yourself (20 mins):** Take one free practice Technician exam on HamStudy.org (or a similar site using the 2026–2030 pool) *before* you study anything. Note your score and the subelements where you missed the most. That's your study plan.

---

### 18. Exam Day and Your Call Sign

Ham exams in the US are given by **Volunteer Examiners (VEs)**: licensed hams accredited by a **Volunteer Examiner Coordinator (VEC)**. Sessions are held by local VE teams in libraries, fire stations and club halls, and many teams also hold **remote (online) sessions** over video.

#### Before the exam

1. **Get an FRN.** Register in the FCC's **CORES** system (it's free) and note your 10-digit FCC Registration Number. You'll need it on your application, along with an email address.
2. **Find a session.** HamStudy.org lists in-person and remote sessions from several VECs, and the ARRL VEC site has a session search. Register ahead; some walk-ins are welcome, some aren't.
3. **Know the fees.** There are two:
   - The **VE session fee**, set by the VEC or team. In 2026, ARRL VEC sessions typically charge \$15 (\$5 for candidates under 18), GLAARG remote sessions list \$10 with waivers for some groups (students, minors, military), and some teams (Laurel VEC, for example) test for free. One session fee usually covers every element you take that day.
   - The **FCC application fee** for a new license, paid to the FCC after you pass. It's been \$35; the FCC's December 3, 2026 order raises it to \$45 thirty days after publication in the Federal Register. Upgrades haven't carried an FCC fee. ARRL has covered the FCC fee for some young first-time applicants who test through ARRL VEC; check whether that program is still running.
4. **Prepare for the format.** In person: bring a government photo ID (or as the team instructs), your FRN, and pencils. A calculator is usually allowed if its memory is cleared, but ask. Remote: you'll need a computer with webcam and microphone, a quiet room you'll show the examiners on camera, and a stable internet connection. Read the team's instructions carefully.

#### After you pass

- The VEs grade your exam on the spot and give you a **Certificate of Successful Completion of Examination (CSCE)**. Keep it: it proves your credit for the element for 365 days if you're upgrading.
- The VE team sends your application to the VEC, which files it with the FCC. Once the FCC assigns an application file number, **you must pay the FCC fee within 10 days** (through the CORES system; you'll usually get an email with instructions, but you don't have to wait for it). If you miss the window, the application is dismissed and has to be refiled.
- When your **call sign appears in the FCC's Universal Licensing System (ULS)**, you're licensed and can transmit. That's often within a few days to a couple of weeks. The FCC doesn't mail paper licenses; you can download an official copy from ULS.

#### Your call sign

New licensees get a **sequential call sign** assigned by the FCC from the next available block. New Technicians receive a "2-by-3" call (two characters, a numeral, then three letters, in the style of KF0ABC). The numeral originally indicated a region of the country, but you keep your call sign if you move.

If you'd like a different call (initials, a short call, a family member's old call), you can apply for a **vanity call sign** for the same FCC fee; shorter formats are reserved for higher license classes.

Your license lasts **10 years**. Renew it online in the last 90 days before it expires. If it lapses, there's a two-year grace period to renew without retesting, but you **can't transmit** until it's renewed.

#### Using your call sign on the air

- **Identify** with your call sign at the **end of each contact** and **at least every 10 minutes** during it. On voice, identify in English; the phonetic alphabet (§22) is recommended.
- During emergency operations you'll often use a **tactical call** such as "Shelter 2" or "Net Control" for clarity. That's fine and encouraged, but you must still give your FCC call sign at the 10-minute mark and at the end.
- If you upgrade, you can use your new privileges right away by adding an indicator until the new license shows in ULS: "/AG" for a new General, "/AE" for a new Extra (for example, "KF0ABC slash AG").

```mermaid
flowchart LR
    A["Register in CORES, get FRN"] --> B["Study 2026-2030 pool"]
    B --> C["Book a VE session"]
    C --> D["Pass Element 2, get CSCE"]
    D --> E["VEC files with FCC"]
    E --> F["Pay FCC fee within 10 days"]
    F --> G["Call sign appears in ULS"]
    G --> H["On the air"]
```

> **Try It Yourself (15 mins):** Register in CORES and write your FRN on your family communications card from §5 (it's not secret, but there's no reason to post it publicly). Then search HamStudy.org for exam sessions within 30 miles of you and one remote session. Note the dates and fees.

---

## Part 4: On the Air

### 19. Choosing a First Radio (Without Breaking the Rules)

Your first ham radio is almost always a **dual-band handheld** covering 2 meters and 70 centimeters with FM voice. It reaches local repeaters, works for simplex with nearby friends, receives NOAA weather, and fits in a go-bag. You'll find three broad price tiers:

| Tier | Rough price | What you get |
|---|---|---|
| Budget imported handhelds | \$25–\$60 | Basic FM, often clumsy menus, variable build quality; fine for learning |
| Mid-range | \$80–\$200 | Better receivers, weatherproofing, USB-C charging, sometimes APRS or digital voice |
| Name-brand feature radios | \$250–\$600 | Built-in GPS and APRS, D-STAR or System Fusion, excellent receivers |

Honest advice: a budget radio is a fine way to start, and many experienced operators keep one in the car. Spend your next \$40 on accessories, not a fancier radio:

- **A better antenna** (§12). The single biggest upgrade.
- **A speaker-microphone**, so the radio can sit on your shoulder or a table.
- **A spare battery or AA battery case.** An AA case lets you run on store-bought or rechargeable AAs when you can't recharge.
- **A programming cable** (§21) if the radio doesn't program over USB-C or Bluetooth.

**Consider a mobile radio, too.** A 50-watt 2 m/70 cm mobile radio (often \$150–\$350) with a proper antenna is a far stronger station than any handheld, at home or in the car. For emergency work, a handheld plus a mobile is the classic pair.

#### Staying legal

Amateur transmitters don't need FCC certification for use on ham bands, which is why so many inexpensive models exist. The trouble starts when a radio that can tune outside the ham bands is used there. Before you transmit, check:

- **Keep amateur radios on amateur frequencies.** If you program FRS, GMRS, MURS or NOAA weather frequencies for *listening*, set them to receive only (most radios and CHIRP have a "TX inhibit" or "Duplex: off" setting).
- **For FRS or GMRS, buy a radio certified for that service** (§6–7).
- **Don't modify radios to transmit out of band**, and never transmit on public-safety frequencies.

> **Try It Yourself (15 mins):** Ask your local club or ARES group (most have a website or email) which radios members recommend for local nets and whether they use any digital voice mode. Write down the bands and modes you'll actually need before you shop.

---

### 20. Repeaters, Offsets and Tones

Repeaters are the backbone of local amateur communication, and they're the first thing that confuses new hams. Three settings make one work: **frequency**, **offset** and **tone**.

#### The split

A repeater listens on one frequency (its **input**) and transmits on another (its **output**) at the same time. You set your radio to *receive* on the output and *transmit* on the input. The difference is the **offset** (or split):

| Band | Standard offset | Common convention |
|---|---|---|
| 2 m | 600 kHz | Outputs below 147 MHz usually use a minus (−) offset; 147 MHz and up usually plus (+) |
| 70 cm | 5 MHz | Plus or minus depending on regional band plans |
| GMRS | 5 MHz | Input is 5 MHz above the output (467 vs 462 MHz) |

Directories write a repeater as something like **"146.940 − 100.0"**: output 146.940 MHz, negative offset, so your radio transmits on 146.340 MHz, with a 100.0 Hz access tone.

![Two frequency markers: your radio transmits at 146.340 MHz with a 100.0 Hz tone, and the repeater transmits at 146.940 MHz, 600 kHz higher](figures/fig_repeater_split.svg)

*Figure 7. A standard 2-meter repeater split. Most modern radios apply the standard offset automatically when you enter the output frequency, but always check.*

#### Tones

Many repeaters require a sub-audible **CTCSS tone** (often called a PL tone) on your transmitted signal before they'll repeat it. It keeps the repeater from responding to interference or to distant stations on the same frequency. Common tones look like 88.5, 100.0, 103.5, 123.0, 146.2 Hz. Some repeaters use **DCS** digital codes instead. Your radio has two tone settings that matter:

- **Tone (encode):** sends the tone when you transmit. That's what opens the repeater.
- **Tone squelch (TSQL, decode):** keeps your speaker quiet unless the incoming signal has the tone too. Useful in busy areas, but if it's wrong, you won't hear the repeater at all. When in doubt, use Tone (encode) only.

#### Repeater etiquette

- **Listen first.** If someone is talking, wait.
- **Pause between transmissions.** Leave a second or two so someone with emergency traffic can break in.
- **Keep it short.** Most repeaters have a **timeout timer** (often around three minutes) that shuts off a long-winded transmitter.
- **Don't "kerchunk"** (key up without identifying to test the repeater). If you want to test, say your call sign: "KF0ABC testing."
- **Know the courtesy tone.** The beep after someone unkeys means the repeater has reset its timer; wait for it before you talk.
- **Linked and internet repeaters** (EchoLink, AllStar, IRLP and others) connect over the internet. They're great on a normal day, but the links may drop when the internet does.

> **Try It Yourself (10 mins):** For the repeater "146.940 −, 100.0 Hz", what frequency does your radio transmit on? For "443.500 +, 127.3 Hz", what transmit frequency and tone? Then look up the three nearest 2-meter repeaters in a directory and write down output, offset and tone for each. *(Answers in Appendix D.)*

---

### 21. Programming a Radio: Keypad and CHIRP

A radio you can't program in the dark is a radio you won't use under stress. Learn both ways: the keypad (for field changes) and software (for setting up dozens of channels at once).

#### From the keypad

Every radio differs, but the steps are similar: switch to **VFO** (frequency) mode, enter the output frequency, set the offset direction and amount, set the tone mode and tone, then **store to a memory channel** and give it a name like "HOLLIS 94." Do it once with the manual open and write the button sequence on a card you keep in the radio's case.

#### With CHIRP

**CHIRP** is a free, open-source program for Windows, macOS and Linux that programs hundreds of radio models. The actively maintained version is called **CHIRP-next** (download it from the official site, chirpmyradio.com). The workflow:

1. **Connect the radio** with its programming cable. Cheap cables with counterfeit USB chips are a common source of trouble; buy one recommended for your model or a cable with a genuine chip.
2. **Download from radio** first (Radio → Download From Radio) and **save that file** as a backup before changing anything.
3. **Edit the channel list** like a spreadsheet: frequency, name, duplex (blank/`(None)` for simplex, `+` or `−` for repeaters, `split` for odd splits, or `off` to disable transmit), offset, tone mode, tone, power.
4. **Import repeaters** from an online directory using CHIRP's data-source query feature, or paste from a file your club shares.
5. **Upload to radio**, then test each channel.

A starter channel plan for a new Technician might look like this (fill in your own local repeaters):

| Ch | Name | Frequency (MHz) | Duplex / offset | Tone | Notes |
|---|---|---|---|---|---|
| 1 | LOCAL RPT | 146.940 | − 0.600 | 100.0 | Main county repeater, net night |
| 2 | BACKUP RPT | 147.150 | + 0.600 | 127.3 | Second repeater |
| 3 | 70CM RPT | 443.500 | + 5.000 | 127.3 | UHF repeater |
| 4 | 2M CALL | 146.520 | (None) (simplex) | none | National simplex calling |
| 5 | ARES SPX | 147.540 | (None) (simplex) | none | Your group's simplex frequency (ask) |
| 6 | 70CM CALL | 446.000 | (None) (simplex) | none | National 70 cm simplex calling |
| 7 | APRS | 144.390 | off (TX disabled) | none | Listen only unless you set up APRS |
| 8–14 | WX1–WX7 | 162.400–162.550 | off (TX disabled) | none | NOAA weather, receive only |

> [!TIP]
> **Share one file.** Many ARES groups and clubs publish a standard CHIRP file so everyone's channel 1 is the same repeater. During an activation, "go to channel 5" is faster and less error-prone than reading out a frequency, offset and tone.

> **Try It Yourself (30 mins):** Program three channels into your radio from the keypad only: your nearest repeater, 146.520 simplex, and the NOAA weather frequency you found in §4. Then install CHIRP, download your radio's memory, save a backup, and add five more channels from the table above with your own local data.

---

### 22. Talking on the Air: Phonetics, Procedure Words and Etiquette

On the air, clarity beats cleverness. A message that takes ten seconds longer but arrives correctly is the one that helps.

#### The phonetic alphabet

Letters like B, D, E, G, P, T and V sound alike over a noisy radio. Hams and emergency services use the international (ITU/NATO) phonetic alphabet:

| | | | | | |
|---|---|---|---|---|---|
| A Alfa | B Bravo | C Charlie | D Delta | E Echo | F Foxtrot |
| G Golf | H Hotel | I India | J Juliett | K Kilo | L Lima |
| M Mike | N November | O Oscar | P Papa | Q Quebec | R Romeo |
| S Sierra | T Tango | U Uniform | V Victor | W Whiskey | X X-ray |
| Y Yankee | Z Zulu | | | | |

Use them for call signs and for spelling anything unusual: "Street name is Ochs, I spell: Oscar Charlie Hotel Sierra."

#### Procedure words worth knowing

| Say | Meaning |
|---|---|
| **"This is"** | Separates who you're calling from who you are: "Net control, this is KF0ABC." |
| **"Over"** | I'm done talking and expect a reply. Optional on repeaters; useful on simplex and in noisy conditions. |
| **"Clear"** or **"Out"** | I'm done with this contact. (Not "over and out.") |
| **"Roger"** | I received your message. It doesn't mean yes. |
| **"Affirmative" / "Negative"** | Yes / no, clearer than the words "yes" and "no" in noise. |
| **"Say again"** | Repeat. (Not "repeat," which has a different meaning in some services.) |
| **"I spell"** | Spelling follows, phonetically. |
| **"Figures"** | Numbers follow. Say digits one at a time: "one four one five." |
| **"Stand by"** | Wait; I'll come back to you. |
| **"Break"** | On many nets, a station with urgent traffic says "Break" during a pause. Local conventions vary, so learn your nets' rules. |

Many hams also use **Q-signals** (QTH for location, QSL for confirming receipt) and casual jargon. They're fine for chatting, but in emergency work, use **plain language**. The person at the shelter may not be a ham.

#### How to make a call

- **On a repeater:** Listen, then say your call sign: "KF0ABC monitoring" or "KF0ABC listening." To call someone: "KF0XYZ, this is KF0ABC."
- **On simplex 146.520:** "CQ CQ CQ, this is KF0ABC, calling CQ on 146.520 and listening." (CQ means "calling any station.")
- **Push, pause, talk.** Press the push-to-talk button, wait about half a second, then speak, a few inches from the mic, in a normal voice. Release when done.
- **Think, then key.** Know what you're going to say before you transmit.

> **Try It Yourself (10 mins):** Spell your name, street and your (future) call sign phonetically, out loud, three times. Then write a 15-second "I'm on the air" script you could read the first time you check into a net.

---

### 23. Nets and How to Check In

A **net** is an on-air meeting at a scheduled time and frequency, run by a **net control station (NCS)** who decides who talks when. Nets are where you practice, meet local hams, and, in an emergency, where all the organized work happens.

#### Kinds of nets

- **Social and training nets:** weekly check-ins on a club repeater. Perfect for your first time on the air.
- **ARES and emergency nets:** practice nets on a regular schedule, and activation nets during real events.
- **SKYWARN nets:** activated during severe weather to collect spotter reports for the National Weather Service.
- **Traffic nets:** part of ARRL's National Traffic System, passing formal radiograms (§24).

A **directed net** means you talk only when net control calls on you. That's the norm for emergency nets, because it keeps a busy channel orderly. An **open net** is more like a conversation, with NCS stepping in as needed.

#### How a check-in goes

```mermaid
sequenceDiagram
    participant NCS as Net Control
    participant You as KF0ABC
    NCS->>You: "This is the Hollis County ARES net... Stations with emergency or priority traffic, call now"
    Note over NCS,You: pause, no traffic
    NCS->>You: "Taking check-ins. Please call"
    You->>NCS: "KF0ABC" (call sign only, then unkey)
    NCS->>You: "KF0ABC, go ahead"
    You->>NCS: "KF0ABC, Jordan, Elm Street, no traffic"
    NCS->>You: "KF0ABC, thank you Jordan, you're logged"
```

The pattern that works everywhere:

1. **Listen to the preamble.** Net control explains the rules, frequency and what kind of check-ins they want.
2. **Give your call sign only** (phonetically if signals are weak), then let go. Don't add a paragraph; net control may be logging several stations at once.
3. **When acknowledged**, give what they asked for, usually: call sign, name, location, and **"traffic" or "no traffic."** "Traffic" means you have a message to pass.
4. **Stay quiet** until called, and ask net control's permission before leaving: "KF0ABC, request to secure" (or "to leave the net").

```mermaid
flowchart TD
    L["Listen to net preamble"] --> E{"Do you have emergency or priority traffic?"}
    E -- Yes --> P["Call when NCS asks for priority traffic"]
    E -- No --> C["Give call sign when NCS takes check-ins"]
    C --> A{"Acknowledged?"}
    A -- No --> W["Wait; try again on the next call"]
    A -- Yes --> I["Call, name, location, traffic or no traffic"]
    I --> S["Stand by until called"]
```

> **Try It Yourself (one evening):** Find your local club's or ARES group's weekly net (their website or a repeater directory usually lists it) and **listen** to the whole thing. Write down the preamble's main points, how check-ins are taken, and how long it lasts. Once you're licensed, check in next week.

---

### 24. Emergency Traffic and Message Formats

In emergency work, a **message** (hams say **"traffic"**) is a written communication you pass from one person to another, accurately, without changing it. The habit that separates useful emergency operators from well-meaning ones: **write it down, read it back, pass it verbatim.**

#### Precedence: what goes first

| Precedence | Use it for | Example |
|---|---|---|
| **Emergency** | Life-threatening, urgent | "Person trapped, house collapsed at..." (normally 911 or the EOC, by voice, immediately) |
| **Priority** | Important and time-sensitive, but not life-or-death right now | Shelter needs drinking water by tonight |
| **Welfare** | Health and well-being of people in the disaster area | "We are safe at the high school shelter" |
| **Routine** | Everything else | Supplies for next week, test messages |

#### The ICS-213 General Message

The **ICS-213** is a one-page form from the **Incident Command System**, used across US emergency management. Served agencies (county emergency management, hospitals, the Red Cross) know it, so it's the form most ARES groups use. Its fields are simple: incident name, **To**, **From** (name and position), **Subject**, **Date**, **Time**, **Message**, **Approved by**, and a reply section at the bottom.

![A sketched ICS-213 General Message form filled in with a request to move a home oxygen user to a shelter with power](figures/fig_ics213.svg)

*Figure 8. An ICS-213 in the style of the FEMA form. Note the positions in the To and From fields: messages go from a role to a role, so they still make sense after a shift change.*

#### The ARRL Radiogram

The **ARRL Radiogram** is the long-standing format for the National Traffic System, and it's popular for welfare messages. Its **preamble** gives a message number, precedence, handling instructions (optional), the station of origin, a **check** (the word count of the text), the place of origin, the time filed and the date. Then come the address, the text, and the signature. Radiograms can use **ARL numbered messages**, standard phrases like "Everyone safe here. Please don't worry," sent as a code number to save time. The word count helps the receiving station confirm nothing was dropped.

#### Good habits for any format

- **Write it down before you transmit.** Never pass a message from memory.
- **Make the originator responsible for content.** Your job is to deliver it exactly, not to improve it. If it's unclear, ask the originator, don't guess.
- **Read back numbers and names**, using "figures" and "I spell."
- **Keep personal details to the minimum.** Everything on the air is public. Use names and medical details only as needed, and pass sensitive details to the agency by phone or in person when possible.
- **Log everything:** time, from, to, message number, how you passed it.
- **Don't pass rumors.** "I heard the bridge is out" is not traffic. "Bridge on Route 9 at Mill Creek closed, observed by KF0ABC at 1410" is.

> **Try It Yourself (20 mins):** Download a blank ICS-213 from FEMA's ICS forms page. Write a Priority message from "Block Captain, Elm Street" to "Shelter Manager, Hollis High School" asking for 20 cots and 40 blankets by 1800. Count the words in your message text. Then read it aloud to a friend, who writes it down; compare the two copies.

---

### 25. ARES, RACES, SKYWARN and Friends

A license and a radio make you capable. An organization makes you *useful*, because it connects you to the people who need communications help, and trains you before the day you're needed.

| Group | Who runs it | What it does | How to join |
|---|---|---|---|
| **ARES** (Amateur Radio Emergency Service) | ARRL field organization, local Emergency Coordinators | Provides communications to "served agencies": emergency management, hospitals, Red Cross, others | Licensed hams; register with your local Emergency Coordinator (ARRL membership not required) |
| **RACES** (Radio Amateur Civil Emergency Service) | Government emergency management, under FCC rule 97.407 | Hams formally enrolled with a civil defense or emergency management agency | Register with your county or state emergency management's RACES program |
| **SKYWARN** | National Weather Service | Trained storm spotters report severe weather to the NWS (many by ham radio) | Free spotter training, about two hours, from your local NWS office (online modules available) |
| **CERT** (Community Emergency Response Team) | FEMA program run locally | Neighborhood preparedness, light search and rescue, first aid; radios often used | Free local training course; no license needed |

ARES and RACES overlap a lot, and in many counties the same people do both: ARES is the ARRL's volunteer service, while RACES is a government program with specific FCC rules. For example, RACES drills are limited to one hour per week, with up to two 72-hour exercises per year with state approval.

#### Training worth doing

- **FEMA's free online courses IS-100 (Introduction to the Incident Command System) and IS-700 (National Incident Management System).** They take a few hours each, and they're prerequisites for ARRL's emergency communications course and for many ARES groups. IS-200 and IS-800 are common next steps.
- **ARRL's Introduction to Emergency Communications (EC-001)**, an online course on how amateur radio fits into emergency operations.
- **SKYWARN spotter training**, which makes you better at reading the sky whether or not you report.
- **Your group's own drills**, including the annual **Simulated Emergency Test** many ARES groups run, and **Field Day** in June, when clubs across North America set up stations on emergency power for 24 hours.

> [!NOTE]
> **Served agencies decide.** ARES doesn't self-deploy. You help when an agency asks, through your Emergency Coordinator. Showing up uninvited at a shelter with a radio, however kindly meant, adds to the chaos.

> **Try It Yourself (2–3 hours, spread over a week):** Complete FEMA IS-100 online. Then find your county's ARES Emergency Coordinator (your ARRL section's website lists them) and send a short email introducing yourself.

---

### 26. Digital Modes in Brief: APRS, Winlink, FT8

Voice is the universal language of emergency nets, but a few digital modes do jobs voice can't. Here's what each is for, so you know which to learn first.

#### APRS: position and short messages

The **Automatic Packet Reporting System** sends short data packets with your position, weather station readings, or brief text messages. In North America, the national APRS frequency is **144.390 MHz**. Hilltop **digipeaters** relay packets, and **internet gateways (IGates)** pass them to websites that map stations in real time. Some handhelds and mobiles have APRS built in; otherwise a phone app plus a small radio interface works. For emergency use, APRS tracks where field teams and vehicles are and sends short status messages.

#### Winlink: email over radio

**Winlink** is a worldwide system, run by volunteers, that lets you send and receive email (with small attachments and forms such as the ICS-213) over radio. Your station connects to a **gateway** (an RMS, Radio Message Server); if the gateway has internet, your message goes out as normal email. If the internet is down, Winlink can operate as a **radio-only network**, and stations can also connect **peer-to-peer**. Popular client software includes **Winlink Express** (Windows) and **Pat** (cross-platform). On VHF/UHF, Technicians can use packet or the VARA FM sound-card mode. HF Winlink in practice needs a General license, because Technicians have HF data privileges only on part of 10 meters. Many ARES groups and served agencies now rely on Winlink for lists, forms and spreadsheets that are painful to read by voice.

#### FT8: the weak-signal wonder

**FT8** is a digital mode in the free **WSJT-X** software that exchanges very short, structured messages (call signs, locations, signal reports) in 15-second cycles. It works with signals too weak to hear by ear, and it's how many new Technicians make their first long-distance contacts on 10 meters (28.074 MHz). It isn't designed for passing real messages, but it's a superb way to learn about propagation and HF station setup.

#### Others you'll hear about

- **Fldigi and the NBEMS tools:** free software used by many ARES groups to send forms and text over voice radios using audio tones.
- **AREDN:** a high-speed ham mesh network that carries IP data (video, VoIP, file sharing) over modified Wi-Fi gear on amateur microwave bands. The IP Networking guide in this series covers the underlying networking *(The "Pro Enough" Guide to IP Networking)*.
- **Digital voice** (DMR, D-STAR, System Fusion) as described in §10.

```mermaid
flowchart LR
    C["Your station (Winlink client)"] -->|"radio"| G["RMS gateway"]
    G -->|"internet up"| S["Winlink central servers"]
    S --> E["Ordinary email recipient"]
    G -.->|"internet down: radio-only network"| R["Another gateway or station"]
    C -.->|"peer-to-peer"| P["Another Winlink station"]
```

> **Try It Yourself (20 mins):** Visit a public APRS map website and find stations near you, including any digipeaters on local hills. Then read the "getting started" page on winlink.org and note which client would run on your computer.

---

### 27. Power in the Field: Batteries and Solar

The grid is the first thing to fail, so emergency stations run on batteries. Planning power is just arithmetic, and it's the part most people skip.

#### Know your loads

Every radio manual lists its current draw for receive and transmit. Typical figures (check your own):

| Device | Receive | Transmit |
|---|---|---|
| 5 W handheld (7.4 V pack) | well under 0.5 A | about 1.5–2 A |
| 50 W mobile (13.8 V) | about 0.5–1 A | about 10–12 A |
| Phone charging (USB) | about 0.5–2 A at 5 V | |

In emergency work you mostly **listen**. A common planning assumption is that you transmit about 10–15% of the time, which is why receive current matters as much as transmit current.

#### Capacity: amp-hours and watt-hours

A battery's capacity is given in **amp-hours (Ah)** or **watt-hours (Wh)**; multiply amp-hours by voltage to get watt-hours. A 100 Ah, 12.8 V battery stores about 1,280 Wh.

![Stacked bar showing a 24-hour budget for a 50 W mobile radio: 21 Ah listening, 30 Ah transmitting and 12 Ah for phone and lights, about 63 Ah total, below the roughly 80 Ah usable from a 100 Ah LiFePO4 battery](figures/fig_power_budget.svg)

*Figure 9. A 24-hour power budget for a mobile radio station (illustrative current draws). Listening adds up because it's most of the day.*

#### Batteries that make sense

- **AA cells and an AA case** for handhelds: simple, buyable anywhere, and they store well.
- **Spare Li-ion packs** for the handheld, kept charged.
- **12-volt LiFePO4 (lithium iron phosphate) batteries** for mobile and base radios. They're lighter than lead-acid, last many more cycles, and are more thermally stable than other lithium chemistries. A 20–100 Ah battery runs a mobile radio for a long day. Use a charger made for LiFePO4, and don't charge one below freezing unless it's built for it.
- **Portable power stations** (lithium batteries with built-in inverter and outlets) are convenient. Check that their DC output is clean enough not to add noise to your receiver.

**Wire it safely.** Put a **fuse at the battery end** of every positive lead, sized for the radio. Use wire thick enough for the current. Many ARES groups standardize on **Anderson Powerpole** connectors so anyone's radio plugs into anyone's battery.

#### Solar

A solar panel recharges batteries between uses. A rough daily estimate:

$$
\text{Wh per day} \approx \text{panel watts} \times \text{peak sun hours} \times 0.75
$$

The 0.75 covers real-world losses. A 100 W panel with 4 peak sun hours gives about $100 \times 4 \times 0.75 = 300$ Wh a day, enough to replace a quiet day of listening on a mobile radio. You need a **charge controller** between the panel and the battery (many power stations have one built in).

> [!WARNING]
> **Never run a generator, grill or camp stove indoors**, in a garage (even with the door open), or near windows: carbon monoxide kills. Don't run a car in a closed garage to charge a radio. Lithium batteries that are swollen, damaged or hot shouldn't be charged or used. The Emergency Preparedness guide covers home power safety in depth *(The "Pro Enough" Guide to Emergency Preparedness)*.

> **Try It Yourself (20 mins):** (a) A mobile radio draws 1 A on receive for 20 hours and 10 A on transmit for 2 hours. How many amp-hours is that? (b) How many watt-hours does a 100 Ah, 12.8 V battery store? (c) Estimate daily output from a 100 W panel with 4 peak sun hours. Then look up the current draw of your own radio in its manual. *(Answers in Appendix D.)*

---

## Part 5: Running Scenario: Jordan's First Storm

Time to put it together. This part follows one person, **Jordan**, a 19-year-old community college student who lives with a grandmother in a duplex on Elm Street in the fictional **Hollis County**. Jordan starts with zero radio knowledge in late summer and, by December, is a licensed Technician who helps the neighborhood through a storm that knocks out cell service for most of a day. Every step uses tools from Parts 1–4.

*The people, places, repeater and call signs in this story are made up. Real call signs belong to real people, so if one of these happens to match someone's, they had nothing to do with it.*

### 28. Weeks 1–4: From Zero to Call Sign

Jordan's interest starts with a summer power outage: 14 hours without power, phones on one bar, and a grandmother who uses a home oxygen concentrator (with backup tanks) and a family spread across three states. The family plan from §5 comes first. Jordan fills in the Ready.gov template, picks an aunt in another state as the out-of-area contact, prints wallet cards, sets up a NOAA weather radio programmed with the county's SAME code, and buys two FRS radios for the household.

Then Jordan finds the **Hollis Amateur Radio Club** website, which announces a free four-week Technician class ending with an exam session. The plan:

| Week | Study | Practice |
|---|---|---|
| 1 | Rules and operating (T1, T2) | 20 minutes a day on HamStudy.org; listens to the club net on a borrowed scanner |
| 2 | Waves, propagation, electricity (T3, T5) | Works every math question by hand once |
| 3 | Components, equipment, modes, antennas (T6–T9) | First full practice exam: 71% (25 of 35), one question short of passing |
| 4 | Safety (T0), weak areas | Four practice exams in a row at 86–91% |

Before exam day, Jordan registers in **CORES** for an FRN. At the session (in a library meeting room, three VEs, \$15 fee), Jordan passes Element 2 with 31 of 35, and is invited to try Element 3 for free, missing it by four questions. ("Next time.") Jordan pays the FCC fee in CORES the day the file number arrives, and nine days after the exam the call sign **KF0ABC** appears in ULS.

> **Try It Yourself (10 mins):** Make Jordan's four-week plan your own: write the dates of your four study weeks and the exam session you found in §18 on a calendar.

---

### 29. The First Handheld and the First Contact

Jordan buys a mid-range dual-band handheld, a 15-inch aftermarket antenna, a speaker-mic and an AA battery case (about \$150 total), then sits down with CHIRP and the club's shared channel file.

**The first problem:** the main county repeater, "HOLLIS 94" (146.940 −, 100.0 Hz), is loud and clear, but nobody responds to Jordan's call. A club member on the net suggests checking the tone. In CHIRP, the tone *value* is 100.0, but the tone *mode* column is blank, so the radio isn't sending it. Jordan sets the mode to **Tone**, uploads, and tries again:

> "KF0ABC, first time on the air, anyone around?"
>
> "KF0ABC, welcome! This is KF0XYZ, name's Dana, over in Millbrook. You're full quieting into the repeater. Congratulations."

**Simplex check:** next, Jordan and a neighbor who's also new (KF0DEF) test 146.520 simplex between their houses, about a mile apart. From indoors on handhelds, it's scratchy; from the front porches, solid. That's §11 in action: a few feet of height and a wall or two make a real difference.

Jordan also programs the NOAA weather frequencies as receive-only and the household FRS channels as **receive-only** on the ham radio (the family's FRS radios are for transmitting on FRS).

> **Try It Yourself (15 mins):** On your own radio, deliberately turn the tone mode off, try to open a local repeater (with an ID), and notice that nothing happens. Turn it back on and try again. You've just practiced the most common fix in §38.

---

### 30. A Simple Home Station

A handheld inside a duplex works on a good day, but Jordan wants something that will reach the county EOC's repeater reliably from home, even on battery. With the club's advice, Jordan puts together:

| Piece | Choice | Rough cost |
|---|---|---|
| Radio | 50 W dual-band mobile radio | \$200 |
| Antenna | Dual-band vertical, mounted on a short mast at the gable end, clear of power lines by a wide margin | \$70 |
| Feed line | 40 feet of low-loss coax (LMR-240 class) with weatherproofed connectors | \$60 |
| Power | 13.8 V power supply for everyday use, plus a 30 Ah LiFePO4 battery, fused, with Powerpole connectors | \$200 |
| Extras | SWR meter borrowed from the club, lightning disconnect plan (unplug coax at the window feed-through when storms threaten) | |

The landlord agrees to the gable-end mast in writing, since Jordan rents. The SWR measures 1.3:1 on 2 m and 1.5:1 on 70 cm. Jordan runs the RF exposure calculator from §14 for 50 W on 2 meters: the antenna is well outside the distance where exposure would be a concern for the family, and Jordan sets the radio to its medium power for everyday use anyway.

Finally, Jordan **tests the backup**: unplugs the power supply, runs the radio on the battery through a whole Thursday evening net, and checks the battery the next day. About a third was used. That's the kind of number you want to know *before* the storm.

> [!TIP]
> **Renters and apartments** have good options: a window-mounted or balcony antenna, a magnetic mount on a metal plate, a roll-up J-pole hung inside near a high window, or a mobile radio in the car used as your "base." Ask the landlord before mounting anything outside.

---

### 31. Joining the Net (and Getting Trained)

Jordan checks into the club's Tuesday net and the Hollis County ARES net on Thursdays for six weeks straight. Early check-ins are nervous ("KF0ABC... uh, Jordan, Elm Street... no traffic"), but by week three they're automatic. Net control occasionally asks newer stations to practice relaying a check-in from a station net control can't hear, which turns out to be great practice.

Meanwhile Jordan:

- completes **FEMA IS-100 and IS-700** online, then registers with the county **ARES Emergency Coordinator**;
- takes the free **SKYWARN** class at the county library;
- learns the group's standard **ICS-213** practice: every message written, read back, logged;
- joins the group's **Simulated Emergency Test** in October, passing two practice messages from a mock shelter at the high school;
- and, with the grandmother's blessing, talks to the **Elm Street block captain** (a neighbor who coordinates the street's CERT-trained volunteers). They agree that in an emergency, Jordan's home station will be the street's radio link to the county net.

The neighborhood setup that comes out of that conversation is simple:

```mermaid
flowchart LR
    N["Elm Street households"] -->|"FRS ch. 5, or knock on doors"| BC["Block captain"]
    BC -->|"written ICS-213"| J["Jordan, KF0ABC"]
    J -->|"2 m repeater or simplex"| NCS["ARES net control"]
    NCS --> EOC["County EOC"]
    NCS --> SH["Red Cross shelter"]
    EOC -->|"replies"| NCS
```

---

### 32. Storm Watch: The 72 Hours Before

In mid-December, the NWS forecast office starts talking about a strong coastal storm: heavy wet snow inland, high winds, and widespread power outages likely. Here's how Jordan's household and the ARES group use the lead time.

| When | Household | Radio and ARES |
|---|---|---|
| 72 hours out | NWS forecast discussion mentions the storm; review the family plan, refill prescriptions, count oxygen tanks | Charge every battery; test the home station on battery; top up the AA supply |
| 48 hours out | Call the oxygen supplier and doctor; confirm the utility's medical-needs list | ARES Emergency Coordinator emails an alert; members report availability |
| 24 hours out | Winter Storm Warning arrives on NOAA Weather Radio and weather apps (winter storm warnings don't trigger WEA); fuel the car | Print the channel list; pack forms and log sheets |
| 12 hours out | Block captain and Jordan walk Elm Street and note who may need help | Antenna and coax checked; lightning disconnect plan ready |
| Storm arrives | Everyone home, phones charged, flashlights out (no candles) | ARES net on standby; Jordan monitoring the repeater |

The checklist Jordan runs, which you can copy:

| Task | Done |
|---|---|
| Every battery charged: handheld packs, LiFePO4, phones, power bank, weather radio | |
| Radio tested on battery power; antenna connected; SWR checked | |
| Channel list printed and taped inside the radio case | |
| Blank ICS-213 forms, pencils, clipboard, log sheet, headlamp | |
| Family plan reviewed; out-of-area contact reminded | |
| Medical needs: tanks counted, supplier number on paper, utility medical list confirmed | |
| Car fueled (for charging and for evacuation if needed) | |
| ARES Emergency Coordinator told when Jordan is and isn't available | |

Notice what's on that list: mostly charging, writing things down and talking to people. That's what preparation looks like.

---

### 33. Storm Day: Cell Service Down

The storm arrives overnight. By 0400, power is out across most of the county. Cell service works poorly until mid-morning, then goes almost silent as cell site backup runs down and damaged lines keep sites isolated. Texts sit "sending." Local AM radio says crews can't start repairs until the wind drops.

**0730:** Jordan's weather radio sounds for a High Wind Warning extension. The family texts the aunt "OK, power out, all home, will check in at noon," and the text eventually goes through.

**0900:** The ARES Emergency Coordinator, on the 2-meter repeater, opens the **Hollis County ARES emergency net**. The repeater is on generator power. The preamble announces a directed net, priority and emergency traffic first, then check-ins from available stations. Jordan checks in from the home station on battery:

> "KF0ABC, Jordan, Elm Street, home station on battery, available as the Elm Street contact, no traffic."

Net control assigns tactical calls. Jordan becomes **"Elm Street"**; the high school shelter is **"Shelter 1"**; the EOC station is **"County."**

**1100:** The repeater drops off the air (its generator ran out of fuel). Net control moves the net to the group's **simplex frequency** in the channel plan, exactly as drilled. Jordan, at the gable-end antenna, can hear net control well, but a handheld station across town can't. Net control asks Jordan to **relay** for that station for an hour until the repeater comes back.

All through the day, Jordan writes everything down, uses the tactical call with the FCC call sign every 10 minutes and at the end of each exchange, and keeps the radio on low power except when relaying. At the noon check-in time, Jordan tries a text to the aunt again, and when it fails, puts the grandmother on FRS with the neighbors next door for a cup of tea and a check on everybody.

> [!IMPORTANT]
> **Know your own limits.** Jordan's job is communications. When the block captain asks about a downed power line, Jordan's answer is "stay well away, I'll report it," not "let me go look." Treat every downed line as live.

---

### 34. Four Messages for the Neighborhood

Over the day, Jordan handles four pieces of traffic for Elm Street. Each one shows a different part of §24.

#### Message 1 (Priority): oxygen user needs power

The neighbor at 40 Elm Street uses a home oxygen concentrator, and her backup tanks will last about six more hours. Her daughter's phone isn't working. It's not an immediate emergency yet, but it will be. The block captain writes an ICS-213 (Figure 8), and Jordan waits for net control's call for priority traffic:

> "Net control, Elm Street, KF0ABC, one priority message for County."
>
> "Elm Street, go ahead with your priority message for County."

Jordan reads the ICS-213 slowly, spelling the street name and reading numbers as figures. County reads it back, assigns a message number, and 40 minutes later sends a reply: a county transport van will take the neighbor and her daughter to the shelter at the high school, which has generator power. Jordan writes the reply on the bottom of the form and hands it to the block captain. (If her condition had changed for the worse at any point, this would have become Emergency traffic, as in Message 4.)

#### Message 2 (Situation report): line and tree down

A large tree is down across Elm Street at 3rd Avenue, with a power line tangled in it. Jordan sends a short, factual report when net control asks for situation reports:

> "Elm Street at 3rd Avenue, tree down blocking both lanes, power line down in the tree, line status unknown, area taped off by residents. Observed by KF0ABC at 1215."

Facts, location, time, source. No guessing about whether the line is live.

#### Message 3 (Welfare): "we're safe"

A family on the street wants to tell relatives in another state that they're fine. That's **welfare** traffic, lowest priority during the active emergency. Jordan writes it as an **ARRL Radiogram** using a numbered phrase, ARL ONE ("Everyone safe here. Please don't worry."), and lists it with net control for relay later in the day, when a station with a working internet connection or an HF link to the National Traffic System can take it. It's delivered by phone that evening.

#### Message 4 (Emergency): chainsaw injury

At 1530, a neighbor clearing branches cuts his leg badly. Another neighbor with first aid training applies direct pressure and the bleeding is under control, but he needs care now. The neighbor tries 911 on two phones: no service. Jordan breaks into the net during the next pause:

> "Emergency traffic, Elm Street."
>
> "All stations stand by. Elm Street, go ahead with your emergency traffic."
>
> "Adult male, deep cut to the lower leg from a chainsaw, bleeding controlled with direct pressure, conscious and talking, at 22 Elm Street. 911 calls failing. Request EMS."

County relays it to the 911 center by its own radio link, and an ambulance arrives 25 minutes later. Jordan never left the radio, and the first-aid neighbor never left the patient. (For bleeding control itself, see *The "Pro Enough" Guide to First Aid*.)

```mermaid
sequenceDiagram
    participant N as Neighbor (first aid)
    participant J as Elm Street (KF0ABC)
    participant NCS as Net Control
    participant C as County EOC
    participant D as 911 / EMS
    N->>J: 911 failing, needs EMS at 22 Elm
    J->>NCS: "Emergency traffic, Elm Street"
    NCS->>J: "All stations stand by. Go ahead"
    J->>NCS: Who, what, where, condition, request
    NCS->>C: Relay emergency traffic
    C->>D: Dispatch via county radio
    D-->>C: Unit en route
    C-->>NCS: "EMS en route, about 20 min"
    NCS-->>J: Relay to Elm Street
```

> **Try It Yourself (20 mins):** Write all four of Jordan's messages in the proper format: Messages 1 and 2 as ICS-213s, Message 3 as a radiogram text with a word count, Message 4 as a short spoken script. Read each aloud and time it. Which could you cut without losing meaning?

---

### 35. After Action: What Jordan Changed

Power returns to Elm Street the next afternoon; cell service comes back sooner. A week later, the ARES group holds an **after-action review**: what worked, what didn't, what to change. Some of Jordan's notes:

- **Worked:** the home station on a fused LiFePO4 battery ran the whole day with about 40% to spare. The printed channel list made the move to simplex instant. Written ICS-213s meant nothing was garbled.
- **Didn't:** the speaker-mic cable broke mid-afternoon (spare now in the kit). Jordan's phone died at 1600 because it kept searching for a signal (airplane mode next time). The block captain didn't know which neighbors had FRS radios (now on the street contact list).
- **Changes:** add a small solar panel and charge controller; study for General to join the state's HF net; volunteer to help refuel the repeater generator next time; teach two more neighbors to send an ICS-213.
- **Family plan update:** the noon check-in with the aunt failed twice. Next time, the plan adds a welfare radiogram through the net as a fallback.

The most important line in the review is the plainest: *the thing that made the day work was practice.* Every piece Jordan used had been tested at least once beforehand.

> **Try It Yourself (15 mins):** Run your own mini after-action review on any recent outage, drill or event, even a short one. Three headings: worked, didn't, change. Then make one change this week.

---

## Part 6: Mesh, Neighborhoods and When It Doesn't Work

### 36. Meshtastic and LoRa Mesh Networks

**Meshtastic** is free, open-source firmware for small, inexpensive radios that use **LoRa** (long range), a low-power digital modulation designed for tiny amounts of data over long distances. You pair a Meshtastic node with your phone over Bluetooth and send short text messages to other nodes. Each node also **relays** messages it hears, so messages hop across the **mesh** to reach people beyond direct range. No cell service, no internet, no license.

#### Why it's interesting for emergencies

- **License-free in the US as sold.** In the US, Meshtastic devices operate in the **902–928 MHz** ISM band under the FCC's **Part 15** rules for unlicensed devices. Buy hardware sold for the US 915 MHz band and set the region to US.
- **Cheap and low power.** Nodes cost roughly \$25–\$100 and run for days on a small battery; solar-powered nodes on rooftops or hills can run indefinitely.
- **Text and location.** Good for "we're OK," "meet at the park," and seeing where your group is on a map in the phone app.
- **Range** depends on height, as always: a few hundred yards to a couple of miles between handheld nodes in town, and many miles between well-placed rooftop or hilltop nodes.

#### Limits to know

- **It's text, slowly.** LoRa carries tiny amounts of data. Busy meshes get congested.
- **Everyone needs a compatible node and the same settings.** Nodes on different **modem presets** (speed/range settings) can't hear each other. In 2026, Meshtastic changed the default preset for new US nodes to one with a wider bandwidth (Long Turbo) after questions were raised about whether the older default (Long Fast) met the FCC's Part 15 rules for this band; existing nodes keep their settings when upgraded. Check what your local mesh uses, and keep firmware current.
- **Encryption and ham mode.** Meshtastic channels are encrypted by default, which is fine under Part 15 (the default channel's key is public, so treat the default channel as open). Licensed hams can switch a node into a licensed mode under Part 97 (with your call sign as the node's name) to use more power on amateur frequencies, but then **encryption must be off**, as with all amateur transmissions, and those nodes don't mix with the encrypted public mesh.
- **It's not an official channel.** Served agencies and 911 don't monitor Meshtastic. Treat it like a neighborhood group chat that works without towers.

Meshtastic isn't the only option: **MeshCore** is another LoRa mesh project, and hams use **AREDN** for high-speed IP mesh (§26). For how mesh routing works in general, see *The "Pro Enough" Guide to IP Networking*; for RF basics behind LoRa's long range, see *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices*.

> **Try It Yourself (one afternoon, two nodes):** Flash Meshtastic onto two supported nodes using the official web flasher, set the region to **US**, pair each with a phone, and send messages while one person walks away. Note the range from ground level, then put one node on an upstairs windowsill and try again.

---

### 37. Building a Neighborhood Comms Plan

Jordan's Elm Street setup (§31) is an example of the next step after a family plan: a few households agreeing how they'll share information when the phones don't work. You don't need ham radio for most of it.

#### The pieces

1. **A contact list** on paper: household names, address, phone numbers, who has which radio, who has medical or mobility needs (with their permission), who has useful skills (first aid, chainsaw, generator, Spanish).
2. **A gathering point and a notice board.** A front porch, a community room or a mailbox cluster, with a clipboard. Paper still works when everything else is down.
3. **A shared radio channel and schedule.** For example: "FRS channel 5, privacy code off, at the top of every hour for 10 minutes during an outage." FRS is cheap and every household can have one. GMRS (one license per family) adds range.
4. **A link outward.** One or two licensed hams on the street who can reach the county net, or a Meshtastic node on the highest roof. This is where a Technician license makes a neighborhood much more resilient.
5. **Roles.** A block captain (often CERT-trained) to coordinate, a radio operator, and backups for both.
6. **A drill.** Once or twice a year: everyone gets on the channel at a set time, the block captain takes check-ins like a net, and the ham relays a practice message to the county.

| Need | Tool | Who |
|---|---|---|
| Household to household | FRS, knocking on doors | Everyone |
| Across the neighborhood | GMRS, Meshtastic | A few households |
| Neighborhood to county services | Ham radio to ARES net | Licensed operators |
| Neighborhood to family far away | Welfare radiogram, satellite texting | Hams, phone owners |

> [!TIP]
> **Start small.** Five households on one street with FRS radios and a paper list beat a 200-household plan that exists only in a group chat. Ask your local CERT program or emergency management office whether they already support neighborhood groups; many do.

> **Try It Yourself (1 hour):** Draft a one-page comms plan for your street or building with the six pieces above. Share it with two neighbors and ask what's missing.

---

### 38. Nobody Can Hear Me: A Troubleshooting Playbook

Sooner or later you'll key up and get silence. The cause is almost always simple. Work through it in order, from the most common and cheapest to check.

```mermaid
flowchart TD
    S["Nobody answers"] --> H{"Can you hear the repeater or station?"}
    H -- No --> R["Check: right channel? squelch? volume? tone squelch set wrong? antenna on?"]
    H -- Yes --> K{"Does the repeater respond when you key up (courtesy tone, tail)?"}
    K -- No --> T["Check transmit tone mode and value, offset direction and amount"]
    K -- Yes --> Q{"Others say you're noisy or weak?"}
    Q -- Yes --> P["Power setting, battery, antenna, location, height"]
    Q -- No --> L["Maybe nobody is listening: call again, try a net time"]
    T --> F{"Still no?"}
    F -- Yes --> C["Reprogram from scratch; compare with a working radio; check directory is current"]
```

| Symptom | Likely cause | Fix |
|---|---|---|
| Hear the repeater fine; it ignores you | Tone not being sent (mode set to off, or tone squelch only), wrong tone value | Set tone **mode** to Tone (encode), confirm the value from a current directory |
| Repeater responds, but nobody hears you clearly | Too far, low battery, low power setting, rubber duck indoors | Go outside or upstairs, raise power, use a better antenna, try a closer repeater |
| You hear a repeater only faintly and can't get in | Weak path; the repeater's transmitter is stronger than your handheld | Height, better antenna, mobile radio, or a Yagi pointed at the repeater |
| Can't hear anything at all | Wrong channel, squelch too tight, tone squelch set wrong, volume, antenna loose | Turn off tone squelch, open squelch briefly to hear noise, check antenna and channel |
| Repeater keys up but your audio is choppy | Fringe coverage, multipath, moving vehicle | Move a few feet (really), stop the car, raise the antenna |
| Your transmit frequency is the same as receive on a repeater | Offset not set ("simplex") | Set duplex direction and offset (600 kHz on 2 m, 5 MHz on 70 cm) |
| High SWR or radio cuts power | Bad coax or connector, wrong antenna for the band, damaged antenna | Check every connector, try a known-good antenna, measure SWR |
| Radio was fine yesterday, now nothing | Accidentally changed setting, VFO instead of memory, key lock, reverse (REV) mode on | Return to memory mode, turn off REV, reset to your saved CHIRP file |
| Simplex works across the street but not across town | Line of sight (§11) | Height, a relay station, or use the repeater |
| HF contacts don't happen | Propagation: wrong band for time of day, solar conditions | Try a different band; check a propagation report or a reception-report website (such as a "reverse beacon" or PSKReporter map for FT8) |
| Meshtastic nodes can't see each other | Different region, preset or channel settings | Match region (US), modem preset and channel on every node |
| GMRS/FRS radios can't talk | Different channel or privacy code | Same channel; set privacy code to off on both to test |

Three habits make troubleshooting quick:

1. **Keep a known-good reference.** A saved CHIRP file, and a printed card with the correct frequency, offset and tone for your main repeaters.
2. **Change one thing at a time.** Then test with a quick, identified "KF0ABC testing" or by asking a friend for a signal report.
3. **Ask on the air.** "KF0ABC, can anyone give me a signal report?" is the most welcomed question on any repeater.

> **Try It Yourself (15 mins, with a friend):** Have a friend secretly change one setting on your radio (tone mode, offset direction, power, REV, squelch). Use the flowchart and table to find it. Swap roles.

---

## Appendix A: The "Pro Enough" Emergency Comms Cheat Sheet

### Numbers worth knowing (US)

| What | Number or frequency | Note |
|---|---|---|
| Emergency | **911** | Call if you can; text-to-911 where available |
| Poison Control | 1-800-222-1222 | |
| 2 m national simplex calling | 146.520 MHz FM | Move off after making contact |
| 70 cm national simplex calling | 446.000 MHz FM | |
| National APRS | 144.390 MHz | Packet data, North America |
| NOAA Weather Radio | 162.400, .425, .450, .475, .500, .525, .550 MHz | Receive only; program your SAME code |
| CB emergency | Channel 9 | Emergency and traveler assistance only |
| CB highway | Channel 19 | Informal road information |
| FT8 on 10 m (Technician OK) | 28.074 MHz USB dial | |

### Which service for which job (§6–8, §15–16)

| Service | License | Power | Range (typical) | Best for |
|---|---|---|---|---|
| FRS | None | 2 W (0.5 W ch. 8–14) | Blocks to a mile or two | Household, street |
| GMRS | \$35 now, \$45 after the Dec 2026 order takes effect; 10 years; family; no exam; 18+ | 5–50 W (0.5 W ch. 8–14) | Miles; county via repeaters | Families, neighborhoods |
| MURS | None | 2 W | Similar to FRS, better outdoors | Farms, small groups |
| CB | None | 4 W AM/FM, 12 W PEP SSB | Several miles (vehicles) | Highway info |
| Ham (Technician) | Exam, 10 years | Up to 1,500 W (200 W PEP on Technician HF) | Local to county; worldwide on HF | Nets, ARES, digital |
| Satellite (phone or device) | Plan / device | n/a | Anywhere with open sky | Remote or total outage |
| Meshtastic (Part 15) | None | Low | Mesh of hops | Text in a group |

### Repeater setup (§20)

| Band | Offset | Example listing | Your radio transmits on |
|---|---|---|---|
| 2 m | 600 kHz | 146.940 −, 100.0 Hz | 146.340 MHz with 100.0 Hz tone |
| 70 cm | 5 MHz | 443.500 +, 127.3 Hz | 448.500 MHz with 127.3 Hz tone |
| GMRS | 5 MHz | 462.650 (ch. 19) | 467.650 MHz with the repeater's tone |

Tone **mode** = Tone (encode) to open a repeater. Use tone squelch only if you know the repeater sends it.

### Formulas (§9–13, §27)

| Job | Formula | Example |
|---|---|---|
| Wavelength | $\lambda\ (\text{m}) = 300 / f\ (\text{MHz})$ | 146 MHz → 2.05 m |
| Quarter-wave vertical | $234 / f$ feet | 146 MHz → 19 in |
| Half-wave dipole | $468 / f$ feet | 7.2 MHz → 65 ft |
| Radio horizon | $d \approx \sqrt{2h}$ (miles, feet) | 500 ft → 32 mi |
| Decibels | $10 \log_{10}(P_2/P_1)$ | ×2 = 3 dB, ×10 = 10 dB; 1 S-unit ≈ 6 dB |
| Ohm's law / power | $E = IR$, $P = EI$ | 13.8 V × 10 A = 138 W |
| Battery energy | Wh = Ah × V | 100 Ah × 12.8 V = 1,280 Wh |
| Solar per day | W × sun hours × 0.75 | 100 W × 4 h → 300 Wh |

### Net check-in and message habits (§22–24)

| Situation | Say or do |
|---|---|
| Checking in | Call sign only; when acknowledged: call, name, location, "traffic" or "no traffic" |
| You have urgent traffic | Wait for a pause or NCS's call for priority/emergency traffic: "Emergency traffic, [tactical call]" |
| Passing a message | Write it first; read numbers as "figures," spell with "I spell"; ask for a read-back |
| Precedence order | Emergency → Priority → Welfare → Routine |
| Identify | FCC call sign every 10 minutes and at the end (GMRS: every 15 minutes and at the end) |
| Leaving | "Request to secure" and wait for NCS |

### Go-kit for your radio (tape inside the case)

| Item | Have it? |
|---|---|
| Radio with programmed channels + printed channel list | |
| Better antenna and a roll-up J-pole with 15–25 ft of coax | |
| Two charged battery packs + AA case + AA batteries | |
| Speaker-mic (and a spare) and earbuds | |
| Charging cables (USB-C, car charger) | |
| Blank ICS-213 forms, log sheet, pencils, clipboard | |
| Headlamp and spare batteries | |
| Paper contact list and family plan copy | |
| Copy of license (or ULS printout) and FRN | |
| Water, snack, warm layer (you're part of the kit) | |

### Nobody can hear me: the 30-second check (§38)

Right channel? → Tone **mode** on and value correct? → Offset direction and amount right? → REV off? → Power on high? → Battery charged? → Antenna tight? → Step outside or go up a floor.

---

## Appendix B: The "Pro Enough" Glossary

### A
- **AM (Amplitude Modulation):** a mode that varies the strength of the carrier with the audio; used by AM broadcast, CB and aircraft.
- **Amateur Extra:** the highest US amateur license class, with all amateur privileges.
- **Amp-hour (Ah):** battery capacity; one amp for one hour.
- **Antenna analyzer:** an instrument that measures SWR and impedance across a range of frequencies.
- **APRS (Automatic Packet Reporting System):** a ham data system for positions, weather and short messages, on 144.390 MHz in North America.
- **AREDN (Amateur Radio Emergency Data Network):** high-speed IP mesh networking on amateur microwave bands.
- **ARES (Amateur Radio Emergency Service):** ARRL's volunteer program providing communications to served agencies.
- **ARL numbered message:** a standard radiogram phrase sent as a code, such as ARL ONE ("Everyone safe here. Please don't worry.").
- **ARRL (American Radio Relay League):** the US national association for amateur radio, founded 1914.

### B
- **Band:** a range of frequencies, often named by wavelength (2 meters, 70 centimeters).
- **Band plan:** a voluntary agreement on what modes go where within a band.
- **Bandwidth:** how much frequency space a signal occupies.
- **Block captain:** a neighborhood volunteer who coordinates a street or building in an emergency.
- **BNC:** a bayonet-style coax connector.

### C
- **Call sign:** the FCC-issued identifier for a station, such as KF0ABC (ham) or a four-letter, three-digit call (GMRS).
- **Capture effect:** in FM, the stronger of two signals takes over the receiver.
- **Carrier:** the unmodulated radio wave that modulation rides on.
- **CB (Citizens Band):** a license-free 40-channel service near 27 MHz.
- **Cell broadcast:** a one-to-many channel cell networks use to deliver WEA and similar alerts.
- **CERT (Community Emergency Response Team):** a FEMA-backed volunteer program training residents in preparedness, light rescue and first aid.
- **Charge controller:** a device that regulates solar panel output to safely charge a battery.
- **CHIRP / CHIRP-next:** free, open-source software that programs many radio models; CHIRP-next is the maintained version.
- **CMS (Common Message Server):** Winlink's central servers.
- **Coax (coaxial cable):** the shielded feed line connecting radio and antenna, 50 ohms for ham gear.
- **Coax types (RG-58, RG-8X, LMR-240, LMR-400):** common 50-ohm cables; thicker cable generally loses less signal.
- **CORES (Commission Registration System):** the FCC system where you get an FRN and pay fees.
- **Cospas-Sarsat:** the international satellite system that relays 406 MHz distress beacons to search and rescue.
- **Courtesy tone:** the beep a repeater sends after each transmission.
- **CQ:** a call to any station.
- **CSCE (Certificate of Successful Completion of Examination):** proof you passed an exam element, valid 365 days for upgrade credit.
- **CTCSS (Continuous Tone-Coded Squelch System):** a sub-audible tone used to access repeaters or quiet a receiver; often called PL tone.
- **CW (Continuous Wave):** Morse code by switching a carrier on and off.

### D
- **D layer / F layer:** lower and upper regions of the ionosphere; the D layer absorbs low HF by day, the F layer bends HF back to Earth.
- **dB (decibel):** a logarithmic ratio of power; 3 dB is double, 10 dB is ten times.
- **dBd / dBi:** antenna gain compared to a dipole / an isotropic radiator (0 dBd = 2.15 dBi).
- **DCS (Digital-Coded Squelch):** a digital alternative to CTCSS.
- **Derecho:** a long-lived, widespread windstorm from a line of thunderstorms.
- **Digipeater:** a station that relays APRS packets.
- **Digital voice:** voice sent as data (DMR, D-STAR, System Fusion).
- **Dipole:** a basic antenna of two equal wires fed in the middle; a half-wave dipole is about $468/f$ feet long.
- **Directed net:** a net in which stations talk only when net control calls on them.
- **DMR (Digital Mobile Radio):** a digital voice standard used by hams and businesses.
- **D-STAR:** a digital voice and data system for amateur radio.
- **Duplex:** a radio's setting for whether and how transmit frequency differs from receive (blank/`(None)` for simplex, `+` or `−` for standard repeater offset, `split` for custom transmit/receive frequencies, or `off` in CHIRP to disable transmit).

### E
- **EAS (Emergency Alert System):** alerts over broadcast radio, TV, cable and satellite.
- **EC (Emergency Coordinator):** the ARES leader for a county or area.
- **EC-001:** ARRL's Introduction to Emergency Communications course.
- **EchoLink / AllStar / IRLP:** systems that link repeaters and stations over the internet.
- **Element:** an FCC amateur exam: Element 2 (Technician), 3 (General), 4 (Extra).
- **Elmer:** ham slang for a mentor who helps new operators.
- **Emergency (precedence):** life-threatening, urgent traffic; always handled first.
- **EOC (Emergency Operations Center):** where government officials coordinate a disaster response.
- **EU-Alert:** the European Union's cell broadcast alert system.

### F
- **FCC (Federal Communications Commission):** the US regulator of radio.
- **Feed line:** the cable from radio to antenna.
- **Ferrite choke:** a magnetic bead or clamp on a cable that suppresses RF interference.
- **Field Day:** an annual June event where hams operate on emergency power for 24 hours.
- **Fldigi / NBEMS:** free software for sending text and forms over voice radios with audio tones.
- **FM (Frequency Modulation):** varies the carrier's frequency with the audio; the standard for VHF/UHF voice.
- **Frequency:** cycles per second, in hertz (Hz), kHz, MHz or GHz.
- **FRN (FCC Registration Number):** your 10-digit FCC ID number.
- **FRS (Family Radio Service):** a license-free 22-channel UHF service.
- **FT8:** a weak-signal digital mode in WSJT-X using 15-second exchanges.

### G
- **Gain:** how much an antenna concentrates energy in a direction.
- **Gateway (RMS):** a Winlink station that connects radio users to the Winlink system.
- **General:** the middle US amateur license class, with most HF privileges.
- **GMRS (General Mobile Radio Service):** a licensed, no-exam UHF family service with repeaters.
- **Ground plane:** a conducting surface or radials under a vertical antenna.
- **Ground wave:** an HF or MF signal that follows the Earth's surface for short distances.

### H
- **Handheld (HT):** a portable radio.
- **HF (High Frequency):** 3–30 MHz.

### I
- **ICS (Incident Command System):** the standard US structure for managing emergencies.
- **ICS-213:** the ICS General Message form.
- **Identification (ID):** giving your call sign as the rules require.
- **IGate:** a station that passes APRS packets to the internet.
- **Interstitial channel:** an FRS/GMRS channel between the main channels (channels 1–14).
- **Ionosphere:** the ionized upper atmosphere that bends HF signals back to Earth.
- **IPAWS (Integrated Public Alert and Warning System):** FEMA's system that carries WEA and EAS alerts.
- **IS-100 / IS-200 / IS-700 / IS-800:** free FEMA online courses on ICS and NIMS.
- **ISM band:** frequencies for industrial, scientific and medical use, also used by unlicensed devices (902–928 MHz in the US).

### J
- **J-pole:** a simple end-fed VHF/UHF antenna, often made from wire or ladder line.

### K
- **Kerchunk:** keying a repeater briefly without identifying; poor etiquette.

### L
- **LiFePO4 (lithium iron phosphate):** a stable lithium battery chemistry popular for 12 V radio power.
- **Line of sight:** VHF/UHF propagation that needs a mostly clear path.
- **Long Fast / Long Turbo:** Meshtastic modem presets; nodes must use the same preset to hear each other.
- **LoRa (Long Range):** a low-power, chirp spread-spectrum digital modulation used by Meshtastic.

### M
- **Mass care:** the emergency management function covering shelter, feeding and related services.
- **Memory channel:** a stored set of frequency, offset, tone and name.
- **Mesh network:** a network where nodes relay for each other.
- **MeshCore:** another open-source LoRa mesh project.
- **Meshtastic:** open-source LoRa mesh texting firmware.
- **Modulation:** changing a carrier to carry information.
- **Multipath / picket fencing:** signal fading as reflections combine, heard as fluttering on a moving mobile.
- **MURS (Multi-Use Radio Service):** a license-free five-channel VHF service.

### N
- **N connector:** a weatherproof threaded coax connector good at UHF.
- **NCS (Net Control Station):** the station running a net.
- **NCVEC (National Conference of Volunteer Examiner Coordinators):** the group whose committee writes the exam question pools.
- **Net:** a scheduled, organized on-air meeting.
- **NIMS (National Incident Management System):** the national framework that includes ICS.
- **NOAA Weather Radio (NWR):** NWS broadcasts on seven frequencies near 162 MHz.
- **Node:** one device in a mesh network.
- **NTS (National Traffic System):** ARRL's network of nets for passing radiograms.
- **NVIS (Near Vertical Incidence Skywave):** HF signals sent nearly straight up for regional coverage without a skip zone.
- **NWS (National Weather Service):** the US government weather agency.

### O
- **Offset (split):** the difference between a repeater's input and output frequencies.
- **Ohm's law:** $E = IR$.
- **Out-of-area contact:** a person far away who relays messages for your family.

### P
- **Part 15 / Part 95 / Part 97:** FCC rules for unlicensed devices / personal radio services / amateur radio.
- **Pat:** a cross-platform Winlink client.
- **Peak sun hours:** the equivalent number of hours of full sunlight a solar panel gets in a day.
- **PEP (Peak Envelope Power):** the peak power of a transmitted signal; used for SSB limits.
- **Phonetic alphabet:** standard words for letters (Alfa, Bravo, Charlie...).
- **PL tone:** common name for CTCSS.
- **PL-259 / SO-239:** the "UHF" coax plug and socket.
- **PLB (Personal Locator Beacon):** a 406 MHz distress beacon; register with NOAA.
- **Portable power station:** a lithium battery pack with built-in outlets and charging.
- **Powerpole (Anderson Powerpole):** a DC connector widely used by ARES groups.
- **Precedence:** a message's priority: Emergency, Priority, Welfare, Routine.
- **Priority (precedence):** important, time-sensitive traffic.
- **Propagation:** how radio waves travel.
- **Prowords (procedure words):** standard words like "over," "roger," "say again."
- **PSKReporter / reverse beacon network:** websites that show where your digital or CW signals were heard.

### Q
- **Q-signals:** three-letter codes starting with Q (QTH = location, QSL = received).
- **Question pool:** the public set of exam questions.

### R
- **RACES (Radio Amateur Civil Emergency Service):** amateur service under government emergency management, FCC rule 97.407.
- **Radials:** wires spread out below a vertical antenna to form its ground plane.
- **Radio Act of 1912:** the US law that first required radio station and operator licenses.
- **Radio horizon:** the farthest line-of-sight distance from an antenna, about $\sqrt{2h}$ miles.
- **Radio Relay International (RRI):** a traffic-handling organization that maintains numbered radiogram texts with ARRL.
- **Radiogram:** the ARRL formal message format.
- **Repeater:** an automatic station that retransmits signals on another frequency.
- **REV (reverse):** a radio button that swaps transmit and receive frequencies to listen on a repeater's input.
- **RF exposure:** human exposure to radio-frequency energy; limited by FCC rules.
- **RFI (Radio Frequency Interference):** unwanted radio energy in electronics or receivers.
- **Routine (precedence):** non-urgent traffic.
- **RTTY (Radioteletype):** a classic keyboard-to-keyboard digital text mode used on HF and VHF.
- **Rubber duck:** the short flexible antenna supplied with a handheld.

### S
- **SAME (Specific Area Message Encoding):** county codes that let weather radios alarm only for your area.
- **Satellite messenger:** a two-way subscription device (such as Garmin inReach or ZOLEO) that texts and sends SOS via satellite.
- **Satellite SOS / satellite messaging:** phone or device features that text via satellite.
- **Sequential call sign:** the next available call sign the FCC assigns to a new licensee.
- **Served agency:** an organization ARES supports (emergency management, Red Cross, hospitals).
- **Simplex:** radio to radio on one frequency, without a repeater.
- **Simulated Emergency Test (SET):** an annual ARES exercise.
- **Skip zone:** the region between ground-wave and skywave coverage where an HF signal isn't heard.
- **Skylo / Starlink:** satellite networks that carry phone satellite texting for some carriers and phone makers.
- **SKYWARN:** the NWS storm spotter program.
- **Skywave:** HF signals returned by the ionosphere.
- **SMA:** a small threaded coax connector used on handhelds.
- **Solar cycle:** the roughly 11-year rise and fall of solar activity that drives HF conditions.
- **SOS via satellite:** phone features that text emergency services by satellite (e.g., iPhone Emergency SOS via satellite, Pixel Satellite SOS).
- **Sporadic E:** patchy ionization that briefly opens 6 and 10 meters to long distances.
- **Squelch:** the circuit that mutes the speaker when no signal is present.
- **SSB (Single Sideband):** an efficient narrow voice mode used on HF.
- **S-unit:** a signal-strength step on a receiver's meter, about 6 dB.
- **SWR (Standing Wave Ratio):** a measure of how well an antenna system is matched.
- **System Fusion:** a digital voice system for amateur radio.

### T
- **Tactical call:** a role-based name used on a net ("Shelter 1"), alongside FCC IDs.
- **Technician:** the entry-level US amateur license.
- **Text-to-911:** texting emergency services, available in many but not all areas.
- **Third-party traffic:** messages passed by hams on behalf of non-hams.
- **Timeout timer:** a repeater feature that cuts off overly long transmissions.
- **Tone squelch (TSQL):** a receiver setting that stays silent unless the incoming signal carries the set tone.
- **Traffic:** messages passed over a net.
- **Tropospheric ducting:** weather conditions that carry VHF/UHF far beyond the horizon.
- **T-Satellite:** T-Mobile's satellite texting service using Starlink.

### U
- **UHF (Ultra High Frequency):** 300–3,000 MHz.
- **ULS (Universal Licensing System):** the FCC database of licenses.
- **USB / LSB (upper / lower sideband):** the two forms of SSB.

### V
- **Vanity call sign:** a call sign you choose rather than the next sequential one.
- **VARA FM / VARA HF:** sound-card digital modes used with Winlink.
- **VE / VEC (Volunteer Examiner / Coordinator):** hams who give exams / the organizations that accredit them.
- **VFO (Variable Frequency Oscillator) mode:** tuning a radio directly by frequency rather than by memory channel.
- **VHF (Very High Frequency):** 30–300 MHz.

### W
- **Watt-hour (Wh):** energy; watts times hours.
- **Wavelength:** the length of one cycle of a wave, $\lambda = 300/f$ in meters for $f$ in MHz.
- **WEA (Wireless Emergency Alerts):** alerts broadcast to cell phones through IPAWS.
- **Welfare (precedence):** messages about the health and well-being of people in a disaster area.
- **Winlink:** a volunteer-run system for email over radio.
- **Winlink Express:** the Windows Winlink client.
- **WSJT-X:** free software for FT8 and other weak-signal modes.

### Y
- **Yagi:** a directional antenna with a driven element and parasitic elements.

---

## Appendix C: Where to Learn More

### Rules and official sources
- **FCC Part 95 and Part 97 (eCFR or Cornell's Legal Information Institute):** the actual rules for personal radio services and amateur radio; short and readable.
- **FCC ULS and CORES:** license lookups, FRN registration, fee payment and license downloads.
- **FCC equipment authorization search (FCC ID):** check what service a radio is certified for.
- **NCVEC (ncvec.org):** the official question pools and errata.
- **FEMA Emergency Management Institute:** free IS-100, IS-200, IS-700, IS-800 courses.
- **Ready.gov and the American Red Cross:** family communication plan templates and preparedness guides.
- **NWS (weather.gov):** NOAA Weather Radio coverage and SAME codes, SKYWARN training schedules.
- **FCC/FEMA emergency communication tips:** short, official advice on texting and calling in disasters.

### Ham radio organizations and courses
- **ARRL (arrl.org):** licensing info, band chart, RF exposure calculator, RFI help, ARES, EC-001 course, Field Day.
- **ARRL VEC, GLAARG, Laurel VEC and other VECs:** exam sessions, in person and remote.
- **HamStudy.org:** free study, practice exams, and session search.
- **Your local radio club:** classes, exam sessions, elmers (mentors) and nets. The single best resource on this list.
- **Your county ARES Emergency Coordinator and RACES program:** where emergency service actually happens.
- **Radio Relay International and ARRL's NTS:** formal traffic handling and radiograms.
- **CERT (ready.gov/cert) and your local emergency management office:** neighborhood-level training.
- **Scouting America:** many troops and crews do radio activities, including the annual Jamboree on the Air; a good way for young people to get on the air with mentors.

### Books
- **ARRL, *Ham Radio License Manual*** (edition for the 2026–2030 pool): the standard Technician study guide.
- **ARRL, *The ARRL Handbook for Radio Communications*:** the big reference for everything technical.
- **ARRL, *The ARRL Antenna Book*:** antenna theory and dozens of buildable designs.
- **H. Ward Silver, *Ham Radio For Dummies* (Wiley):** a friendly overview of the whole hobby.

### Software and tools
- **CHIRP-next (chirpmyradio.com):** radio programming.
- **RepeaterBook and myGMRS:** repeater directories.
- **Winlink (winlink.org):** Winlink Express, Pat and documentation.
- **WSJT-X:** FT8 and other weak-signal modes.
- **APRS maps (such as aprs.fi):** see APRS activity near you.
- **Meshtastic (meshtastic.org):** firmware, web flasher, docs and region/preset guidance.

### YouTube channels
- **Ham Radio Crash Course:** approachable gear reviews and how-tos.
- **Dave Casler (KE0OG):** clear short explanations of exam topics and radio theory.
- **Ham Radio 2.0:** beginner-friendly operating and gear videos.

### Related Pro Enough guides
- *The "Pro Enough" Guide to Emergency Preparedness* (home power, kits, plans).
- *The "Pro Enough" Guide to First Aid* (what to do while help is on the way).
- *The "Pro Enough" Guide to Wilderness Survival* and *Camping & Backpacking* (satellite messengers and PLBs in the backcountry).
- *The "Pro Enough" Guide to Physics* (waves), *IP Networking* (mesh and IP over radio), *Building Lasers, Sonar & Sensing Devices* (RF basics).

---

## Appendix D: Answers to the Try It Yourself Problems

§1–8, §14–19, §21–23, §25–26, §28–29 and §35–38 are practical or open-ended (§30–33 have no exercises).

- **§9:** (a) $300/146.52 = 2.05$ m, the 2-meter band; (b) $300/7.2 = 41.7$ m, the 40-meter band; (c) $300/446 = 0.67$ m = 67 cm, the 70-centimeter band.
- **§10:** about $15/3 = 5$ SSB signals.
- **§11:** (a) $\sqrt{10} + \sqrt{10} \approx 3.2 + 3.2 = 6.3$ miles; (b) $\sqrt{1000} \approx 31.6$ miles; (c) $31.6 + 3.2 \approx 35$ miles (over flat terrain; less in practice).
- **§12:** (a) $234/146 = 1.60$ ft, about 19.2 in; $468/7.2 = 65$ ft. (b) 5 W → 50 W is $10\log_{10}(10) = 10$ dB; 50 W → 100 W is $10\log_{10}(2) \approx 3$ dB.
- **§13:** (a) 3 dB is half: about 25 W; (b) $7.4 \times 1.5 = 11.1$ W; (c) $R = E/I = 12/2 = 6\ \Omega$.
- **§20:** 146.940 − → transmit **146.340 MHz** with 100.0 Hz; 443.500 + → transmit **448.500 MHz** with 127.3 Hz.
- **§24:** answers vary; a sample text "Request 20 cots and 40 blankets at Hollis High School by 1800 today" is 13 words if "1800" counts as one word (figures groups count as one word each).
- **§27:** (a) $1 \times 20 + 10 \times 2 = 40$ Ah; (b) $100 \times 12.8 = 1{,}280$ Wh; (c) $100 \times 4 \times 0.75 = 300$ Wh per day.
- **§34:** formats as in §24; a good emergency script covers who, what, where, condition and what you're asking for in under 20 seconds.
