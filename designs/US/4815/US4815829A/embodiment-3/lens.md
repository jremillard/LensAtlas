# Zoom lens, 12 elements, 72.36 to 192.75 mm, f/3.63 to 4.76

- lens: US4815829A/embodiment-3
- source: US4815829A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.36 to 192.75
- f_number: 3.63 to 4.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.36 to 192.75 mm at f/3.63 to 4.76. The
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
| 1 | 72.36 | 3.63 | not given | 1.83 | 24.99 | 44.703587 |
| 2 | 118.044 | not given | not given | 29.12 | 14.47 | 48.597127 |
| 3 | 192.75 | 4.76 | not given | 41.77 | 1.21 | 61.577211 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.454 | 2.79 | 1.7618 / 27.11 | element 1 |
| 2 | 44.742 | 11.52 | 1.61484 / 51.17 | element 2 |
| 3 | -302.267 | d3 | air |  |
| 4 | -191.874 | 2.22 | 1.8061 / 40.95 | element 3 |
| 5 | 92.941 | 3.54 | air |  |
| 6 | -58.921 | 1.75 | 1.691 / 54.84 | element 4 |
| 7 | 40.96 | 4.89 | 1.80518 / 25.43 | element 5 |
| 8 | -179.977 | 2.09 | air |  |
| 9 | -149.759 | 1.7 | 1.7725 / 49.66 | element 6 |
| 10 | 202.1 | d10 | air |  |
| 11 | 207.561 | 3.59 | 1.741 / 52.68 | element 7 |
| 12 | -95.254 | 0.1 | air |  |
| 13 | 52.147 | 6.75 | 1.51633 / 64.15 | element 8 |
| 14 | -60.379 | 1.99 | 1.7847 / 26.22 | element 9 |
| 15 | 156.566 | 0.32 | air |  |
| 16 | 36.682 | 4.81 | 1.51633 / 64.15 | element 10 |
| 17 | 148.45 | 29.48 | air |  |
| 18 | 72.375 | 6.66 | 1.60342 / 38.01 | element 11 |
| 19 | -76.106 | 5.1 | air |  |
| 20 | -26.885 | 1.74 | 1.7725 / 49.66 | element 12 |
| 21 | -182.444 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.36 | mm | 0.289 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 118.044 | mm | 0.472 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 192.75 | mm | 0.771 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 11.
