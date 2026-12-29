# Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5

- lens: US4836662A/embodiment-7
- source: US4836662A
- example: Embodiment 7, in text.md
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
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d19 |
|---|---|---|---|---|---|---|
| 1 | 72.45 | 3.5 | not given | 1.501 | 25.912 | 49.089654 |
| 2 | 118.14 | not given | not given | 14.969 | 12.445 | 67.434151 |
| 3 | 193 | 4.5 | not given | 26.416 | 0.998 | 92.522427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.03 | 2.3 | 1.80518 / 25.43 | element 1 |
| 2 | 49.206 | 9 | 1.62374 / 47.1 | element 2 |
| 3 | -217.81 | d3 | air |  |
| 4 | -785.453 | 5.01 | 1.7618 / 27.11 | element 3 |
| 5 | -34.617 | 1.5 | 1.6516 / 58.52 | element 4 |
| 6 | 63.1 | 5.57 | air |  |
| 7 | -37.019 | 1.28 | 1.744 / 44.73 | element 5 |
| 8 | -240.28 | d8 | air |  |
| 9 | 211.096 | 7.05 | 1.65844 / 50.86 | element 6 |
| 10 | -29.039 | 1.5 | 1.78472 / 25.71 | element 7 |
| 11 | -70.499 | 0.1 | air |  |
| 12 | 35.714 | 6.5 | 1.51741 / 52.41 | element 8 |
| 13 | -434.751 | 1.2 | air |  |
| 14 | -164.868 | 2 | 1.80518 / 25.43 | element 9 |
| 15 | 901.042 | 30.44 | air |  |
| 16 | 80.736 | 2.91 | 1.7495 / 35.27 | element 10 |
| 17 | -115.426 | 7.4 | air |  |
| 18 | -30.425 | 1.18 | 1.744 / 44.73 | element 11 |
| 19 | -135.183 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 118.14 | mm | 0.473 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is fixed in the third lens group, which begins with surface 9.
