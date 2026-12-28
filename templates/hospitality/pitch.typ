// The builder copies only approved assets and the private JSON into a temporary directory.
#let b = json("brief.json")
#let ink = rgb("#0f0f14")
#let blue = rgb("#285bd5")
#let soft = rgb("#f0f5ff")
#let grey = rgb("#515563")
#let rule = rgb("#cfd6e6")
#let interview = "https://www.youtube.com/watch?v=vxrYXjTXJp4&t=144s"
#let film = "https://raw.githubusercontent.com/obenan-dashboard/obenan-sales-workspace/main/assets/product-film/obenan-concept-film-720p.mp4"
#set document(title: b.property + " | Guest discovery and direct bookings", author: "Obenan")
#set text(font: ("Helvetica Neue", "Arial", "Liberation Sans", "Libertinus Serif"), size: 15pt, fill: ink, lang: "en")
#set par(leading: 0.53em, justify: false)
#set page(paper: "a4", margin: (x: 15mm, top: 30mm, bottom: 23mm),
  header-ascent: 20%,
  header: [
    #grid(columns: (19mm, 1fr), align: (left + horizon, right + horizon),
      image("Logo_Dark.svg", width: 13mm, alt: "Obenan"), text(size: 10pt, fill: grey, b.property))
    #v(1mm)
    #line(length: 100%, stroke: 0.6pt + rule)
  ],
  footer: context [
    #line(length: 100%, stroke: 0.6pt + rule)
    #v(1mm)
    #text(size: 10pt, fill: grey)[#if b.training [Larkmoor Hotel  /  Training] else [Obenan  /  #b.property] #h(1fr) #counter(page).display("01")  /  06]
  ])
#let tag(s) = text(10pt, fill: blue, weight: 600, tracking: 0.9pt, upper(s))
#let title(s) = block(width: 100%)[
  #set par(leading: 0.29em)
  #text(size: 30pt, weight: 500, s)
]
#let note(t) = text(11pt, fill: grey, t)
#let panel(body) = block(width: 100%, fill: soft, inset: 14pt, radius: 5pt, breakable: false, body)
#let row(name, value) = block(width: 100%, breakable: false)[
  #line(length: 100%, stroke: 0.6pt + rule)
  #v(5pt)
  #grid(columns: (98pt, 1fr), gutter: 9pt, text(size: 14pt, fill: blue, weight: 500, name), value)
]
#let address(url) = block(width:100%)[
  #set par(leading: 4pt)
  #link(url, text(9pt, fill: blue, url.replace("/", "/\u{200B}")))
]
#let preview(url, poster, code, label) = block(width: 100%, breakable: false)[
  #grid(columns: (1fr, 34mm), gutter: 12mm, align: horizon,
    link(url, image(poster, width: 100%, alt: label)),
    align(center)[#link(url, image(code, width: 32mm, alt: label)) #linebreak() #note[Scan to watch]])
  #v(4pt)
  #link(url, text(fill: blue, size: 14pt, weight: 500, label))
  #address(url)
]

#tag("01    /    Direct bookings")
#v(6pt)
#title(b.finding)
#v(1fr)
#panel[
  #tag("A guest’s question")
  #v(5pt)
  #text(19pt)[“#b.guest”]
]
#v(1fr)
#row("First visit", b.observed)
#row("Next step", b.route)
#v(1fr)
#text(fill: blue, size: 18pt, b.change)
#v(1fr)
#note[Source dates #b.period. Search results can vary.]

#pagebreak()
#tag("02    /    AI visibility")
#v(6pt)
#title("How guests can find you before they know your name")
#v(1fr)
#panel[
  #tag("The destination we propose")
  #v(5pt)
  #text(size: 18pt, weight: 500, b.offer)
  #address(b.link)
]
#v(1fr)
#row("ObiGEO", b.publish)
#row("AI answers", b.verify)
#v(1fr)
#note[You approve the facts and the website connection. Each assistant chooses its sources and recommendations.]

#pagebreak()
#tag("03    /    Location management")
#v(6pt)
#title("One approved offer across the places guests look")
#v(1fr)
#panel[
  #text(19pt, weight: 500, fill: blue, b.offer)
  #v(5pt)
  #text(size: 13pt)[Google Maps     /     Apple Maps     /     Bing     /     Tripadvisor]
  #v(5pt)
  #text(size: 14pt)[We check which directories apply, create missing profiles where possible and flag duplicates.]
]
#v(1fr)
#row("Every 48 hours", b.refresh)
#row("Publishing", b.daily)
#row("Reviews", b.feedback)
#v(1fr)
#note[Obenan refreshes supported information on connected profiles. Each platform controls which updates it accepts and when they appear.]

#pagebreak()
#tag("04    /    " + if b.partner == "Owner-led" { "Guest experience" } else { "Creator concept" })
#v(6pt)
#title(b.concept)
#v(1fr)
#let steps = if b.partner == "Owner-led" { ("Website", "Profile", "Booking") } else { ("Opening", "Detail", "Invitation") }
#for (i, label) in steps.enumerate() [
  #row(label, b.frames.at(i))
]
#v(1fr)
#panel[
  #tag("Proposed Google Post")
  #v(5pt)
  #b.post
  #address(b.link)
]
#v(1fr)
#note[Confirm the facts, image rights and publishing permissions before sharing.]

#pagebreak()
#tag("05    /    Le Pain Quotidien")
#v(6pt)
#text(22pt, weight: 500)[“Obenan is way more advanced on the technology than any other competitor that I've met or seen out there.”]
#v(4pt)
#note[Joost Vastenavondt, CMO at Le Pain Quotidien at the time of recording]
#v(1fr)
#preview(interview, "lpq-joost-interview.jpg", "lpq-joost-interview-qr.svg", "Watch Joost's interview from 2:24")
#v(1fr)
#panel[
  #text(22pt, fill: blue)[3,373,300 direction requests]
  #v(3pt)
  Across 213 Google profiles in 20 countries, Le Pain Quotidien also recorded 1,396,645 website clicks.
]
#v(6pt)
#note[Google Business Profile, September 2023 to August 2026. Recorded 25 September 2026. People can act more than once. These actions do not establish visits or bookings.]

#pagebreak()
#tag("06    /    First 30 days")
#v(5pt)
#title(b.start)
#row("Your team", b.owner)
#if b.partner != "Owner-led" [#row("Creator", b.partner)]
#row("Obenan", b.first)
#v(1fr)
#panel[
  #text(size: 14pt, b.review)
  #v(6pt)
  #text(size: 15pt, fill: blue, weight: 500, b.decision)
]
#v(1fr)
#grid(columns: (42mm, 1fr, 26mm), gutter: 12pt, align: horizon,
  link(film, image("obenan-concept-film-poster.jpg", width: 100%, alt: "Obenan dashboard preview")),
  link(film, text(14pt, fill: blue)[Obenan dashboard preview #linebreak() #note[1 minute 8 seconds]]),
  link(film, image("obenan-concept-film-qr.svg", width: 26mm, alt: "Scan for the preview")))
#address(film)
