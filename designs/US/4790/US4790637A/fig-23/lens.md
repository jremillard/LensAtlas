# Mangin mirror of two glasses, f/2, corrected for four or five colors

- lens: US4790637A/fig-23
- source: US4790637A
- example: FIG. 23, in text.md
- type: telescope, mirrors and lenses
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.0
- wavelength_um: 0.5461
- reading: AI

## Description

One of the lenses of a Lockheed patent about the choice of glasses. With the right pair of glasses
the same focus is reached at three, four or five wavelengths instead of two. A Mangin mirror: the
light goes through two lenses, is reflected at the silvered back of the second one and goes back
through both, so they have a row for each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -0.753 | 0.042 | 1.48746 / 81.4 | Corning-France 486817 |
| 2 | sphere | -7.4 | 0.066 | 1.7 / 55.18 | Corning-France 697554 |
| 3 | sphere | -1.536 | -0.066 | mirror | mirror |
| 4 | sphere | -7.4 | -0.042 | 1.48746 / 81.4 | Corning-France 486817 |
| 5 | sphere | -0.753 | -0.9341145 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | text about FIG. 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has all lengths as fractions of the focal length, with three decimals. So the lens here
  has the focal length 1. Multiply everything by the wanted focal length.
- The remarks have the names of the glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
