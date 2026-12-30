# Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5

- lens: US4836662A/embodiment-2
- source: US4836662A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.45 to 193
- f_number: 3.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 72.45 to 193 mm at f/3.5 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 72.45 | 3.5 | not given | 1.514 | 25.114 | 53.083571 |
| 2 | 118.14 | not given | not given | 22.25 | 13.606 | 64.587069 |
| 3 | 193 | 4.5 | not given | 38.809 | 1.2 | 76.986396 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.453 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 46.644 | 10 | 1.66892 / 44.98 | element 2 |
| 3 | -302.593 | d3 | air |  |
| 4 | -143.955 | 5.01 | 1.80518 / 25.43 | element 3 |
| 5 | -35.535 | 1.45 | 1.6516 / 58.52 | element 4 |
| 6 | 83.96 | 5.1 | air |  |
| 7 | -45.391 | 1.03 | 1.6968 / 55.52 | element 5 |
| 8 | 355.038 | d8 | air |  |
| 9 | 143.478 | 7.05 | 1.66892 / 44.98 | element 6 |
| 10 | -26.171 | 1.01 | 1.80518 / 25.43 | element 7 |
| 11 | -81.941 | 0.5 | air |  |
| 12 | 35.182 | 6.22 | 1.51633 / 64.15 | element 8 |
| 13 | -1674.665 | 5.04 | air |  |
| 14 | -384.037 | 1.35 | 1.80518 / 25.43 | element 9 |
| 15 | 1056.083 | 23.64 | air |  |
| 16 | 129.285 | 3.03 | 1.7495 / 35.27 | element 10 |
| 17 | -97.985 | 6.56 | air |  |
| 18 | -26.752 | 1.06 | 1.7725 / 49.66 | element 11 |
| 19 | -63.835 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 118.14 | mm | 0.473 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 17 is printed as 97.985 and taken as -97.985. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Stop: it moves with the third lens group. The text does not print where it is.
