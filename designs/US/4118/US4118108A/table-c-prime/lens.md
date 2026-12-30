# Projector zoom lens f/1.3, 1.83 times zoom, 7 elements

- lens: US4118108A/table-c-prime
- source: US4118108A
- example: Table C', in text.md
- type: zoom projection lens
- elements: 7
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
- Field: image heights up to 0.2115.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d14 |
|---|---|---|---|
| 1 | 0.133 | 2.18 | 0.2833 |
| 2 | 1.967 | 0.348 | 0.2962 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.471 | 0.19 | 1.504 / 66.9 |  |
| 2 | 33.682 | d2 | air |  |
| 3 | -11.967 | 0.088 | 1.651 / 55.9 |  |
| 4 | 2.324 | d4 | air |  |
| 5 | 1.444 | 0.215 | 1.603 / 60.6 |  |
| 6 | -4.425 | 0.006 | air |  |
| 7 | 0.711 | 0.307 | 1.603 / 60.6 |  |
| 8 | 3.563 | 0.114 | air |  |
| 9 | -4.91 | 0.373 | 1.805 / 25.4 |  |
| 10 | 0.394 | 0.19 | air |  |
| 11 | 0.696 | 0.209 | 1.744 / 44.8 |  |
| 12 | -1.444 | 0.006 | air |  |
| 13 | 1.074 | 0.126 | 1.603 / 60.6 |  |
| 14 | 0.92 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.974 | mm | 0.012 | printed | Table C' |
| f_2 | focal length | position 2 | 1.779 | mm | 0.012 | printed | Table C' |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the film gate is not printed. It is the paraxial focus here; it should be the same
  at both ends of the zoom, and is within about 0.015.
- The lens of Table C with a further thin negative lens near the film.
- The table was read by an AI from the text of the patent and traced before it was taken.
