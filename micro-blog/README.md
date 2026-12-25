# Microblog

Welcome to Microblog on Exercism's Python Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Instructions

You have identified a gap in the social media market for very very short posts.
Now that Twitter allows 280 character posts, people wanting quick social media updates aren't being served.
You decide to create your own social media network.

To make your product noteworthy, you make it extreme and only allow posts of 5 or less characters.
Any posts of more than 5 characters should be truncated to 5.

To allow your users to express themselves fully, you allow Emoji and other Unicode.

The task is to truncate input strings to 5 characters.

## Text Encodings

Text stored digitally has to be converted to a series of bytes.
There are 3 ways to map characters to bytes in common use.

- **ASCII** can encode English language characters.
  All characters are precisely 1 byte long.
- **UTF-8** is a Unicode text encoding.
  Characters take between 1 and 4 bytes.
- **UTF-16** is a Unicode text encoding.
  Characters are either 2 or 4 bytes long.

UTF-8 and UTF-16 are both Unicode encodings which means they're capable of representing a massive range of characters including:

- Text in most of the world's languages and scripts
- Historic text
- Emoji

UTF-8 and UTF-16 are both variable length encodings, which means that different characters take up different amounts of space.

Consider the letter 'a' and the emoji '😛'.
In UTF-16 the letter takes 2 bytes but the emoji takes 4 bytes.

The trick to this exercise is to use APIs designed around Unicode characters (codepoints) instead of Unicode codeunits.


## How this Exercise is Implemented in Python

Microblog asks you to truncate input strings to 5 characters.
But there is a [difference between what human readers _interpret_ as 5 characters, and what computers interpret as the elements of a string][how-unicode-actually-works].
In this version, we ask that you truncate the input string into 5 **_user perceived_** characters, and trim any trailing whitespace.
However, spaces _between words_ should count toward the character limit, and whether whitespace is considered "trailing" depends on how it is displayed (i.e., it differs based on whether the language is left-to-right or right-to-left).


This exercise uses features introduced in [`Python 3.15.2`][whats-new-in-3.15.2].
In particular, changes to the [unicodedata module][unicodedata] and the Unicode database included with core Python.
For additional information, see:

- [Short Introduction to Unicode and UTF-8][short-intro-to-unicode-utf8]
- [Unicode Facts You Should Know][unicode-facts]
- [Unicode How-To from the Python Docs][how-to-unicode]
- [Unicode 17 (_version used in Python 3.15.2_)][unicode-17]
- [Unicode DB][unicode-db]


While it is _possible_ to solve this in earlier versions of Python, it is very  difficult to do so without a third party library.

Should you want to take on the challenge of manual parsing without using 3rd-party libraries or Python `3.15.2`, the following resources might be helpful:

- [Unicode Text Segmentation][unicode-text-segmentation]
- [Let's Stop Ascribing Meaning to Code Points][no-meaning-codepoints]
- [Breaking Our Latin-1 Assumptions][assuming-latin-1]
- [The Dark Corners of Unicode][unicode-dark]
- [String Length Differs Between Programming Languages][unicode-string-length]
- [Unicode Characters, Code Points, and Graphemes in Regular Expressions][regex-unicode]
- [Unicode Boundaries in Regex][unicode-boundaries-in-regex]
- [Grapheme Clusters and Terminal Emulators][graphemes-and-terminals]


[assuming-latin-1]: https://manishearth.github.io/blog/2017/01/15/breaking-our-latin-1-assumptions/
[graphemes-and-terminals]: https://mitchellh.com/writing/grapheme-clusters-in-terminals
[how-to-unicode]: https://docs.python.org/3/howto/unicode.html#unicode-howto
[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[no-meaning-codepoints]: https://manishearth.github.io/blog/2017/01/14/stop-ascribing-meaning-to-unicode-code-points/
[regex-unicode]: https://www.regular-expressions.info/unicodechars.html
[short-intro-to-unicode-utf8]: https://adamadam.blog/2025/03/28/short-introduction-to-unicode-and-utf-8/
[unicode-17]: https://www.unicode.org/versions/Unicode17.0.0/
[unicode-boundaries-in-regex]: https://www.regular-expressions.info/unicodeboundaries.html
[unicode-dark]: https://eev.ee/blog/2015/09/12/dark-corners-of-unicode/
[unicode-db]: https://www.unicode.org/Public/17.0.0/ucd/
[unicode-facts]: https://adamadam.blog/2025/04/22/unicode-facts-you-should-know/
[unicode-string-length]: https://adamadam.blog/2025/04/23/string-length-differs-between-programming-languages/
[unicode-text-segmentation]: https://www.unicode.org/reports/tr29/
[unicodedata]: https://docs.python.org/3/library/unicodedata.html
[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html

## Source

### Created by

- @bethanyg

### Contributed to by

- @yrahcaz7