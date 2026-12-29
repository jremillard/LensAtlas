# Projection zoom lens 1.9x for film, front lens group can be shifted (8 lenses)

- lens: US4183636A/table-1
- source: US4183636A
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a film projector, by Karl Vockenhuber and Raimund Hauser. The light runs from the
screen to the film in the table. The front group can be moved sideways to shift the picture on the
screen without moving the projector. The lengths are in units of the shortest focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 0.22.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d9 |
|---|---|---|---|
| 1 | 1 | 0.08 | 2.425 |
| 2 | 1.357 | 1.021 | 1.484 |
| 3 | 1.869 | 1.962 | 0.543 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.114 | 0.1 | 1.805 / 25.4 |  |
| 2 | 2.687 | 0.02 | air |  |
| 3 | 2.7 | 0.399 | 1.691 / 54.7 |  |
| 4 | -68.78 | 0.086 | air |  |
| 5 | infinity | d5 | air | diaphragm |
| 6 | -5.02 | 0.066 | 1.522 / 59.5 |  |
| 7 | 1.237 | 0.02 | air |  |
| 8 | 1.249 | 0.14 | 1.722 / 29.3 |  |
| 9 | 1.801 | d9 | air |  |
| 10 | 1.434 | 0.239 | 1.603 / 60.6 |  |
| 11 | -5.991 | 0.007 | air |  |
| 12 | 0.788 | 0.322 | 1.641 / 60.1 |  |
| 13 | 3.784 | 0.126 | air |  |
| 14 | -4.646 | 0.386 | 1.805 / 25.4 |  |
| 15 | 0.422 | 0.193 | air |  |
| 16 | 0.714 | 0.199 | 1.784 / 43.9 |  |
| 17 | -1.768 | 0.4345537 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 1 |  | 0.004 | printed | Table I in text.md |
| f_2 | focal length, position 2 |  | 1.357 |  | 0.00543 | printed | Table I in text.md |
| f_3 | focal length, position 3 |  | 1.869 |  | 0.00748 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is half the diagonal of the printed film format of 0.352 x 0.263.
- The diaphragm is a little larger than the lenses behind it. It cuts off side light when the front
  group is shifted.
- The table was read by an AI from the text of the patent and traced before it was taken.
