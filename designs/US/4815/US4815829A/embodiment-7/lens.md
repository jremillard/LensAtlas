# Zoom lens, 12 elements, 72.36 to 192.74 mm, f/3.86 to 4.77

- lens: US4815829A/embodiment-7
- source: US4815829A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.36 to 192.74
- f_number: 3.86 to 4.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.36 to 192.74 mm at f/3.86 to 4.77. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 72.36 | 3.86 | not given | 1.68 | 26.13 | 45.936367 |
| 2 | 118.03 | not given | not given | 30.39 | 15.79 | 48.900793 |
| 3 | 192.74 | 4.77 | not given | 42.12 | 2.47 | 63.356362 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.055 | 2.75 | 1.7618 / 27.11 | element 1 |
| 2 | 47.14 | 11.21 | 1.6223 / 53.2 | element 2 |
| 3 | -363.21 | d3 | air |  |
| 4 | -148.302 | 1.95 | 1.7725 / 49.66 | element 3 |
| 5 | 123.355 | 2.75 | air |  |
| 6 | -65.846 | 1.72 | 1.7432 / 49.31 | element 4 |
| 7 | 107.711 | 1.61 | air |  |
| 8 | 57.916 | 4.88 | 1.80518 / 25.43 | element 5 |
| 9 | -92.956 | 1.88 | 1.7725 / 49.66 | element 6 |
| 10 | 69.016 | d10 | air |  |
| 11 | 101.531 | 4.62 | 1.6968 / 55.52 | element 7 |
| 12 | -108.921 | 0.1 | air |  |
| 13 | 61.034 | 4.49 | 1.55232 / 63.75 | element 8 |
| 14 | 404.848 | 0.1 | air |  |
| 15 | 34.416 | 6.36 | 1.48749 / 70.2 | element 9 |
| 16 | -133.036 | 2.2 | 1.80518 / 25.43 | element 10 |
| 17 | 54.696 | 28.45 | air |  |
| 18 | 59.917 | 6.15 | 1.60717 / 40.26 | element 11 |
| 19 | -51.699 | 5.46 | air |  |
| 20 | -29.842 | 1.7 | 1.7725 / 49.66 | element 12 |
| 21 | 1020.391 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.36 | mm | 0.289 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 118.03 | mm | 0.472 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 192.74 | mm | 0.771 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 11.
