#!/usr/bin/env python3
"""Episode 9 script, from the Episode 9 plan (research/plan.pdf): Schenectady told from one fixed point of view, the GE sign on Building 37 (1926–2026).
Each chapter opens on its year card (the sign gauge: lit bulbs = people working under it) and ends on the plan's question.
Output: audio/lines.json (AI33 narrator) and script.md. Every fact is in FACTS.md.
Entry: id, chapter, text (spoken, numbers as words), subs (caption lines, digits). Quote cards (Q) are silent; 'hold' = seconds."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley, the series narrator
C, CARDS = [], {}
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))
def Q(ch, i, hold, **card): C.append((ch, i, '', [])); CARDS[i] = dict(hold=hold, **card)

# ── cold open · 22 June 2026 ──
L('hook', 'h01', "On the twenty-second of June, twenty twenty-six, a sign came back on in Schenectady, New York.",
  "On 22 June 2026,", "a sign came back on in Schenectady, New York.")
L('hook', 'h02', "General Electric. A hundred and sixty-seven feet of it, in letters ten feet tall, on the roof of Building thirty-seven, above the Mohawk River.",
  "General Electric. 167 feet of it, in letters ten feet tall,", "on the roof of Building 37, above the Mohawk River.")
L('hook', 'h03', "It first lit up in nineteen twenty-six. This year, it turned a hundred.",
  "It first lit up in 1926. This year, it turned a hundred.")
L('hook', 'h04', "In nineteen fifty, thirty-two thousand, four hundred people worked under it. Today, about two thousand.",
  "In 1950, 32,400 people worked under it.", "Today, about 2,000.")
L('hook', 'h05', "It saw everything in between. The night television told its first story. The war, and the strikes. The writer who turned this place into a nightmare about machines.",
  "It saw everything in between.", "The night television told its first story.", "The war, and the strikes.", "The writer who turned this place into a nightmare about machines.")
L('hook', 'h06', "The day the town's other giant, the one that built locomotives, shut its gates. And the year the company itself came apart.",
  "The day the town's other giant, the one that built locomotives,", "shut its gates. And the year the company itself came apart.")
L('hook', 'h07', "Every photograph in this film is Schenectady, with its place and its year. This is what that sign watched.",
  "Every photograph in this film is Schenectady,", "with its place and its year.", "This is what that sign watched.")
L('hook', 'h08', "This is Mill Town.", "This is Mill Town.")   # AUDIO: title-sequence/audio/this_is_mill_town_tag.wav, starts 1.2 s into the title clip

# ── 1886 · Two empty buildings ──
L('y1886', 'a01', "Eighteen eighty-six.", "1886")
L('y1886', 'a02', "Forty years before the sign, there was only the river, the Erie Canal, and a small Dutch town on the bank of the Mohawk.",
  "Forty years before the sign, there was only the river,", "the Erie Canal, and a small Dutch town on the bank of the Mohawk.")
L('y1886', 'a03', "Thomas Edison needed room. His machine works in New York City was too small to build the dynamos his electric light needed.",
  "Thomas Edison needed room. His machine works in New York City", "was too small to build the dynamos his electric light needed.")
L('y1886', 'a04', "Beside the canal in Schenectady stood two big, unfinished buildings. They'd been put up for a locomotive company, the McQueen works, and never used.",
  "Beside the canal in Schenectady stood two big, unfinished buildings.", "They'd been put up for a locomotive company,", "the McQueen works, and never used.")
L('y1886', 'a05', "Edison's men offered less than the owners wanted. So local businessmen put up seven thousand, five hundred dollars of their own to close the gap.",
  "Edison's men offered less than the owners wanted.", "So local businessmen put up $7,500 of their own to close the gap.")
L('y1886', 'a06', "The town paid to bring Edison in. He bought the property in June. The factory opened in October. By December, three hundred people worked there.",
  "The town paid to bring Edison in. He bought the property in June.", "The factory opened in October.", "By December, 300 people worked there.")
L('y1886', 'a07', "In eighteen ninety-two, Edison's company merged with a rival, and General Electric was born. Its main offices were here.",
  "In 1892, Edison's company merged with a rival,", "and General Electric was born. Its main offices were here.")
L('y1886', 'a08', "In nineteen hundred, GE opened a research laboratory in Schenectady, America's first industrial research laboratory. That year, ten thousand people worked at the Works.",
  "In 1900, GE opened a research laboratory in Schenectady,", "America's first industrial research laboratory.", "That year, 10,000 people worked at the Works.")
L('y1886', 'a09', "Schenectady had been a town of about fifteen thousand. How big would it get?",
  "Schenectady had been a town of about 15,000.", "How big would it get?")

# ── 1926 · The sign goes up ──
L('y1926', 'b01', "Nineteen twenty-six.", "1926")
L('y1926', 'b02', "By the twenties, the Works was a city inside the city. Hundreds of buildings, its own streets, its own railway, its own power plant.",
  "By the twenties, the Works was a city inside the city.", "Hundreds of buildings, its own streets,", "its own railway, its own power plant.")
L('y1926', 'b03', "In nineteen twenty, twenty-one thousand two hundred and twenty-five people worked there.",
  "In 1920, 21,225 people worked there.")
L('y1926', 'b04', "Its most famous mind was Charles Steinmetz, a hunchbacked mathematician who'd fled Germany and turned alternating current into something engineers could calculate.",
  "Its most famous mind was Charles Steinmetz,", "a hunchbacked mathematician who'd fled Germany", "and turned alternating current into something engineers could calculate.")
L('y1926', 'b05', "Not long before Steinmetz died, Edison came back to visit him. A cameraman followed them round the plant, through the workers lining the road.",
  "Not long before Steinmetz died, Edison came back to visit him.", "A cameraman followed them round the plant,", "through the workers lining the road.")
L('y1926', 'b06', "It was their last trip together. Steinmetz died in October nineteen twenty-three.",
  "It was their last trip together. Steinmetz died in October 1923.")
L('y1926', 'b07', "Then, in May nineteen twenty-six, GE put its name on the skyline. The sign went up on the roof of Building thirty-seven, and lit the whole Works at night.",
  "Then, in May 1926, GE put its name on the skyline.", "The sign went up on the roof of Building 37,", "and lit the whole Works at night.")
L('y1926', 'b08', "Across town, there was a second giant. The American Locomotive Company, ALCO. Its works had built engines in Schenectady since the eighteen-forties.",
  "Across town, there was a second giant.", "The American Locomotive Company, ALCO.", "Its works had built engines in Schenectady since the 1840s.")
L('y1926', 'b09', "In nineteen ten, Lewis Hine, who photographed child labour across America, caught boys walking through its gates to work.",
  "In 1910, Lewis Hine, who photographed child labour across America,", "caught boys walking through its gates to work.")
L('y1926', 'b10', "One company made the light. The other made the trains. Schenectady called itself the city that lights and hauls the world.",
  "One company made the light. The other made the trains.", "Schenectady called itself", "\"the city that lights and hauls the world.\"")
L('y1926', 'b11', "What else would GE send out from here?",
  "What else would GE send out from here?")

# ── 1928 · Television, from here ──
L('y1928', 'c01', "Nineteen twenty-eight.", "1928")
L('y1928', 'c02', "GE already ran a radio station in Schenectady, WGY. It even had its own company of actors, who performed plays for listeners who couldn't see them.",
  "GE already ran a radio station in Schenectady, WGY.", "It even had its own company of actors,", "who performed plays for listeners who couldn't see them.")
L('y1928', 'c03', "In January nineteen twenty-eight, an engineer named Ernst Alexanderson sent moving pictures through the air, to receivers in the homes of GE men.",
  "In January 1928, an engineer named Ernst Alexanderson", "sent moving pictures through the air,", "to receivers in the homes of GE men.")
L('y1928', 'c04', "The picture was tiny, and it flickered. But it moved.",
  "The picture was tiny, and it flickered. But it moved.")
L('y1928', 'c05', "And on the eleventh of September, the WGY players did something no one had done. They performed a play for television. A spy story called The Queen's Messenger.",
  "And on 11 September, the WGY players did something no one had done.", "They performed a play for television.", "A spy story called The Queen's Messenger.")
L('y1928', 'c06', "The first television drama in history went out from Schenectady.",
  "The first television drama in history went out from Schenectady.")
L('y1928', 'c07', "If you watched our last episode, you saw how American television ended. This is where it began.",
  "If you watched our last episode, you saw how American television ended.", "This is where it began.")
L('y1928', 'c08', "Then the money ran out.",
  "Then the money ran out.")

# ── 1931 · The bottom ──
L('y1931', 'd01', "Nineteen thirty-one.", "1931")
L('y1931', 'd02', "In nineteen thirty, twenty-five thousand people worked at the Works. A year later, after the crash, twelve thousand.",
  "In 1930, 25,000 people worked at the Works.", "A year later, after the crash, 12,000.")
L('y1931', 'd03', "More than half the jobs under the sign were gone in a single year.",
  "More than half the jobs under the sign were gone in a single year.")
L('y1931', 'd04', "And the Works manager decided who would go first. In July, he wrote to GE's president.",
  "And the Works manager decided who would go first.", "In July, he wrote to GE's president.")
Q('y1931', 'q01', 7.4, q=['"We have made a vigorous and honest endeavor', 'to remove all married women', 'from our payroll."'],
  who='Burton DeLack', role='Works manager, to GE president Gerard Swope, July 1931', src='THE OLD GE, 1886–1986, CH. 9 · SCHENECTADY COUNTY PUBLIC LIBRARY')
L('y1931', 'd05', "Schenectady itself had stopped growing. The census of nineteen thirty counted ninety-five thousand, six hundred and ninety-two people. The city would never be that big again.",
  "Schenectady itself had stopped growing.", "The census of 1930 counted 95,692 people.", "The city would never be that big again.")
L('y1931', 'd06', "How do you climb out of that?",
  "How do you climb out of that?")

# ── 1950 · 32,400 ──
L('y1950', 'e01', "Nineteen fifty.", "1950")
L('y1950', 'e02', "The way out was a war. By nineteen forty, twenty-two thousand were back at work. Then the orders came: turbines for warships, generators, radar.",
  "The way out was a war. By 1940, 22,000 were back at work.", "Then the orders came:", "turbines for warships, generators, radar.")
L('y1950', 'e03', "The married women who'd been pushed out a decade earlier were wanted again. By nineteen forty-four, about a third of the area's workers were women.",
  "The married women who'd been pushed out a decade earlier", "were wanted again. By 1944,", "about a third of the area's workers were women.")
L('y1950', 'e04', "There weren't enough people in town. Some came every day from as far as Rutland, Vermont.",
  "There weren't enough people in town.", "Some came every day from as far as Rutland, Vermont.")
L('y1950', 'e05', "When the war ended, the workers wanted their share. On the fifteenth of January, nineteen forty-six, they walked out, in the first strike across the whole of General Electric.",
  "When the war ended, the workers wanted their share.", "On 15 January 1946, they walked out,", "in the first strike across the whole of General Electric.")
L('y1950', 'e06', "The plant kept growing anyway. In nineteen forty-nine, GE opened a new turbine plant, and its car park was full.",
  "The plant kept growing anyway.", "In 1949, GE opened a new turbine plant,", "and its car park was full.")
L('y1950', 'e07', "And in nineteen fifty, the count reached thirty-two thousand, four hundred. The most people who ever worked under that sign.",
  "And in 1950, the count reached 32,400.", "The most people who ever worked under that sign.")
L('y1950', 'e08', "Who was watching all those people?",
  "Who was watching all those people?")

# ── 1952 · Ilium ──
L('y1952', 'f01', "Nineteen fifty-two.", "1952")
L('y1952', 'f02', "In nineteen forty-seven, a young army veteran took a job in GE's publicity office in Schenectady, writing press releases about the company's scientists. His name was Kurt Vonnegut.",
  "In 1947, a young army veteran took a job", "in GE's publicity office in Schenectady,", "writing press releases about the company's scientists.", "His name was Kurt Vonnegut.")
L('y1952', 'f03', "He watched. He saw a machine that could record a skilled machinist's work and repeat it, again and again, with no machinist at all.",
  "He watched. He saw a machine that could record", "a skilled machinist's work and repeat it,", "again and again, with no machinist at all.")
L('y1952', 'f04', "He quit, and in August nineteen fifty-two he published his first novel, Player Piano.",
  "He quit, and in August 1952", "he published his first novel, Player Piano.")
L('y1952', 'f05', "It's set in a city called Ilium, split by a river. On one side, the managers and engineers. On the other, the people the machines have replaced.",
  "It's set in a city called Ilium, split by a river.", "On one side, the managers and engineers.", "On the other, the people the machines have replaced.")
L('y1952', 'f06', "Readers in Schenectady knew exactly which city Ilium was.",
  "Readers in Schenectady knew exactly which city Ilium was.")
L('y1952', 'f07', "It was a nightmare. Was he wrong?",
  "It was a nightmare. Was he wrong?")

# ── 1969 · The locomotives stop ──
L('y1969', 'g01', "Nineteen sixty-nine.", "1969")
L('y1969', 'g02', "The first warning came from the other giant. Steam was finished. ALCO built diesels now, but the big railroads were buying from General Motors and from GE itself.",
  "The first warning came from the other giant. Steam was finished.", "ALCO built diesels now, but the big railroads", "were buying from General Motors and from GE itself.")
L('y1969', 'g03', "In nineteen sixty-nine, the last locomotives left the Schenectady works, and the plant closed. After a hundred and twenty years, the city stopped building engines.",
  "In 1969, the last locomotives left the Schenectady works,", "and the plant closed. After 120 years,", "the city stopped building engines.")
L('y1969', 'g04', "The city that lights and hauls the world didn't haul any more.",
  "The city that lights and hauls the world", "didn't haul any more.")
L('y1969', 'g05', "And people were already leaving. Not for other states, at first, but for the new suburbs: Niskayuna, Glenville, Rotterdam. The county kept growing until about nineteen seventy. The city had been shrinking since nineteen thirty.",
  "And people were already leaving. Not for other states, at first,", "but for the new suburbs: Niskayuna, Glenville, Rotterdam.", "The county kept growing until about 1970.", "The city had been shrinking since 1930.")
L('y1969', 'g06', "Now there was only GE.",
  "Now there was only GE.")

# ── 1986 · A hundred years, a tombstone ──
L('y1986', 'k01', "Nineteen eighty-six.", "1986")
L('y1986', 'k02', "For a while, GE held. Twenty-two thousand in nineteen seventy. Twenty-four thousand in nineteen eighty.",
  "For a while, GE held.", "22,000 in 1970. 24,000 in 1980.")
L('y1986', 'k03', "In nineteen eighty-one, GE got a new chairman, Jack Welch. Every business, he said, had to be first or second in its market, or be fixed, sold or closed.",
  "In 1981, GE got a new chairman, Jack Welch.", "Every business, he said, had to be first or second in its market,", "or be fixed, sold or closed.")
L('y1986', 'k04', "In Schenectady, that meant the Large Motor and Generator business would be shut down. And gas turbines, which had been built here for decades, were moving to South Carolina.",
  "In Schenectady, that meant the Large Motor and Generator business", "would be shut down. And gas turbines,", "built here for decades, were moving to South Carolina.")
L('y1986', 'k05', "Nineteen eighty-six was GE's hundredth year in Schenectady. The company put up a stone slab to celebrate it.",
  "1986 was GE's hundredth year in Schenectady.", "The company put up a stone slab to celebrate it.")
L('y1986', 'k06', "On the seventeenth of November, about eight hundred members of the union, Local three-oh-one, marched on city hall. The latest layoffs had cut three thousand jobs, nearly a quarter of what was left.",
  "On 17 November, about 800 members of the union,", "Local 301, marched on city hall.", "The latest layoffs had cut 3,000 jobs,", "nearly a quarter of what was left.")
Q('y1986', 'q02', 7.0, q=['"The slab was looking more and more', 'like a tombstone."'],
  who='An observer in 1986', role='as recorded by GE historian George Wise', src='THE OLD GE, 1886–1986, CH. 1 · SCHENECTADY COUNTY PUBLIC LIBRARY')
L('y1986', 'k07', "Welch's layoffs earned him a nickname: Neutron Jack. Like the neutron bomb, people said, he took out the people and left the buildings standing.",
  "Welch's layoffs earned him a nickname: Neutron Jack.", "Like the neutron bomb, people said,", "he took out the people and left the buildings standing.")
L('y1986', 'k08', "George Wise, who wrote the history of the old Works, calls the name inaccurate. But in Schenectady, the count under the sign kept falling.",
  "George Wise, who wrote the history of the old Works,", "calls the name inaccurate.", "But in Schenectady, the count under the sign kept falling.")
L('y1986', 'k09', "What was left?",
  "What was left?")

# ── 2024 · Three companies ──
L('y2024', 'm01', "Twenty twenty-four.", "2024")
L('y2024', 'm02', "The cuts went on for years, until the count under the sign levelled off at about two thousand. Thirty thousand fewer than at the peak.",
  "The cuts went on for years, until the count under the sign", "levelled off at about 2,000.", "30,000 fewer than at the peak.")
L('y2024', 'm03', "Then General Electric itself came apart. The medical business went first. And in April twenty twenty-four, the rest split in two: GE Aerospace, and GE Vernova, the power company.",
  "Then General Electric itself came apart. The medical business went first.", "And in April 2024, the rest split in two:", "GE Aerospace, and GE Vernova, the power company.")
L('y2024', 'm04', "Three companies, where there had been one. The Schenectady Works went to Vernova. It still builds steam turbines and generators.",
  "Three companies, where there had been one.", "The Schenectady Works went to Vernova.", "It still builds steam turbines and generators.")
L('y2024', 'm05', "Some things never changed. The Works still has its own ZIP code. One, two, three, four, five.",
  "Some things never changed.", "The Works still has its own ZIP code. 12345.")
L('y2024', 'm06', "And the sign?",
  "And the sign?")

# ── 2026 · Back on ──
L('y2026', 'n01', "Twenty twenty-six.", "2026")
L('y2026', 'n02', "The Works is building something new. In November twenty twenty-three, the first wind turbine ever made there was finished. Six point one megawatts.",
  "The Works is building something new.", "In November 2023, the first wind turbine ever made there was finished.", "6.1 megawatts.")
L('y2026', 'n03', "GE Vernova has announced a hundred and thirty million dollars for Schenectady since twenty twenty-three, and more than three hundred jobs. Then forty-one million more, and fifty jobs, in twenty twenty-five.",
  "GE Vernova has announced $130 million for Schenectady since 2023,", "and more than 300 jobs.", "Then $41 million more, and 50 jobs, in 2025.")
L('y2026', 'n04', "It's not thirty thousand. But after forty years of cuts, the Works is hiring again.",
  "It's not 30,000.", "But after forty years of cuts, the Works is hiring again.")
L('y2026', 'n05', "Across town, where ALCO built locomotives, there's a harbour now, with apartments, and a casino that opened in twenty seventeen.",
  "Across town, where ALCO built locomotives, there's a harbour now,", "with apartments, and a casino that opened in 2017.")
L('y2026', 'n06', "And the city is growing again, slowly. Sixty-seven thousand people in twenty twenty. Sixty-eight and a half thousand three years later.",
  "And the city is growing again, slowly.", "67,047 people in 2020. 68,544 three years later.")
L('y2026', 'n07', "In April twenty twenty-six, crews took the old sign down. GE Vernova rebuilt it from scratch, to look exactly as it did, with new lights inside.",
  "In April 2026, crews took the old sign down.", "GE Vernova rebuilt it from scratch,", "to look exactly as it did, with new lights inside.")
L('y2026', 'n08', "The old GE emblem from the roof sits on the lawn behind Building thirty-seven now.",
  "The old GE emblem from the roof", "sits on the lawn behind Building 37 now.")
L('y2026', 'n09', "And on the twenty-second of June, in its hundredth year, the sign came back on.",
  "And on 22 June, in its hundredth year, the sign came back on.")

# ── sign-off ──
L('end', 'z01', "It has looked down on thirty-two thousand four hundred people, and on two thousand. On the first television play, and on a march to city hall.",
  "It has looked down on 32,400 people, and on 2,000.", "On the first television play, and on a march to city hall.")
L('end', 'z02', "Did your family work under that sign, or at ALCO? Which building? Tell us below.",
  "Did your family work under that sign, or at ALCO?", "Which building? Tell us below.")
L('end', 'z03', "Next time on Mill Town: Bethlehem. The city that made the steel.",
  "Next time on Mill Town: Bethlehem.", "The city that made the steel.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=sp, subs=su, **({'card': CARDS[i]} if i in CARDS else {})) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · 22 June 2026', 'y1886': '1886 · Two empty buildings', 'y1926': '1926 · The sign goes up', 'y1928': '1928 · Television, from here',
         'y1931': '1931 · The bottom', 'y1950': '1950 · 32,400', 'y1952': '1952 · Ilium', 'y1969': '1969 · The locomotives stop',
         'y1986': '1986 · A hundred years, a tombstone', 'y2024': '2024 · Three companies', 'y2026': '2026 · Back on', 'end': 'Sign-off'}
out, last = ['# What Happened to Schenectady? The City GE Built — script', '',
             'Follows the Episode 9 plan: one fixed point of view, the GE sign on Building 37. Each chapter opens on a year. Quote cards are silent.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    if su: out.append(f'**{i}** ' + ' '.join(su))
    else:
        c = CARDS[i]; out.append(f'**{i}** *[on screen, silent]* {" ".join(c["q"])} — {c["who"]}, {c["role"]} ({c["src"]})')
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 140:.1f} min of speech')
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
