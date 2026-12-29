# Zoom lens, 12 elements, 72.45 to 193 mm, f/3.5 to 4.5

- lens: US4836662A/embodiment-6
- source: US4836662A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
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

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.45 to 193 mm at f/3.5 to 4.5. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d21 |
|---|---|---|---|---|---|---|
| 1 | 72.45 | 3.5 | not given | 1.539 | 33.258 | 37.242082 |
| 2 | 118.14 | not given | not given | 16.115 | 18.682 | 51.643262 |
| 3 | 193 | 4.5 | not given | 29.697 | 5.1 | 68.299126 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.619 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 44.971 | 9 | 1.62374 / 47.1 | element 2 |
| 3 | -328.662 | d3 | air |  |
| 4 | 212.498 | 5.01 | 1.7552 / 27.51 | element 3 |
| 5 | -35.776 | 1.5 | 1.66672 / 48.32 | element 4 |
| 6 | 51.473 | 5.44 | air |  |
| 7 | -40.46 | 1.3 | 1.7725 / 49.66 | element 5 |
| 8 | -586.527 | d8 | air |  |
| 9 | 108.182 | 8 | 1.67003 / 47.25 | element 6 |
| 10 | -27.48 | 1.5 | 1.7847 / 26.22 | element 7 |
| 11 | -94.106 | 0.1 | air |  |
| 12 | 33.462 | 6.51 | 1.51633 / 64.15 | element 8 |
| 13 | -154.544 | 1.44 | air |  |
| 14 | -139.853 | 1.96 | 1.7725 / 49.66 | element 9 |
| 15 | 477.511 | 31.53 | air |  |
| 16 | 242.882 | 2.82 | 1.69895 / 30.12 | element 10 |
| 17 | -129.338 | 6.27 | air |  |
| 18 | -22.322 | 1.2 | 1.7725 / 49.66 | element 11 |
| 19 | -88.565 | 0.1 | air |  |
| 20 | 104.48 | 4.07 | 1.7495 / 35.27 | element 12 |
| 21 | -417.921 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 118.14 | mm | 0.473 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed in the third lens group, which begins with surface 9.
