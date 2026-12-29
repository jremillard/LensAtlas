# Zoom lens, 12 elements, 72.45 to 192 mm, f/3.76 to 4.77

- lens: US4815829A/embodiment-9
- source: US4815829A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.45 to 192
- f_number: 3.76 to 4.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.45 to 192 mm at f/3.76 to 4.77. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 72.45 | 3.76 | not given | 1.86 | 18.52 | 44.558303 |
| 2 | 118.25 | not given | not given | 25.26 | 10.42 | 54.779356 |
| 3 | 192 | 4.77 | not given | 37.66 | 1.93 | 74.144787 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.573 | 2.8 | 1.76182 / 26.55 | element 1 |
| 2 | 46.113 | 11.5 | 1.62012 / 49.66 | element 2 |
| 3 | -264.521 | d3 | air |  |
| 4 | -180.985 | 1.95 | 1.804 / 46.57 | element 3 |
| 5 | 98.545 | 3.44 | air |  |
| 6 | -57.704 | 1.7 | 1.713 / 53.84 | element 4 |
| 7 | 52.984 | 1.443 | air |  |
| 8 | 51.427 | 5 | 1.80518 / 25.43 | element 5 |
| 9 | -92.833 | 1.35 | air |  |
| 10 | -74.014 | 2 | 1.7725 / 49.66 | element 6 |
| 11 | 141.342 | d11 | air |  |
| 12 | 167.159 | 4 | 1.72916 / 54.68 | element 7 |
| 13 | -77.137 | 0.1 | air |  |
| 14 | 50.945 | 7.6 | 1.52542 / 64.55 | element 8 |
| 15 | -55.047 | 1.9 | 1.7847 / 26.22 | element 9 |
| 16 | 144.787 | 0.3 | air |  |
| 17 | 38.188 | 5.2 | 1.51821 / 65.04 | element 10 |
| 18 | 196.731 | 29.41 | air |  |
| 19 | 73.671 | 7 | 1.5927 / 35.29 | element 11 |
| 20 | -134.754 | 5.09 | air |  |
| 21 | -25.945 | 1.7 | 1.7725 / 49.66 | element 12 |
| 22 | -78.115 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.45 | mm | 0.29 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 118.25 | mm | 0.473 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 12.
- The numbers are those of claim 15, which repeats Embodiment 9.
