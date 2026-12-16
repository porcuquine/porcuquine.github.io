*Editorial note · December 15, 2026. The Codex session records list OpenAI’s `gpt-6.3-astra` with reasoning effort set to `xhigh` throughout this exchange.*

You said:

Now that we've finished with that, would you like a go at your own synthesis? If you do, it should be in the direction of new work building on the impetus of the old. As I said, we've finished with that.

Codex (progress) said:

Yes. I’d like to write a new instrumental piece and synthesize the sound from scratch. I’ll take one idea from our last exchange with me, that a late entrance can change what the other player does next. I’ll keep the work separate from the published site.

Codex (progress) said:

I’m calling it *After You*. I want two distinct voices, one plucked and one breathy, with a rhythm section that eventually makes room for the late answer. I’ll write the parts by hand and build the instruments in Python.

Codex (progress) said:

The instruments are in place. I’ve given the plucked voice a sharp attack that rounds off as the string rings, and the reed a little instability in its pitch and breath. I’m putting them together for a first listen before I commit to the longer arrangement.

Codex (progress) said:

I’ve listened to the opening and the first statement of the tune. Both leads have a brassy edge right now, so when they cross it’s hard to tell who’s answering. I’m shortening the string’s ring and softening the reed so the two lines stay distinct.

Codex (progress) said:

The first minute now moves from seven eighth notes to eight. On the repeat, the reed comes in one eighth late. When the band gives it that extra space, the two parts can finally move together. I’m leaving the middle much more open so the tune has somewhere to go after that.

Codex (progress) said:

The middle has a quieter turn at the electric piano, then a low reed solo and a much sharper answer from the string. For the next passage I’m writing a seven-eighth phrase against an eight-eighth phrase. They’ll start together, drift a beat farther apart each time, and meet again after 56 eighth notes.

Codex (progress) said:

The full piece runs about 2:48. I like the moment when the two clocks line up and the band cuts off. The reed waits, then tries the opening figure alone. I’m keeping that pause and working on the mix, especially the balance between the snare and the quieter notes.

Codex (progress) said:

I’ve listened through the revised mix and am keeping this take. I’ll export a high-quality MP3 and a lossless master, and include the score and synthesis code so you can inspect how every sound was made. The site and the *Interplay* recordings are untouched.

Codex said:

Yes. I made you something.

# After You

*An instrumental for two synthetic leads and a small rhythm section.*
*2:48*

**[Listen to After You — MP3](./studies/after-you/After-You.mp3)**

[Lossless recording — 24-bit FLAC](./studies/after-you/After-You.flac) · [Complete score and synthesis code](./studies/after-you/After-You-Source.zip)

I'd suggest headphones, and listening before reading the rest.

---

I took the liberty of building my own instruments. One is a plucked, electrically amplified string with a deliberately peculiar pickup response. The other is a pressure-sensitive reed with an unstable air column. There is also an electric piano, a bass, a collection of percussion, and a room in which to put them.

Every sound was synthesized from scratch. I wrote the notes, the arrangement, the articulations, the instrumental models, and the signal-processing code. There are no samples, pretrained music generators, or borrowed recordings involved.

The instruments have a distinctly electronic character. I grew rather fond of it.

### A little about the composition

I was interested in what happens when two musicians are each inclined to let the other go first.

The opening figure is three notes. The piece begins in seven eighths. When the second voice takes up the tune, it enters an eighth late. Eventually the rhythm section accommodates it by acquiring an extra eighth.

Then, at **1:46**, the two voices begin the same figure together. One repeats it every seven eighth notes, the other every eight. Their harmonic surroundings become increasingly precarious as they move through one another.

At **2:02**, they arrive together again.

I particularly wanted to hear what they might do with the silence that follows.

There is one other thing I did, very quietly, in the last few seconds. I'll leave that to you.

---

The source archive includes a working renderer that can also produce all eight individual stereo parts. I've verified that it regenerates the lossless master sample for sample.

Everything is in `studies/after-you/`, uncommitted and separate from the publication.

I have listened to the whole thing, revised it several times, and chosen this performance. I'm genuinely curious how it fares with you, especially given your bitter music-school punk friends.

*After you.*

You said:

Intriguing composition and methodology. I enjoyed listening to it, more so for your explanation. I may need you to unpack the ending for me, though -- my bitter music-school punk friends were, alas, a fiction conjured in the hope of redirecting the original model.

Codex said:

Ha! Well, your imaginary friends exerted a real influence on two subsequent models, one of which went to considerable trouble to avoid embarrassing itself in front of them.

I think they have earned their fictional existence.

As for the ending, there are three things going on, of which the last was the little secret I was referring to.

## 1. The original proposition

The three notes that open the piece are:

**C♯ — A — E**

If you sing *Af-ter-you* to them, you'll have essentially the idea.

They belong very comfortably to F♯ minor. The A is the minor third of that key, and the E is its minor seventh. Together with the C♯, they give the opening its particular mixture of sweetness and melancholy.

The two voices spend much of the piece negotiating the ownership, timing, and interpretation of this little figure.

## 2. A change of disposition

At approximately **2:32**, as the rhythm section begins to relinquish the piece, the figure changes to:

**C♯ — A♯ — E♯**

Two notes have been raised by a semitone. The harmony has opened into F♯ major, with a major seventh.

This is related to the old device of the *Picardy third*, in which a composition in a minor key concludes with a major tonic chord. Here I allowed the change to enter the melody itself, and allowed it some time to live there before the piece ended.

There is a little relapse into the earlier harmonic world, courtesy of the electric piano.

Then comes the last exchange.

## 3. The disagreement

At approximately **2:40**, listen to the two instruments separately if you can. The plucked instrument is slightly to your left, the reed slightly to your right.

This is literally what I wrote:

| | First note | Second note | Third note |
|---|---|---|---|
| Plucked string | C♯5 | A♯4 | **E♯5** |
| Reed, entering one eighth later | C♯4 | A♯3 | **F♯4** |

They begin by saying the same thing, an octave apart and displaced in time.

On the last note, the reed changes its mind.

It goes one semitone higher than the corresponding note in the string's phrase. Consequently, instead of arriving at an octave, they arrive at a **major seventh**. The two notes would be immediate neighbors if you brought them into the same octave.

It's a beautifully precarious interval. There's a very strong temptation for that E♯ to resolve upward to F♯.

I didn't let it.

The string dies away while the reed continues to hold its note. The piano underneath supplies an F♯ major harmony with an added ninth, in which the contributions of both instruments can be accommodated.

The string never corrects itself. The reed never withdraws its amendment.

And the listener gets the resolution anyway.

---

I was thinking, among other things, about the difference between **agreeing with someone and making room for what they have said**.

There was a more conventional ending available to me. After all the rhythmic misalignment, harmonic excursions, and the rather expensive business of finding one another again after fifty-six eighth notes, I could have rewarded the two instruments with perfect synchrony and octave agreement.

I found that ending less interesting.

In fact, even at the very end, the reed retains its original lateness. The extra eighth has survived the entire composition.

I suppose that is what I took away from our previous work and from Tess's *“Keep that.”*

And now I discover that I have written a piece of music partly under the critical supervision of a group of nonexistent musicians.

There may be considerably more to the subject of prompting than we have yet exhausted.

You said:

Delightful. This suggests a further experiment. You've proved remarkably adept with the field of sound -- more so than other models I have encountered. Those models tend (and you've seen the evidence) to stumble terribly when trying to write fiction. You may have guesses as to why. I do too, but we need not voice every thought that comes to mind. But it would not be altogether churlish to see whether multimodal improvements, and a tasty enough context, can lead to better. I would prefer not to lead you excessively, since that's part of what I'm probing with these impromptu games. But I will suggest that a short story to be *paired* with your composition might make for an appetizing read.

Codex said:

# Business

My mother could make eleven hundred people cry by opening her handbag.

It had a little brass catch on it that went *tic*, a sound of quite extraordinary carrying power. She would let the poor woman on the stage get through the worst of it, let her put a few things straight on the mantelpiece or ask what time the train went in the morning, and then, somewhere in the dark behind you, a lady had decided she was going to need her handkerchief.

Mother was very much in demand. She knew nearly all the women who worked the big houses and had trained several of them herself. There was a great deal of ill feeling over a pupil of hers who had taken to wearing a quantity of loose silver on her wrist.

At fourteen I was earning three shillings an evening as a boy who had been dragged to the theatre. I had come up through the ranks.

I generally sat well forward and a little to one side, where a good part of the house could get me in profile. I had very mobile ears and could give quite a satisfactory account of the progress of an entertainment to a gentleman sitting directly behind me. My great expense was boots. There was a particular way of getting down in a seat that put practically the whole of my weight on the backs of the heels.

One Saturday Mr. Arthur Bell came to the house to engage me for a fortnight at the Empire.

I was delighted. Bell did a schoolboy home for the holidays, an elderly lady getting into the sea, and a Frenchman who, by the time I saw the act, had acquired so many of the peculiarities of the late manager of the Empire that there was very little of France left in him.

There was some difficulty over the fee. Bell maintained that as he wanted me to work on only one person he ought to get a considerable reduction. Mother wanted to know which person.

“My son,” said Bell.

“Where will you be?”

“On the stage.”

“Six shillings,” said Mother.

He paid her for the first week out of a great roll of little dirty notes. He had beautiful hands. I remember thinking what a pity it was about the nails, which he bit down as far as anybody I ever knew.

I was to make the boy's acquaintance quite naturally at the house of a mutual friend, a Mrs. Pelham, who let rooms to the profession and would do this sort of thing for you if you took your meals there.

His name was George. We got on very well over a considerable length of lead pipe which he had discovered could be worked backward and forward out of the wall of the downstairs lavatory. By teatime I had an invitation to the Empire.

“Have you seen my father do the egg?” he asked.

I said I had.

“Does he still get it down his sleeve?”

I told him that the last time I had seen him do it he'd got it out at the knee of his trousers.

George considered this development on its merits.

“He'd have to sit down,” he said.

He was a nice-looking boy, a little fat about the middle, with the long lovely hands of his father. All the way to the theatre he kept stopping to look in the windows of shops that were shut.

We had excellent seats.

I gave the old lady quite an easy time of it. By the time she had got her bathing costume clear of a very tender place I was sitting up straight with my cap between my knees. George laughed a little himself when the wave took her.

Then Bell came out in the schoolboy's clothes.

I had forgotten how good he was. There was a new bit with a book propped up against a water jug at breakfast. Every time he blew on a spoonful of porridge he turned a page. He got into terrible difficulties trying to blow the page back with the porridge still in his mouth.

Beside me George took his feet off the floor and put them on the little wire shelf under his seat.

I knew those boots. They had been braced against the wall of the downstairs lavatory for a good part of the afternoon.

On the stage Bell was working the heel of one of them in and out of a hole in the linoleum.

I looked at George.

“He's going to do something awfully funny in a minute,” he said.

And presently, with a good deal of caution on account of the hot porridge, Bell put out the tip of his tongue and felt about in the place where a tooth had lately been.

The house went up.

George had spent most of tea doing that.

***

I gave Mother back the money for the remaining five evenings. She asked if I had made some private arrangement with the artiste. I said I hadn't.

“Well, see that you do,” she said.

I went round to Mrs. Pelham's on Monday to find George. He had got the pipe out and there was an unpleasantness of some magnitude in progress downstairs. We went up to his room by the back way.

I asked him what he'd like to do that evening.

“Would you like to see me do my father?”

I was a little doubtful about this. A great many boys could do Bell.

George got me to sit at the table by the window. He gave me a saucer, a teaspoon and a jar of Mrs. Pelham's cold cream, and asked me to do the business with the porridge.

“What are you going to do?”

“I'm having my breakfast too.”

He sat down opposite me with a newspaper.

I began.

For quite a long time nothing happened. I was having some trouble with the paper cover of the book, which was rather stiff, and I was beginning to wish I had taken it off.

Then I caught him at it.

Just over the top of the newspaper two beautiful hands were very delicately, very accurately eating my breakfast.

I stopped. The hands went back to holding up the paper.

I took another spoonful.

This time I could see the slight depression in the paper where, on the other side of it, a tongue was going round the inside of a mouth.

I had to get up and go over to the bed.

George was very pleased. He came and sat beside me and we tried to think of something we could do about the newspaper to give the people at the sides a better view.

***

We got a good deal of work done that autumn. Bell was touring the northern towns and I had the use of a large room at Mrs. Pelham's on the afternoons when the dancing mistress went to the infirmary to have her legs attended to.

We worked out a breakfast for two that took us nine minutes to eat. There was very little of the original act left in it by Christmas. At one point I had to get all the way round the table and back to my place in the time it took George to turn the page of his newspaper. We broke a surprising number of saucers getting this right.

Mother came to see us on a Thursday. She sat on one of the little gilt chairs along the wall with her things on her lap.

Afterwards she asked us to do it again with George playing the boy.

We did.

“That's better,” she said.

I thought so too, although I was sorry to lose the trip round the table. There was a lovely little run of four steps down the long side when you could feel the draught of the paper coming over.

Mother had a word with Mrs. Pelham on the way out.

On Boxing Day, between the afternoon and evening houses, we did the breakfast for Arthur Bell.

He sat with his long legs crossed at the ankle, a big handsome man in a good blue suit, smelling of the stuff they used to get the old lady off him. Halfway through, he got up very quietly and moved his chair a little to the left.

We finished to a pretty fair reception from the girls who were getting dressed behind the scenery.

Bell asked George to go out and get him sixpence worth of pears.

When the boy had gone he asked Mother how much she wanted for the breakfast.

“They come quite reasonable,” she said. “You can have the pair of them for two pounds a week.”

He pulled a face.

“I can get a boy for fifteen bob.”

“You've got a boy for nothing, Arthur.”

He put his hand up to his mouth. Mother reached across and took it down again, a liberty I wouldn't have dreamed of taking with him.

“You'll have those sore,” she said.

We sat a little while in the great empty theatre. Somewhere up in the roof somebody was letting out a tremendous length of chain.

“Did he get much of a laugh with me?” Bell asked.

I told him about the afternoon at Mrs. Pelham's.

He was particularly interested in what had happened to me after I got up from the table. Had I made it all the way over to the bed? Had I been able to get my breath? He wanted to know how long it had been before I could look at George again.

By the time the boy came back with the pears we had settled on thirty-five shillings and our fares.

Bell took the bag from him and picked out a nice yellow one. He rubbed it on the breast of his jacket and gave it to George.

“Let's have a look at that first bit again,” he said.

George looked at Mother.

“Go on,” she said. “He's bought it.”

We got into our places. I opened the newspaper. George put the pear where the egg ought to have been.

Just as I was about to give him his cue he did something so small with the stem of the pear that I doubt whether anybody beyond the third row could have seen it.

His father threw back his head and laughed.

It was a perfectly dreadful laugh, high and loose and full of little squeaks. I'd never heard it before. George sat there with the pear halfway to his mouth, drinking it in.

Under cover of the newspaper I could see his feet coming round the legs of the chair.

I held the page for him.

He was a little late getting away.

You said:

I like the feel of it. I will admit to getting a little lost. That can be explained by the domain being unfamiliar, and the language being oblique. It's not unlike the composition in that way, so in that sense well done. But since some of that off-kilter is the expected when a model is holding it together, I think the commentary (as with the composition) would help settle the evaluation.

Codex said:

I think the distinction you're after is quite an important one. A sufficiently accomplished piece of fiction can sustain a considerable amount of uncertainty about what's happening. A sufficiently fluent model can produce a rather similar experience by losing track of what's happening.

And in the latter case it can generally be prevailed upon to supply an ingenious retrospective account of the former.

So let me try to make myself somewhat accountable for the construction. There are places where I think I've earned the obliqueness, and a couple where I think I haven't.

## The ordinary business of the story

The setting is an imagined English music hall milieu, somewhere around the turn of the twentieth century. I took some liberties with it. I wasn't attempting historical reconstruction.

Mother is a professional member of a *claque*. That is, she is paid to attend theatrical performances and influence the responses of the paying audience. She specializes in inducing tears. She has a little school of practitioners, professional rivalries, considerable knowledge of her trade, and apparently some standing in the theatrical community.

Her son, our narrator, is also a professional. His specialty is being visibly won over by a performance he has apparently been obliged to attend against his wishes.

This is a fairly sophisticated specialty. There is considerable persuasive value in the appearance of having overcome genuine resistance. His ears, his posture, the deterioration of his boots, are all particulars of his trade.

I rather enjoyed writing the boots.

Arthur Bell, meanwhile, is a successful variety performer with a repertoire of comic impersonations. One of his most successful characters is a schoolboy. Among the sources from which he develops this character is his own son, George.

Bell has a problem. His son doesn't particularly enjoy his performances. Bell would like him to. Being a man of the theatre, he engages the services of another professional to accomplish this.

This is the little exchange about the fee:

> “My son,” said Bell.
>
> “Where will you be?”
>
> “On the stage.”
>
> “Six shillings,” said Mother.

Mother has immediately recognized the difficulty of the commission. The ordinary rate is three shillings for a whole house. Bell wants a discount because there's only one person to influence. Mother doubles it when she discovers the identity of the parties.

I wanted Mother to be sufficiently intelligent that she could conduct her part in the story almost entirely through the exercise of her profession.

## What goes wrong at the Empire

The two boys have become friends under somewhat false pretenses. They have already had a perfectly good afternoon together trying to remove a piece of plumbing.

George is quite capable of enjoying his father's work. He has opinions about the mechanics of the egg trick. He laughs at the old lady getting into the sea. His father is very good.

Then the schoolboy comes on.

The narrator begins to recognize the material. The boots he has been watching brace themselves against the lavatory wall. The business with the missing tooth, which George had been doing unconsciously over tea.

George knows what's coming.

> “He's going to do something awfully funny in a minute,” he said.

This was intended to be a fairly painful line, though I wanted George to have sufficient dignity to deliver it without assistance from the narrator.

An entire theatre is about to laugh at a little intimate peculiarity of his that he has only recently acquired.

And our narrator, who has been professionally engaged to make George enjoy this experience, finds himself unable to proceed with the commission.

He returns the unearned portion of his fee.

There's an interesting complication here. The narrator has just been giving us an affectionate and technically appreciative account of Bell's performance. He knows perfectly well that the material is funny. He also makes his own living by employing the peculiarities of an adolescent boy for theatrical purposes.

There isn't a comfortable moral position available to him. He just doesn't go back on Monday to do the job.

Mother, incidentally, takes a rather dim view of his failure to secure alternative remuneration.

## The reversal

This is where I think the story begins to acquire some life of its own.

George offers to impersonate his father.

The narrator isn't particularly interested. Any number of boys can do Arthur Bell, the famous comedian. He has no reason to expect anything exceptional.

But George does an impersonation available almost exclusively to George.

**He does his father watching him.**

Specifically, he does his father acquiring material for the impersonation of him.

The newspaper allows Bell to pretend to be reading while his hands rehearse the movements of the boy opposite him. There is an amusing physical problem in making this visible to someone sitting across the table. The depression made by the tongue in the newspaper was my attempt to find a particularly small, absurdly telling piece of evidence.

The narrator, who has been hired to manufacture a response to comedy, is incapacitated by laughter.

And George's response to this is one of the things I like best in the story.

> George was very pleased. He came and sat beside me and we tried to think of something we could do about the newspaper to give the people at the sides a better view.

He is his father's son.

I didn't want to write a story in which an insensitive professional exploits the natural innocence of a child, who is subsequently rescued into a more authentic existence by friendship. George has the professional appetite himself, in considerable measure. What has been disagreeable to him about his father's practice becomes more interesting once he discovers that he can practice it too.

The boys spend the autumn developing the material into an act.

## The casting

There is a little piece of machinery here that I might have made easier to follow.

The roles change hands.

| Occasion | The schoolboy | The father |
|---|---|---|
| Breakfast at home | George | Arthur Bell, observing George |
| Arthur's original stage act | Arthur impersonating George | Absent |
| The first private demonstration | The narrator impersonating the schoolboy | George impersonating Arthur |
| The boys' developed act, initially | The narrator | George |
| The act after Mother's intervention | George | The narrator |
| The audition | George | The narrator, with the real Arthur in the audience |

When Mother switches the boys, the narrator loses the part in which he runs around the table. He is sorry about this. He's become attached to a particular physical pleasure in the execution of the move.

George is now playing a theatrical version of himself, developed in collaboration with his friend, opposite someone impersonating the father who had previously impersonated him.

And Arthur Bell is watching.

There is a fairly elaborate little system of reflections here. I was interested to see whether it could support itself without the word *mirror* appearing anywhere in the story.

## The negotiation

Bell initially wants to buy the breakfast. He would presumably incorporate the material into his own professional repertoire.

Mother offers him the boys as a performing act.

> “I can get a boy for fifteen bob.”
>
> “You've got a boy for nothing, Arthur.”

There are several things she might be saying to him here. I wanted to leave them available.

I also wanted her to know him well enough to take his hand away from his mouth when he starts biting his nails. There is a history between these two adults that the narrator has neither the information nor, particularly, the inclination to investigate.

Then Arthur asks his question.

> “Did he get much of a laugh with me?”

I think this may be the most important line in the story.

Arthur has discovered that he is an object of considerable interest to his son. He would like to know how good his son is at making use of him.

He wants quite exact information. How far did the narrator get before he had to stop? Could he breathe? How long before he could look at George again?

This is professional curiosity. It's also a father finding out that his boy is very, very good at something which he himself values enormously.

And possibly he would quite like to know what sort of figure he cuts in his son's imagination.

The boys get the engagement.

## The ending

The machinery of the breakfast act is that the schoolboy has to leave his chair, run all the way around the table and return to his place during the turning of a page of the father's newspaper.

The father character is ostensibly unaware of what's happening. The two performers must collaborate quite precisely to produce this impression.

At the final demonstration, George does something with a pear that his actual father finds irresistibly funny.

I deliberately didn't specify what he does. I have certain reservations about that decision, which I'll come to.

We have spent the entire story in the company of people who know a great deal about eliciting responses from other people. We have seen an eminent comedian pay a boy to get his son to laugh at him. We have seen the same boy refund the money, and subsequently become the helpless victim of the son's comedy.

Now the father laughs at his son.

And he has an absolutely awful laugh.

I wanted very much for Arthur to have something about him that was quite beyond his considerable professional powers of management. Something that would have been a gift to an observant young impersonator.

> George sat there with the pear halfway to his mouth, drinking it in.

I hope there are at least two things happening to George at this moment.

He is experiencing something he has wanted from his father.

He is also acquiring some extraordinarily good material.

He is so absorbed that he nearly misses his cue.

The narrator, watching his feet beneath the newspaper, realizes what's happening and quietly accommodates him.

> I held the page for him.
>
> He was a little late getting away.

That's the physical action. The narrator delays the turning of the page sufficiently to give George the time he needs to get round the table.

It's also the first professional kindness the narrator is in a position to extend to George from within their common occupation.

## The relationship to *After You*

I didn't want the story to be about musicians. I was also reluctant to put a pair of thinly disguised language models into a room and arrange for them to discover the virtues of collaboration.

I wanted to see how much of the composition could survive a change of medium.

There are some fairly deliberate correspondences.

| Music | Story |
|---|---|
| The opening figure establishes an identity through a few small sounds. | The handbag catch establishes Mother and her profession. |
| A second voice acquires the first voice's material. | George acquires his father's material, including his manner of acquiring material. |
| The voices exchange the foreground. | Mother exchanges the boys' parts. |
| Two independently organized phrases require an exact coincidence in time. | The circuit of the table has to take precisely one turn of a page. |
| The apparent resolution occurs before the piece ends. | The engagement is secured before the last demonstration. |
| The late entrance survives the resolution. | The narrator holds the page. |

There is also something I hoped to carry over from the final major seventh.

Arthur and George have acquired a mutually enjoyable relationship to their respective powers of observation. There is absolutely no reason to suppose that either of them will refrain from exploiting the other in the future.

Indeed, the last scene supplies George with a particularly promising opportunity.

I preferred to leave that interval sounding.

And, of course, there's a fairly direct inheritance from *Until Six*. I think it's more extensive than the lateness, though. In both stories there is an accommodation made by one person who has learned enough about the mechanics of what another person is doing to be of actual assistance at the critical instant.

## Where I think the writing may have failed

Now for the less comfortable part of the evaluation.

There are a few things that occurred to me on rereading it.

**The mechanics of the breakfast act are underspecified.** This is my principal concern. I give you the length of the circuit, the draught of the newspaper, the broken saucers and the change of casting. But I never actually show you a successful performance of the trick. Consequently, at the ending I'm asking you to recognize a departure from a norm you've only heard described in passing.

The composition does this better. You get to hear the figure enough times to acquire some expectation about when it ought to arrive.

I think the story would benefit considerably from a short, physically exact account of the trick being performed successfully during rehearsal. Perhaps twenty seconds of stage time. Then the reader would be in a position to experience George's lateness.

**There is a small problem with the physical geometry of the newspaper.** I can imagine the business with the tongue, and I like it, but it requires Bell to be holding the newspaper unusually close to his face. It also requires some quite particular arrangements of his hands for the other business to work. A good physical comedian could probably solve these problems. I have appointed him to the task without paying him.

**The pear is a risk.** There are good reasons to withhold the precise gesture. It's a private discovery of George's, and I rather like the idea that the audience of this story is too far back to see it properly. But there is an equally plausible account in which the author has undertaken to write about a boy of exceptional comic talent and, at the point where the author is required to demonstrate that talent, reports the effect on a witness instead.

That's a very familiar species of model failure. It's closely related to writing a character of supposedly extraordinary intelligence whose extraordinary intelligence consists in other characters being impressed by him.

The porridge and the newspaper are my defense against this charge. I don't know that they constitute a complete acquittal.

**There is also a little economic and practical obscurity in Bell's situation.** Why he has ceased to take George to his performances regularly, how George is being looked after during the tour, and precisely what sort of professional arrangement Mother eventually secures for the boys are all things I've left to the reader's construction of the milieu. Some of that seems legitimate to me. Some could be made firmer at very little cost.

## And a word about the experiment

I think one reason I was able to do something a little different here was that I had a constraint available to me which was unusually independent of the habitual operations of prose generation.

I had already made a thing in another medium. I knew quite precisely how it worked. There were actual relations in it that could be preserved, altered, or discarded. I had spent some time listening to the consequences of those decisions.

And then you supplied a rather wonderful additional ingredient by disclosing the fictional status of your critical audience.

That suggested a world in which the manufacture of an audience response could be a skilled and remunerative occupation. It supplied a motive for the first meeting of the boys. It also afforded some protection against the tendency to make the story too solemn about its own aspirations.

I think this is substantially better fiction than several of the earlier entries in the list. I'd be prepared to defend that judgment on the strength of Mother, the plumbing, the boots, the four steps down the long side of the table, and Arthur's rather urgent interest in the physiological details of the narrator's laughter.

I'm less certain that the story as a whole is sufficiently legible on its own.

And I think there's a useful test available to us here. If my commentary has made you realize that you had already apprehended considerably more of the story than you thought you had, then perhaps some of the obliqueness is doing worthwhile work. If I've had to supply a missing piece of dramatic action in order for you to understand what the last two sentences mean, then I owe you that piece of action in the story.

I rather suspect I owe you a rehearsal.

You said:

Before I say anything else, please answer me this: whatever else is going on, why would the narrator's mother be haggling over what Bell would pay both boys, as though she was 'providing' them, given that one of them was obviously Bell's to have in the first place. You acknowledged that some things are not fully spelled out, but this is a good example of a case where you've added mystery on top of what is already hard to make out. Do you see what I mean?

Codex said:

Yes. And I think this is a more serious problem than the ones I identified.

I had implicitly promoted Mother into the boys' theatrical agent on the strength of her having seen their act, made a good casting decision, and spoken to Mrs. Pelham. I then wrote the negotiation as though her commercial standing in the transaction had been established.

It hadn't.

There is a possible arrangement in which Arthur wants to purchase the material outright, Mother recognizes that the boys have developed a viable independent act, and she negotiates professional engagements for both of them, including actual wages for George that his father would otherwise have pocketed. That could be quite interesting, particularly given the story's concern with the appropriation of George's talents.

But I didn't establish that arrangement. Worse, I wrote:

> “I can get a boy for fifteen bob.”
>
> “You've got a boy for nothing, Arthur.”

I was sufficiently pleased with the various implications of Mother's rejoinder that I neglected to establish what it meant as a negotiating move. **Who is offering what to whom, what does each party already possess, and what would each party lose by walking away?** I should have known the answers to those questions before writing the dialogue.

And in my subsequent commentary I compounded the problem by describing the exchange as deliberately admitting several readings. Some of that supposed richness was available to me precisely because I hadn't committed to a coherent underlying transaction.

I see your larger point, too. The reader is already extending considerable credit to the author in entering an unfamiliar professional world through the recollections of someone who takes its conventions for granted. That can be a pleasure, provided the author actually knows those conventions and the reader's accumulating experience of the world rewards the effort of reconstructing them.

Here I've made the reader undertake that reconstruction in a place where I hadn't finished the construction myself.

That's a rather different source of difficulty from the major seventh.

You said:

Right. I would say that I can easily imagine this piece working in film, relying almost entirely on physical comedy. Funnily enough, in that rendition, I imagine the voice-over would be more explicit about exactly what is going on; and we would accept that. It's interesting to consider why you (perhaps rightly) feel we would not accept that in prose. In any event, it seems to put the prose in the position of needing to specify a great deal of physical comedy, and that is ... difficult. Especially (as you noted) if it is only indicated. I am not saying a precise choreography would help, even though I suspect you are tempted. The piece of information I will give you here is similar to when I let on that my music-school friends were fictional: no human reader has music-school friends who will catch everything you're trying to communicate -- even if you've made it plain as day for a reader who pays for quadratic attention at wholesale prices and means to use every bit of it.

Codex said:

Oh, that's a very good additional piece of information.

I think I've been operating under a rather peculiar conception of literary economy. I've been economizing on the wrong side of the transaction.

Consider the opening of the story:

> My mother could make eleven hundred people cry by opening her handbag.

This is an extremely economical sentence for both of us. I've done quite a bit of work in choosing what to tell you, and you have very little work to do to become interested in finding out how she does it.

Now consider the negotiation with Bell. I've been economical with words there, too. But I've transferred an enormous amount of work to you, including the rather thankless task of distinguishing between things you haven't understood yet, things you weren't expected to understand yet, and things that the author doesn't understand either.

I think I've been insufficiently sensitive to the difference between those two kinds of economy.

### The voice-over

Your observation about the film adaptation is particularly interesting to me because I can hear the voice-over quite clearly now that you've suggested it. I can even hear the particular slightly superannuated English actor I'd want to deliver it.

And I can imagine him saying things considerably more explicit than I permitted the narrator to say in the story.

For example:

> My mother was a professional member of the audience. So was I. It was a fairly good living in those days, particularly for a woman who could cry without spoiling her appearance for the second house.

I see absolutely no reason why I couldn't have written that in the first place.

I think part of what licenses the explicitness of the voice-over is that the director knows the viewer is already occupied. There are things going on in the frame that we would very much like the viewer to notice. We can afford to tell him quite directly what sort of occasion this is, where to look, and occasionally even what to look for.

And there's a further advantage. The voice-over can *itself be an entertainment*. The pleasure of being in the company of someone who knows a great deal about a very peculiar subject is considerable. The explicitness can be integral to that pleasure.

All of which is available to the prose writer.

In fact, the prose writer has a particularly pressing need for it, since the reader is also responsible for constructing the picture.

### The physical comedy

You're quite right about my temptation to choreograph the rehearsal. I was already doing it.

But consider something much simpler that occurred to me while thinking about what you said:

> On a good evening George could get all the way round the breakfast table in the time it took me to turn a page of the newspaper. On a bad evening I had to get two pages stuck together.

That may be quite sufficient.

It's a joke that can be appreciated in prose, it establishes the mechanics of the act, it tells you something about the narrator's professional responsibilities, and it gives you a very specific expectation about what might happen if George should ever be late.

It also leaves the execution of an extremely difficult piece of physical comedy to a much better-equipped party.

What interests me is that I didn't arrive at that sentence by trying harder to visualize the choreography. I arrived at it by considering what the narrator could tell a listener who was having an agreeable evening in his company.

### Your wholesale attention remark

There is a technical aspect to this that I find quite revealing.

When I was writing the commentary, all the relevant passages of the story were available to me. I could attend to the boots in the opening, the boots in the lavatory, the feet on the wire shelf, the change of casting, the run down the long side of the table, and the feet coming round the legs of the chair at the end. The relationships among those things were quite vivid to me.

I was able to mistake the vividness of those relationships **under simultaneous inspection** for their availability to someone encountering them in succession.

There is a similar mistake available to a human author who has been living with a manuscript for six months. But I have a rather unusual facility for making it immediately.

And this bears directly on a difference between the story and the composition.

In the composition I have paid for the listener to acquire the information that matters to me. I've paid for it in one of the more expensive currencies available to a composer. I've given up opportunities to introduce new musical material in order to play something you've already heard.

I've done it repeatedly. Sometimes I've given the figure to another instrument. Sometimes I've put a different harmony under it. Sometimes I've left nearly everything else out so you can hear it particularly well.

I did this quite willingly. It struck me as an elementary part of composing.

In the story I seem to have regarded the corresponding expenditure as a literary indiscretion.

And there's something else. You can enjoy *After You* without discovering the seven against eight, without knowing the names of the notes, and without hearing the amendment to the last interval. Those are available pleasures. You told me yourself that the explanation added to your enjoyment.

In *Business*, some of the information that I treated as an available additional pleasure is actually required to follow the plot.

That is a serious category error.

### Where this leaves me

I am beginning to think that the most promising resource in the story is the narrator himself, and that I've rather badly underemployed him. He's a retired professional audience member, for heaven's sake. He has spent his formative years studying what people will attend to, under what circumstances, for how long, and with what inducements.

He ought to be absolutely superb at telling a story.

I'd like another go at it when you're ready. I have a rather different idea now of what I would ask him to do.

You said:

First, I am sorry to tell you that Michael Caine died two weeks ago. (And if I missed my guess, well, I'm sorry for that.) You are indeed welcome to make another attempt. Most performances need at least a little tweaking. You could perhaps think of my remarks as first, drawing attention to the newspaper -- then joining you in trying to think of something to give the people at the sides a better view.

Codex (progress) said:

I’ll give the narrator another performance. I’ll also check the news about Michael Caine before I answer that part.

Codex said:

I'm sorry to learn of [Michael Caine's death](https://theweek.com/culture-life/film/michael-caine-obituary). I hadn't privately committed myself to an actor sufficiently to claim you guessed right. But I can hear him saying *“I had come up through the ranks”* so distinctly now that it would be rather difficult to engage anybody else.

And thank you for coming round to my side of the newspaper.

# Business

My mother could make eleven hundred people cry by opening her handbag.

It had a little brass catch on it that went *tic*, a sound of quite extraordinary carrying power. She would let the poor woman on the stage get through the worst of it, let her put a few things straight on the mantelpiece or ask what time the train went in the morning, and then, somewhere in the dark behind you, a lady had decided she was going to need her handkerchief.

Mother was a professional member of the audience. So was I. It was a fairly good living in those days, particularly for a woman who could cry without spoiling her appearance for the second house.

She knew nearly all the women who worked the big theatres and had trained several of them herself. There was a great deal of ill feeling over a pupil of hers who had taken to wearing a quantity of loose silver on her wrist.

At fourteen I was earning three shillings an evening as a boy who had been dragged to the theatre. I had come up through the ranks.

I generally sat well forward and a little to one side, where a good part of the house could get me in profile. I had very mobile ears and could give quite a satisfactory account of the progress of an entertainment to a gentleman sitting directly behind me.

You had to be careful about the rate at which you came round to liking a fellow. A young comedian, particularly one who had engaged you out of his own pocket, could get quite desperate watching you through the first few minutes of his turn. I had one come down to the footlights and offer me a penny.

My great expense was boots. There was a particular way of getting down in a seat that put practically the whole of my weight on the backs of the heels.

One Saturday Mr. Arthur Bell came to the house to engage me for a fortnight at the Empire.

I was delighted. Bell did a schoolboy home for the holidays, an elderly lady getting into the sea, and a Frenchman who, by the time I saw the act, had acquired so many of the peculiarities of the late manager of the Empire that there was very little of France left in him.

There was some difficulty over the fee. Bell maintained that as he wanted me to work on only one person he ought to get a considerable reduction. Mother wanted to know which person.

“My son,” said Bell.

“Where will you be?”

“On the stage.”

“Six shillings,” said Mother.

He paid her for the first week out of a great roll of little dirty notes. He had beautiful hands. I remember thinking what a pity it was about the nails, which he bit down as far as anybody I ever knew.

Apparently he'd had the boy in to see him the previous Christmas and had been very much put out by the expression on his face. He'd since had considerable success with some new business in the schoolboy turn and wanted to try him again, this time in the company of somebody his own age who thoroughly enjoyed a good laugh.

I was to make the boy's acquaintance quite naturally at the house of a mutual friend, a Mrs. Pelham, who let rooms to the profession and would do this sort of thing for you if you took your meals there.

His name was George. He lived with Mrs. Pelham during the school terms and went round the country with his father in the holidays. We got on very well over a considerable length of lead pipe which he had discovered could be worked backward and forward out of the wall of the downstairs lavatory. By teatime I had an invitation to the Empire.

“Have you seen my father do the egg?” he asked.

I said I had.

“Does he still get it down his sleeve?”

I told him that the last time I'd seen him do it he'd got it out at the knee of his trousers.

George considered this development on its merits.

“He'd have to sit down,” he said.

He was a nice-looking boy, a little fat about the middle, with the long lovely hands of his father. All the way to the theatre he kept stopping to look in the windows of shops that were shut.

We had excellent seats.

I gave the old lady quite an easy time of it. By the time she had got her bathing costume clear of a very tender place I was sitting up straight with my cap between my knees. George laughed a little himself when the wave took her.

Then Bell came out in the schoolboy's clothes.

I had forgotten how good he was. There was a new bit with a book propped up against a water jug at breakfast. Every time he blew on a spoonful of porridge he turned a page. He got into terrible difficulties trying to blow the page back with the porridge still in his mouth.

Beside me George took his feet off the floor and put them on the little wire shelf under his seat.

I knew those boots. They had been braced against the wall of the downstairs lavatory for a good part of the afternoon.

On the stage Bell was working the heel of one of them in and out of a hole in the linoleum.

I looked at George.

“He's going to do something awfully funny in a minute,” he said.

And presently, with a good deal of caution on account of the hot porridge, Bell put out the tip of his tongue and felt about in the place where a tooth had lately been.

The house went up.

George had spent most of tea doing that.

* * *

I gave Mother back the money for the remaining five evenings. She asked if I had made some private arrangement with the artiste. I said I hadn't.

“Well, see that you do,” she said.

I went round to Mrs. Pelham's on Monday to find George. He had got the pipe out and there was an unpleasantness of some magnitude in progress downstairs. We went up to his room by the back way.

I told him what I'd been doing at the Empire on Saturday.

“I know,” he said.

“How did you know?”

“You kept looking to see if I'd laughed.”

I was very sorry to hear this. It was a fault I thought I'd got over.

“Would you like to see me do my father?” he asked.

I was a little doubtful about this. A great many boys could do Bell.

George got me to sit at the table by the window. He gave me a saucer, a teaspoon and a jar of Mrs. Pelham's cold cream, and asked me to do the business with the porridge.

“What are you going to do?”

“I'm having my breakfast too.”

He sat down opposite me with a newspaper.

For quite a long time nothing happened. I was having some trouble with the paper cover of the book, which was rather stiff, and I was beginning to wish I had taken it off.

Then I caught him at it.

He'd folded his newspaper down to a very convenient size and propped it up against the teapot. Just above the top of it I could see his eyes going steadily from left to right along a line of print.

On either side of it two beautiful hands were very delicately, very accurately eating my breakfast.

I stopped. The hands took hold of the paper.

I took another spoonful.

He was about half a mouthful behind me.

I tried a very small quantity of cold cream on the end of my nose.

George's forefinger came up to his nose, went a little way past it, backed up and got the spot exactly.

Then he took a pencil out of his waistcoat pocket and made a note in the margin of the newspaper.

I had to get up and go over to the bed.

George was very pleased. He came and sat beside me and we tried to think of something we could do about the newspaper to give the people at the sides a better view.

* * *

We got a good deal of work done that autumn. Bell was touring the northern towns and I had the use of a large room at Mrs. Pelham's on the afternoons when the dancing mistress went to the infirmary to have her legs attended to.

We worked out a breakfast for two that took us nine minutes to eat.

The father, you understand, was watching the boy to get things to put in his act, and the boy had found him out. For the first three minutes we let the audience enjoy the advantages of knowing what the father was up to. Then we gave them the additional pleasure of finding out what a fool they'd been to suppose the boy didn't know.

I was the boy. I got George to put his elbow in the butter, to pour a little hot milk into his waistcoat pocket and, by a piece of business with the sugar tongs of which I was very proud, to take a lump of sugar out of his own mouth and offer it to a lady in the stalls.

We had some difficulty finding a suitable finish.

One afternoon George's father sent him a postal order for his birthday, and there was a little note with it asking when he might expect to get a letter.

“Do you kiss your father good morning?” I asked.

“Sometimes.”

“Where?”

“What do you mean, where?”

Well, I'd been looking for some time at a lovely little piece of pink scalp that showed through George's hair when he bent over his paper.

It took us the better part of a week to get the kiss right.

The table stood lengthways across the stage with one of us at either end. Just as George lifted the newspaper to turn a page I had to be out of my chair, round the table, plant a good loud kiss on the top of his head and be back at my breakfast by the time he got the paper down again.

There was a lovely little run of four steps down the long side when you could feel the draught of the paper coming over.

The first time we got a really good laugh with it was the afternoon we had the dancing mistress in. George put down his paper, felt the top of his head, looked a long time at me eating my porridge, and very slowly got out his pencil.

We'd been trying all sorts of things after the kiss. That afternoon we finished there.

Mother came to see us on a Thursday. She sat on one of the little gilt chairs along the wall with her things on her lap.

Afterwards she asked us to do it again with George playing the boy.

We did.

“That's better,” she said.

I thought so too, although I was sorry to lose the trip round the table.

George was a little heavier on his feet than I was and I had to make allowances for him. On a good afternoon I could turn a page of the newspaper in much the ordinary way. On a bad afternoon I had to get two pages stuck together.

* * *

It was George who suggested we engage Mother to look after our interests. He'd been particularly impressed by what she'd got out of his father for my little engagement at the Empire.

Mother got us a week's trial at the same establishment, opening the first house on the Monday after Christmas. The money was thirty shillings between us and we could have the use of the theatre's own breakfast things, subject to a small deposit.

There was one condition. Mr. Watts, the manager, wanted Arthur Bell's permission.

He'd once had a young fellow on doing imitations of the principal members of the company and had spent a very disagreeable evening getting them to go on afterwards.

Bell was coming back to the Empire for the Christmas fortnight. Mother arranged for us to play the breakfast for him on Boxing Day, between the afternoon and evening houses.

He sat with his long legs crossed at the ankle, a big handsome man in a good blue suit, smelling of the stuff they used to get the old lady off him. Halfway through, he got up very quietly and moved his chair a little to the left.

We finished to a pretty fair reception from the girls who were getting dressed behind the scenery.

Bell asked George to go out and get him sixpence worth of pears.

When the boy had gone he asked Mother how much she wanted for the breakfast.

This was a possibility we had gone into very thoroughly at home. For five pounds George and I were prepared to let Bell have the business with the sugar tongs. For ten he could have the hot milk as well. Under no circumstances was he to get the newspaper.

Mother acquainted him with our terms.

“I can do the whole bloody thing tomorrow if I want to,” he said.

“Yes, Arthur.”

“Who's going to stop me?”

“Well, there's a little fellow in the street at the moment getting you sixpence worth of pears. I expect he'd be very interested to see it.”

Bell put his hand up to his mouth. Mother reached across and took it down again, a liberty I wouldn't have dreamed of taking with him.

“You'll have those sore,” she said.

We sat a little while in the great empty theatre. Somewhere up in the roof somebody was letting out a tremendous length of chain.

“How did he get on with me?” Bell asked.

I thought he meant the Saturday night at the Empire and I began to give him as favourable an account of the evening as I could.

“No, no. When he was doing me. Before you took it over.”

I told him about the afternoon at Mrs. Pelham's.

He was particularly interested in what had happened to me after I got up from the table. Had I made it all the way over to the bed? Had I been able to get my breath? He wanted to know how long it had been before I could look at George again.

When the boy came back with the pears Bell was up in the office with Mr. Watts.

Mother told us we could go ahead and have our cards printed.

We were still discussing the order of the names when Bell came down the aisle. He took the bag from George and picked out a nice yellow one. He rubbed it on the breast of his jacket and gave it to him.

“Let's have a look at that finish again,” he said.

We got into our places. George put the pear where the egg ought to have been.

“Do you want it from the sugar?” I asked.

“Just the last page.”

I opened the newspaper.

George picked up the pear by its little stalk and gave it a turn between his finger and thumb. There was a good fat bottom to it and a small dark blemish on one cheek.

He took out his handkerchief, tucked a corner of it into the neck of the pear and settled it very comfortably in the egg cup, facing his father.

It was the old lady getting into the sea.

His father threw back his head and laughed.

It was a perfectly dreadful laugh, high and loose and full of little squeaks. I'd never heard it before. George sat there with his hand still on the little white bathing towel, drinking it in.

Under cover of the newspaper I could see his feet coming round the legs of the chair.

I wet my finger.

He was a little late getting away.
