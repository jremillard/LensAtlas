# Zoom lens, 12 elements, 72.36 to 192.74 mm, f/3.63 to 4.76

- lens: US4815829A/embodiment-1
- source: US4815829A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.36 to 192.74
- f_number: 3.63 to 4.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.36 to 192.74 mm at f/3.63 to 4.76. The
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
| 1 | 72.36 | 3.63 | not given | 1.66 | 24.91 | 44.466107 |
| 2 | 118.034 | not given | not given | 29.11 | 14.47 | 48.753551 |
| 3 | 192.74 | 4.76 | not given | 41.74 | 1.5 | 62.501053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.878 | 2.75 | 1.7618 / 27.11 | element 1 |
| 2 | 44.922 | 11.21 | 1.61484 / 51.71 | element 2 |
| 3 | -323.79 | d3 | air |  |
| 4 | -221.601 | 1.95 | 1.79952 / 42.24 | element 3 |
| 5 | 103.684 | 3.44 | air |  |
| 6 | -64.073 | 1.72 | 1.713 / 53.84 | element 4 |
| 7 | 53.652 | 1.45 | air |  |
| 8 | 51.509 | 4.88 | 1.80518 / 25.43 | element 5 |
| 9 | -114.788 | 1.88 | 1.7725 / 49.66 | element 6 |
| 10 | 110.017 | d10 | air |  |
| 11 | 184.354 | 4 | 1.713 / 53.84 | element 7 |
| 12 | -94.813 | 0.1 | air |  |
| 13 | 50.139 | 7.5 | 1.51633 / 64.15 | element 8 |
| 14 | -63.637 | 1.89 | 1.7847 / 26.22 | element 9 |
| 15 | 144.542 | 0.3 | air |  |
| 16 | 37.545 | 5.2 | 1.51633 / 64.15 | element 10 |
| 17 | 145.782 | 29.41 | air |  |
| 18 | 70.856 | 7.01 | 1.60717 / 40.26 | element 11 |
| 19 | -86.213 | 5.09 | air |  |
| 20 | -26.892 | 1.7 | 1.7725 / 49.66 | element 12 |
| 21 | -153.366 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.36 | mm | 0.289 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 118.034 | mm | 0.472 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 192.74 | mm | 0.771 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 11.
