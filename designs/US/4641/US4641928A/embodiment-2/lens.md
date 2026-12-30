# Zoom lens, 14 elements, 102 to 294.784 mm, f/5.6

- lens: US4641928A/embodiment-2
- source: US4641928A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 102 to 294.784
- f_number: 5.6
- half_field_deg: 12.2 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kokagu K. K. from the patent "Four-group telephoto zoom lens". It has 14
elements with spherical surfaces only. The focal length is 102 to 294.784 mm at f/5.6, with a half
field of 12.2 to 4.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 102 | 5.6 | 12.2 | 1.211 | 37.463 | 23.112 | 67.041979 |
| 2 | 294.784 | 5.6 | 4.1 | 53.511 | 1.061 | 7.214 | 67.043524 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.101 | 2 | 1.71736 / 29.48 | element 1 |
| 2 | 90.1 | 7.5 | 1.48749 / 70.24 | element 2 |
| 3 | -279.981 | 0.2 | air |  |
| 4 | 83.989 | 6.5 | 1.48749 / 70.24 | element 3 |
| 5 | 3244.26 | d5 | air |  |
| 6 | -543.38 | 3 | 1.80518 / 25.36 | element 4 |
| 7 | -59.953 | 1 | 1.717 / 48.12 | element 5 |
| 8 | 56.327 | 4.5 | air |  |
| 9 | -58.963 | 1 | 1.713 / 53.97 | element 6 |
| 10 | 66.292 | 2.7 | 1.80518 / 25.36 | element 7 |
| 11 | 643.454 | d11 | air |  |
| 12 | 108.117 | 6 | 1.51835 / 60.34 | element 8 |
| 13 | -36.4 | 1 | 1.71736 / 29.48 | element 9 |
| 14 | -68.495 | d14 | air |  |
| 15 | 59.608 | 4.5 | 1.50137 / 56.46 | element 10 |
| 16 | -89.577 | 7.5 | air |  |
| 17 | -65.081 | 1.5 | 1.71736 / 29.48 | element 11 |
| 18 | -3218 | 0.2 | air |  |
| 19 | 26.949 | 4.9 | 1.5168 / 64.12 | element 12 |
| 20 | 31.637 | 49 | air |  |
| 21 | -20.2 | 1.5 | 1.713 / 53.97 | element 13 |
| 22 | -46.508 | 0.2 | air |  |
| 23 | 184.131 | 3.5 | 1.57501 / 41.55 | element 14 |
| 24 | -49.324 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 67.047 | mm | 0.268 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 294.784 | mm | 1.18 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.047 | mm | 0.268 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 19 is printed as 29.949 and taken as 26.949. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
