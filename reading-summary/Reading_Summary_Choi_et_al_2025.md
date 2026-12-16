# Reading Summary

**Research Methods in Management — Individual Assignment**

**Article:** Choi, S., Kang, H., Kim, N., & Kim, J. (2025). How does artificial intelligence improve human decision-making? Evidence from the AI-powered Go program. *Strategic Management Journal*, 46(6), 1523–1554. https://doi.org/10.1002/smj.3694

---

## Overview of the study

In 2016, AlphaGo beat Lee Sedol, one of the best Go players in the world. In February 2017, the first free AI Go program that was stronger than any human (Leela) became available to everyone. Choi and colleagues use this moment to ask whether human experts can *learn* from AI, not just use it as a tool. Go is a good setting because AI is banned during professional matches: if players play better after 2017, the improvement must come from what they learned, not from help during the game.

The theoretical starting point is **bounded rationality** (Simon): people cannot consider every possible option, so they stop searching once they find a solution that is "good enough". Go is an extreme example, because there are more possible board positions than atoms in the universe, and even the best players rely on habits and rules of thumb. The authors argue that AI can show humans better options they would never have found by themselves, which widens their search and improves their decisions. They also draw on the **information-processing view** of organizations: AI acts as an outside source of information that reduces uncertainty in decision-making.

The authors collected 24,973 professional games played from 2015 to 2019 by 1,241 players (749,190 moves). They used the AI program Leela Zero to score every move: move quality is the difference between the winning probability of the player's move and the winning probability of the AI's best move. The final sample has 46,454 player-game observations.

The main findings are:

- After the AI release, move quality improved by 0.756 percentage points, about 30.5% of the gap between humans and AI.
- Players' moves matched the AI's top suggestion more often, which suggests the improvement came from learning from AI.
- Younger players (under the median age of about 27) improved more than older players (0.203–0.268 percentage points more).
- Players made fewer errors (−33.7%) and smaller critical mistakes (−21.9%), and younger players won more often against older players (from 53.1% to 58.5%).
- Lower-skilled players gained the most, but all skill levels improved.
- The effect was strongest in the first 30 moves of a game, where uncertainty is highest.

---

## 1. What research question is being asked in this paper?

The paper asks two questions (Section 2.3):

1. **Does AI improve the decision-making of human experts, and if so, how?**
2. **How does the influence of AI differ across professionals by age and other characteristics?**

In the terms of the course, the first question is **explanatory** ("does X cause Y, and through what mechanism?"), and the second is about **moderation** (for whom is the effect stronger?). The authors also add a third, implicit question about **boundary conditions**: in which part of the decision process (early vs. late moves, high vs. low uncertainty) does AI help most.

The unit of analysis is the **player in a game** (player-game level), and the dependent variable is measured at the same level, so the level of theory and the level of measurement match. The course warns that a mismatch is a common reason for rejection, and this paper avoids it.

In class we learned a simple checklist for a good research question: it should be **interesting**, **feasible**, of the **right scope** and **measurable**. This paper passes all four tests:

- It is **interesting**, because almost every organization is currently asking how people and AI should work together.
- It is **feasible**, because the games are publicly archived and the AI is free, so the authors did not need access to a company or to private data.
- It has the **right scope**: it does not ask "does AI make people smarter in general?", but focuses on one clear group (professional Go players), one clear event (the 2017 release) and one clear outcome (move quality).
- It is **measurable**, because every move can be scored by the AI, which turns a vague concept, "decision quality", into a number.

This shows how much of a paper's value is decided before any data is analysed: a narrow, measurable question in a well-chosen setting makes the rest of the design possible.

One weakness: the authors state *research questions* rather than formal hypotheses, even though they build arguments (algorithmic aversion, vintage-specific human capital) that clearly predict a direction ("younger players benefit more"). Turning these into explicit hypotheses would have made the study easier to **falsify** in Popper's sense.

## 2. What are the real contributions of this paper?

Using Whetten's (1989) building blocks (**what, how, why, and who/where/when**), I see four real contributions.

**a) A new "what": AI as a teacher, not only an assistant or a replacement.** Most earlier work studies AI that helps people in real time (e.g., doctors using AI during diagnosis) or AI that replaces workers. This paper adds a third role: AI as an **instructor** that improves human skills, which stay with the person even when the AI is switched off. This is the main contribution.

**b) A step beyond the closest prior study.** Gaessler and Piezunka (2023, *SMJ*) found that early chess computers helped weaker players by acting as training partners. Here the AI is *better than the best human*, and the authors find that **all skill levels improve**, not only weak players. This changes the "who" in Whetten's terms: the benefit is not limited to people below the machine's level.

**c) Boundary conditions ("who, where, when").** The effect is larger for younger players, for less-skilled players, for players in countries with more exposure (China and Korea vs. Japan), and in the most uncertain part of the game. Boundary conditions are exactly what Whetten says a theoretical contribution should specify.

**d) A link to inequality.** Because younger players gain more, the paper suggests that learning from AI may widen gaps between age groups, while it narrows gaps between skill levels. This connects the study to a socially important topic.

How large are these contributions? The **what** and **who/where/when** parts are strong. The **why** part (why age matters) is weaker, as I explain in the critique below.

## 3. Why would this paper be accepted by a top-ranked journal?

**It is interesting in Davis's (1971) sense.** Davis argues that a study is interesting when it denies a taken-for-granted assumption of its audience. Two assumptions are challenged here: that AI mainly substitutes for or assists humans in real time, and that the world's best experts have little left to learn. The paper shows that even top professionals improved by learning from a machine.

**It is important in Tihanyi's (2020) sense.** Tihanyi asks that research be not only interesting but also important for organizations and society. Every firm is now asking how workers should learn alongside AI, and the age result raises a real question about fairness in workplace training.

**The setting solves a hard measurement problem.** In most jobs, we cannot see the quality of every single decision. In Go, every move is recorded, and AI can score each move objectively, even for games played *before* AI existed. This gives a clean, objective performance measure, unlike self-reported performance in a survey, which the course warns can suffer from **common method variance**.

**The release of the AI is close to a natural experiment.** The authors argue that DeepMind and the Leela developer did not build their programs because Go players asked for them, so the timing of the shock is unrelated to trends in player skill. This is the logic of a **natural experiment** taught in the course.

**It joins an ongoing conversation in the same journal.** It extends an *SMJ* paper (Gaessler & Piezunka) and responds to it directly, which editors value.

**It passes the editors' seven questions.** In Session 2 we learned the questions reviewers ask about any manuscript, and this paper has a good answer to each:

- *What's new?* AI as a teacher of experts who are already the best in the world.
- *So what?* Firms spend heavily on AI tools, and this shows they may also be training tools.
- *Why so?* Bounded rationality: AI widens the search for better options.
- *Well done?* A natural experiment, fixed effects and a falsification test.
- *Done well?* The writing is clear, with simple figures and a clearly explained main measure.
- *Why now?* Generative AI tools appeared in workplaces at the time of publication.
- *Who cares?* Managers, HR departments, educators and policymakers.

**The authors anticipated reviewers' objections.** They include an event study with leads and lags, several placebo-style checks, alternative definitions of the main variables, and a falsification test with an older, weaker program. This matches the course's checklist of "common problems in manuscripts": they addressed most of them before submission.

## 4. What are the strengths of this paper?

**Very large, objective, archival data.** 749,190 moves by 1,241 players over five years is a rich **panel**. Because the outcome is calculated by software rather than reported by players, there is no common method variance and no social desirability bias.

**Fixed effects that remove stable differences between players.** The models include **focal-player fixed effects** and **opponent fixed effects** (plus **quarter fixed effects** in the age models), with standard errors **clustered by player**. As we learned in Session 6, player fixed effects absorb stable traits such as talent or style, so the estimate compares each player with himself or herself before and after the AI release. Time fixed effects absorb shocks common to all players.

**A difference-in-differences design with a pre-trend check.** The age comparison is a version of DiD: younger players ("treated") are compared with older players ("comparison"), before and after February 2017. The authors test the **parallel trends assumption** with an **event study of leads and lags** (Figure 2b). The pre-release coefficients are close to zero, and the post-release coefficients are large and persistent. This is exactly the check the course says a DiD paper must show.

**Evidence that the effect is learning *from AI*, not just general improvement.** Three tests support the mechanism:

- **Move Match.** Players increasingly played the AI's top move. The effect gets smaller as the set of AI suggestions widens (0.031 for the top 1, 0.025 for the top 3, 0.018 for the top 5), which fits learning the single best move.
- **A falsification test with Crazy Stone.** An earlier, weaker Go program released in 2015 produced no improvement. In Popper's sense, the theory made a risky prediction ("only a program stronger than humans should help") that could have failed, and it survived.
- **A country comparison.** Players from China and Korea, where interest in AlphaGo was high, improved more than players from Japan, where exposure was low.

**The same "measuring instrument" for every year.** One threat to internal validity we learned is **instrumentation**: if the way an outcome is measured changes over time, the measure can show a change that did not really happen. The authors avoid this by scoring *all* games, from 2015 to 2019, with the same version of Leela Zero (May 2020). Games from before and after the release are judged by exactly the same standard, so the improvement cannot come from a change in the measure.

**More than one outcome, and effects across the whole distribution.** The authors do not rely only on move quality. They also look at errors, critical mistakes and, most importantly, **winning**, which is the real outcome for a professional and does not depend on the AI's scoring. They also use a **change-in-changes** method to estimate the effect at each skill level (quantile effects) instead of reporting only one average. This shows that the average does not hide a situation where only one group improves: the gains appear at every level and are largest for the weakest players. This answers a question an average effect cannot answer: *who* benefits.

**Many robustness checks.** Results hold with the mean instead of the median age cutoff, with three age groups, with monthly instead of quarterly fixed effects, and with different definitions of the "opening" (first 15 to 60 moves).

**Honest limitations.** The authors openly say there is no clean control group and no individual data on AI use, and they explain why their estimate is probably a lower bound.

---

## Critical assessment: weaknesses based on what we learned in class

Although the paper is strong, several design choices can be questioned using the concepts from the course.

### a) The main design is close to a one-group pre–post design

The headline result (+0.756 points) comes from a **time-trend analysis**: all players before vs. after February 2017. In Session 5 terms, this is close to a **one-group pretest–posttest design**, a *pre-experimental* design, because there is no untreated comparison group. Such designs are exposed to several **threats to internal validity**:

- **History.** Other events happened at the same time. Between late December 2016 and early January 2017, the "Master" version of AlphaGo played 60 online games against top professionals, and in May 2017 DeepMind published AlphaGo self-play games. Players could learn new ideas from *watching* these games without ever using an AI program. So the improvement may be real learning from AI, but not necessarily from *using* the AI tool, which is the mechanism the paper claims.
- **Maturation.** Players naturally improve with experience. The authors control for a linear trend, which helps, but a linear trend may not capture how fast a young professional improves.

The DiD by age is the stronger design, but it estimates something different: the *extra* effect for young players, not the total effect of AI.

### b) Age is a weak proxy for "using AI"

The treatment, use of AI, is never measured. Age is used as a stand-in, and age is linked to many other things:

- **Omitted variables (endogeneity).** Younger players are at an earlier stage of their careers and are still on a steep learning curve. Player fixed effects remove *stable* differences, but not *differences in growth over time*. If young players improve faster anyway, part of the age effect is maturation, not AI. The flat pre-trends make this less worrying, but only for the two years before the release.
- **Two mechanisms, no test between them.** The theory offers two reasons why young players benefit more: lower **algorithmic aversion** and more **vintage-specific human capital**. The data cannot tell them apart, because neither trust in AI nor digital skill is measured. A short **survey** of players' AI use and attitudes, combined with the archival data (a **multimethod design**, as recommended by Wellman et al., 2023, in our first session), would directly test the mechanism.

### c) Splitting a continuous variable into groups

Age is turned into a dummy at the median (under vs. over about 27). In Session 3 we learned to **never split continuous variables into groups**, because this throws away information, lowers statistical power, and makes the result depend on an arbitrary cutoff. The authors partly answer this with mean-age and three-group versions, but a model with age as a **continuous moderator** (Post × Age), with **simple slopes** plotted at different ages, would be the cleaner test.

### d) Construct validity: is "matching the AI" the same as "better decisions"?

Move quality is defined as closeness to the AI's best move, measured by **Leela Zero**, an AI of the same family that players learned from. This raises a **construct validity** question: the measure may partly capture *imitation of AI style* rather than *better judgment*. The fact that the effect is strongest in the first 30 moves, and falls from 0.203 to 0.050 when the analysis covers 180 moves, fits a simpler explanation: players **memorized new AI opening sequences**. That would be learning, but closer to copying a playbook than to improving decision-making skill, and the managerial implications ("AI makes managers better decision-makers") would be weaker. The authors partly address this by showing that young players also *won* more often, which is an outcome independent of the AI's scoring.

### e) Mediation analysis uses older methods and partly overlapping measures

The mechanism analysis (Table 5) uses the **Baron and Kenny (1986)** three-step approach and the **Sobel test**. In Session 3 we learned that Sobel assumes a normal distribution for the indirect effect (a × b) and that **bootstrap confidence intervals** are now the preferred test. In addition, the mediators (move quality, errors, critical mistakes) and the outcome (winning) are all measured from the **same game**, and move quality is built from winning probabilities. The mediator and the outcome are therefore partly the same thing, which makes the mediation result less informative than it looks.

### f) Sampling and reliability of the measure

In Session 3 we learned to define the **population**, the **sampling frame** and the **sample**, and to ask who is left out. The population here is professional Go players, but the sampling frame is **major games** in the Go4Go database, and players without age or ranking information in Go Ratings drop out of the analysis. Major games involve the best and most active players, so lower-ranked professionals and players who play less often are under-represented. Players can also leave the sample over time (**attrition**). If the players who stopped appearing after 2017 were those who did not adapt to AI, the remaining players would look better than the full population really is. A simple table comparing players who stayed with players who left would address this.

There is also a question of **reliability**. Every move is scored by one AI program. A different strong program (for example KataGo) might rank moves differently, especially in the opening, where several moves can be almost equally good. Scoring a random subsample of games with a second engine, and reporting how closely the two scores agree, would show that the measure is reliable and not specific to one program.

### g) External validity: from Go to management

Go has fixed rules, a clear winner, and immediate, objective feedback from the AI on every move. Most management decisions have none of these: the "best move" is unknown and outcomes arrive years later. Under Whetten's "who, where, when", the findings are strongest for **rule-based, high-feedback tasks** (chess, some medical diagnosis, coding). The authors acknowledge this, but the managerial section (HR, investor relations, fighter pilots) generalizes further than the evidence allows. The course calls this **over-interpreting findings**.

### How I would improve the study

1. Add a **survey of players' actual AI use** (hours per week, which programs, since when) to measure the treatment directly instead of using age.
2. Use **age as a continuous moderator** and plot simple slopes.
3. Test for **opening memorization**: check whether improvement appears in *new* positions that the AI never showed in common openings.
4. Use **bootstrap confidence intervals** for indirect effects.
5. Add an **event-study comparison around the AlphaGo Master online games** (December 2016–January 2017) to separate learning from watching AI games from learning from using AI tools.
6. Score a subsample of games with a **second AI engine** to check reliability, and compare players who stayed in the sample with those who left to check for **attrition bias**.

### Related research: what similar studies found

Two other studies help show how this research could have been stronger.

**Shin, Kim, van Opheusden and Griffiths (2023, *PNAS*)** studied almost the same question with Go data. They analysed 5.8 million moves by professional players from 1950 to 2021 and scored them with a superhuman AI. Like Choi et al., they found that human decisions improved clearly after superhuman AI appeared in 2016. Their important addition is a measure of **novelty**: they checked whether a move had ever been played before in that position. They found that players made more new, never-seen moves after AI appeared, and that these new moves were linked to better decisions. This speaks directly to my concern about construct validity. If players were only memorizing AI openings, we would expect *less* novelty, not more. Choi et al. could have used a similar novelty measure to show that players learned to *think* differently, not only to copy.

**Brynjolfsson, Li and Raymond (2025, *Quarterly Journal of Economics*)** studied 5,179 customer-support agents in a real company that introduced a generative-AI assistant. The tool was rolled out to different teams at **different times** (a staggered rollout), so agents who did not yet have the tool were a natural **control group**, which the Go study lacks. Productivity rose by about 14% on average, by about 34% for new and less-skilled agents, and very little for the most experienced ones. Agents who had used the tool also kept performing better during periods when it was not working, which suggests they had *learned* from it. These results support Choi et al.'s main message (AI can teach, and less-skilled people gain most) in an ordinary workplace, which answers part of my concern about external validity. The design also shows what the Go study could have done better: a **staggered DiD with a clean control group**, and a **measured treatment** (actual access to the tool) instead of a proxy such as age.

Together, these studies suggest the main finding is not unique to Go. They also show that measuring novelty and measuring actual AI use would have made Choi et al.'s explanation of *why* much more convincing.

---

## 5. In your opinion, what makes a good theory?

Based on the readings from Session 2, I think a good theory has five qualities.

**1. It explains *why*, not only *what*.** Whetten (1989) says a theory needs the **what** (which factors), the **how** (how they are related), the **why** (the logic behind the relationship) and the **who/where/when** (boundary conditions). Sutton and Staw (1995) warn that references, data, lists of variables, diagrams and hypotheses alone are **not theory**. The "why" is the heart of a theory.

**2. It can be proven wrong.** Following Popper, a good theory makes clear predictions that could fail when tested. A theory that can explain any result explains nothing.

**3. It is parsimonious.** It explains as much as possible with as few concepts as possible.

**4. It is interesting and important.** Davis (1971) says a theory is noticed when it denies an assumption its audience takes for granted. Tihanyi (2020) adds that it must also matter for organizations and society, not only surprise academics.

**5. It is a process, not only a product.** Weick (1995) argues that "theorizing" is a process of moving step by step toward better explanations, and DiMaggio (1995) reminds us that theory can play several roles: covering laws, enlightenment or narrative. A good paper should therefore show how its theory moves the conversation forward, even if it is not yet a complete theory.

**Applying this to the Choi et al. paper:** the study is very strong on **what**, **who/where/when** and **falsifiability**. The Crazy Stone test is a clear risky prediction that could have failed and did not. It is also both **interesting** and **important**. Its weakest point is the **why**. The paper builds on algorithmic aversion and vintage-specific human capital but does not measure either, does not separate them, and does not explain *what exactly* players learn from AI (general judgment or specific opening sequences). In Weick's terms, it is good *theorizing* in progress rather than a finished theory. In my opinion, this is acceptable for a first study of a new phenomenon, but the next step should be to measure the mechanism directly.

Following Sutton and Staw, I also notice that much of the paper's "theory" section is a **literature review** of AI research, followed by research questions. The figures and tables are excellent, but they show *that* young players improved, not *why*. The story about algorithmic aversion and vintage human capital is plausible, but other stories fit the same data. For example, young players simply have more free time to study, or they are still building their opening repertoire and so are more open to new openings. A stronger theory would say which story it believes and what result would prove it wrong. For example: "If algorithmic aversion is the reason, then older players who publicly praised AI should improve as much as young players." That kind of prediction would make the theory falsifiable.

On **parsimony**, the paper does well: one simple idea (AI widens a bounded search) explains the main result, the larger effect in the opening (where the search is widest) and the larger gains for weaker players (who had the narrowest search). Explaining three findings with one mechanism is exactly what parsimony means.

Overall, this paper taught me that a good theory and a good design support each other. Clean data from a natural experiment made the "what" convincing, but only theory can make the "why" convincing. For my own future research, I take three lessons from this paper:

- choose a setting where the outcome can be measured objectively;
- state hypotheses that could be proven wrong;
- measure the mechanism directly instead of using a proxy such as age.

---

## References

- Baron, R. M., & Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research. *Journal of Personality and Social Psychology*, 51(6), 1173–1182.
- Brynjolfsson, E., Li, D., & Raymond, L. (2025). Generative AI at work. *The Quarterly Journal of Economics*, 140(2), 889–942.
- Choi, S., Kang, H., Kim, N., & Kim, J. (2025). How does artificial intelligence improve human decision-making? Evidence from the AI-powered Go program. *Strategic Management Journal*, 46(6), 1523–1554.
- Davis, M. S. (1971). That's interesting! *Philosophy of the Social Sciences*, 1, 309–344.
- DiMaggio, P. J. (1995). Comments on "What theory is not." *Administrative Science Quarterly*, 40(3), 391–397.
- Gaessler, F., & Piezunka, H. (2023). Training with AI: Evidence from chess computers. *Strategic Management Journal*, 44(11), 2724–2750.
- Shin, M., Kim, J., van Opheusden, B., & Griffiths, T. L. (2023). Superhuman artificial intelligence can improve human decision-making by increasing novelty. *Proceedings of the National Academy of Sciences*, 120(12), e2214840120.
- Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics*, 69(1), 99–118.
- Sutton, R. I., & Staw, B. M. (1995). What theory is not. *Administrative Science Quarterly*, 40(3), 371–384.
- Tihanyi, L. (2020). From "that's interesting" to "that's important." *Academy of Management Journal*, 63(2), 329–331.
- Weick, K. E. (1995). What theory is not, theorizing is. *Administrative Science Quarterly*, 40(3), 385–390.
- Wellman, N., et al. (2023). Publishing multimethod research in AMJ: A review and best-practice recommendations. *Academy of Management Journal*, 66(4), 1007–1015.
- Whetten, D. A. (1989). What constitutes a theoretical contribution? *Academy of Management Review*, 14(4), 490–495.
