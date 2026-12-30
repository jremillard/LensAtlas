# Projector zoom lens f/1.3, 1.82 times zoom, 6 elements

- lens: US4118108A/table-a
- source: US4118108A
- example: Table A, in text.md
- type: zoom projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A small and bright zoom lens for a film projector, with only one lens that moves. The first positive
lens and the group at the back stand still. The patent belongs to Karl Vockenhuber and Raimund
Hauser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.212.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d12 |
|---|---|---|---|
| 1 | 0.133 | 2.182 | 0.3976 |
| 2 | 1.967 | 0.348 | 0.4111 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.366 | 0.19 | 1.504 / 66.9 |  |
| 2 | 25.552 | d2 | air |  |
| 3 | -10.498 | 0.089 | 1.651 / 55.9 |  |
| 4 | 2.393 | d4 | air |  |
| 5 | 1.445 | 0.215 | 1.603 / 60.6 |  |
| 6 | -4.427 | 0.006 | air |  |
| 7 | 0.712 | 0.307 | 1.603 / 60.6 |  |
| 8 | 3.565 | 0.114 | air |  |
| 9 | -5.063 | 0.393 | 1.847 / 23.8 |  |
| 10 | 0.396 | 0.185 | air |  |
| 11 | 0.689 | 0.209 | 1.784 / 43.9 |  |
| 12 | -1.505 | d12 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | Table A |
| f_2 | focal length | position 2 | 1.823 | mm | 0.012 | printed | Table A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the film gate is not printed. It is the paraxial focus here; it should be the same
  at both ends of the zoom, and is within about 0.015.
- r_5 is garbled in the text of the patent office ("30 1.445"). It is +1.445, as the claims have it
  (1.45).
- The table was read by an AI from the text of the patent and traced before it was taken.
