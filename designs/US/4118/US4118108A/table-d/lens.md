# Projector zoom lens f/1.3, 1.83 times zoom, 7 elements

- lens: US4118108A/table-d
- source: US4118108A
- example: Table D, in text.md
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
- Field: image heights up to 0.216.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d13 |
|---|---|---|---|
| 1 | 0.136 | 2.226 | 0.4392 |
| 2 | 2.007 | 0.355 | 0.4526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.249 | 0.194 | 1.504 / 66.9 |  |
| 2 | 18.098 | d2 | air |  |
| 3 | -9.679 | 0.09 | 1.652 / 44.9 |  |
| 4 | 2.501 | d4 | air |  |
| 5 | 1.392 | 0.219 | 1.603 / 60.6 |  |
| 6 | -6.628 | 0.006 | air |  |
| 7 | 0.775 | 0.313 | 1.641 / 60.1 |  |
| 8 | 3.993 | 0.116 | air |  |
| 9 | -3.249 | 0.316 | 1.805 / 25.4 |  |
| 10 | -0.522 | 0.064 | 1.762 / 26.5 |  |
| 11 | 0.411 | 0.181 | air |  |
| 12 | 0.685 | 0.194 | 1.788 / 47.4 |  |
| 13 | -2.267 | d13 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.012 | printed | Table D |
| f_2 | focal length | position 2 | 1.826 | mm | 0.012 | printed | Table D |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.
- The distance to the film gate is not printed. It is the paraxial focus here; it should be the same
  at both ends of the zoom, and is within about 0.015.
- The table was read by an AI from the text of the patent and traced before it was taken.
