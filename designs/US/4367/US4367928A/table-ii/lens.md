# Afocal attachment, 4 elements, -4507.6 mm

- lens: US4367928A/table-ii
- source: US4367928A
- example: TABLE II in text.md
- type: afocal attachment
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An afocal attachment by Vivitar Corporation from the patent "Wide angle lens attachment". It has 4
elements with spherical surfaces only. It is afocal: parallel light leaves it parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. It is that of the lens behind the attachment.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.988 | 3 | 1.834 / 37.34 | element 1 |
| 2 | 25.385 | 8.24 | air |  |
| 3 | 114.235 | 5.22 | 1.8052 / 25.46 | element 2 |
| 4 | -100.634 | 2.5 | 1.72 / 50.34 | element 3 |
| 5 | 41.799 | 0.25 | air |  |
| 6 | 28.675 | 9.55 | 1.6385 / 55.46 | element 4 |
| 7 | -105.179 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg2 | focal length of the doublet, surfaces 3 to 5 |  | -113.64 | mm | 0.68 | printed | TABLE VII in text.md |
| fg3 | focal length of the last element, surfaces 6 and 7 |  | 36.27 | mm | 0.22 | printed | TABLE VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is afocal: it stands in front of another lens and widens its field. The angular
  magnification is about 0.7645 by the table; the text says less than 1 and greater than 0.65.
- The lens behind it follows after about 1 mm. The text means the prime lens of table V or one like
  it.
- Table VII prints the powers K_2 and K_3 of the last two parts; their reciprocals are the focal
  lengths given here.
- The table was read by an AI from the text of the patent and traced before it was taken.
