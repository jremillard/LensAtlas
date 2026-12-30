# Projector zoom lens f/1.3, 1.83 times zoom, 7 elements

- lens: US4118108A/table-b-prime
- source: US4118108A
- example: Table B', in text.md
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
- Field: image heights up to 0.2155.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d14 |
|---|---|---|---|
| 1 | 0.135 | 2.22 | 0.3024 |
| 2 | 2.001 | 0.354 | 0.3151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.24 | 0.193 | 1.504 / 66.9 |  |
| 2 | 18.049 | d2 | air |  |
| 3 | -12.185 | 0.09 | 1.651 / 55.9 |  |
| 4 | 2.366 | d4 | air |  |
| 5 | 1.388 | 0.219 | 1.603 / 60.6 |  |
| 6 | -6.61 | 0.006 | air |  |
| 7 | 0.762 | 0.312 | 1.641 / 60.1 |  |
| 8 | 3.662 | 0.116 | air |  |
| 9 | -4.999 | 0.38 | 1.805 / 25.4 |  |
| 10 | 0.413 | 0.18 | air |  |
| 11 | 0.724 | 0.193 | 1.788 / 47.4 |  |
| 12 | -1.67 | 0.006 | air |  |
| 13 | 1.094 | 0.148 | 1.603 / 60.6 |  |
| 14 | 0.826 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.992 | mm | 0.012 | printed | Table B' |
| f_2 | focal length | position 2 | 1.813 | mm | 0.012 | printed | Table B' |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the film gate is not printed. It is the paraxial focus here; it should be the same
  at both ends of the zoom, and is within about 0.015.
- The lens of Table B with a further thin negative lens near the film.
- The table was read by an AI from the text of the patent and traced before it was taken.
