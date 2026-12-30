# Projector zoom lens f/1.3, 1.83 times zoom, 7 elements

- lens: US4118108A/table-f
- source: US4118108A
- example: Table F, in text.md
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

| position | d4 | d6 | d14 |
|---|---|---|---|
| 1 | 0.124 | 2.219 | 0.4191 |
| 2 | 1.989 | 0.354 | 0.4208 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.314 | 0.096 | 1.689 / 31.2 |  |
| 2 | 2.103 | 0.032 | air |  |
| 3 | 2.103 | 0.225 | 1.501 / 56.4 |  |
| 4 | -40.814 | d4 | air |  |
| 5 | -12.671 | 0.09 | 1.651 / 55.9 |  |
| 6 | 2.348 | d6 | air |  |
| 7 | 1.387 | 0.219 | 1.603 / 60.6 |  |
| 8 | -6.608 | 0.006 | air |  |
| 9 | 0.756 | 0.312 | 1.641 / 60.1 |  |
| 10 | 3.491 | 0.116 | air |  |
| 11 | -4.998 | 0.38 | 1.805 / 25.4 |  |
| 12 | 0.405 | 0.167 | air |  |
| 13 | 0.714 | 0.193 | 1.788 / 47.4 |  |
| 14 | -1.566 | d14 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | Table F |
| f_2 | focal length | position 2 | 1.831 | mm | 0.012 | printed | Table F |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the film gate is not printed. It is the paraxial focus here; it should be the same
  at both ends of the zoom, and is within about 0.015.
- Two decimal points are missing in the print: d_3 = 219 and r_7 = +756 stand for 0.219 and 0.756.
  The front lens of the other tables is split here into an achromatic pair with a thin air space.
- The table was read by an AI from the text of the patent and traced before it was taken.
