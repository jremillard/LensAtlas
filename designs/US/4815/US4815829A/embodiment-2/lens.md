# Zoom lens, 12 elements, 72.43 to 193.2 mm, f/3.63 to 4.77

- lens: US4815829A/embodiment-2
- source: US4815829A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.43 to 193.2
- f_number: 3.63 to 4.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 72.43 to 193.2 mm at f/3.63 to 4.77. The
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
| 1 | 72.43 | 3.63 | not given | 1.66 | 24.92 | 43.858306 |
| 2 | 118.25 | not given | not given | 29.12 | 14.46 | 48.127834 |
| 3 | 193.2 | 4.77 | not given | 41.74 | 1.5 | 61.810722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.247 | 2.75 | 1.7618 / 27.11 | element 1 |
| 2 | 44.983 | 11.22 | 1.61484 / 51.17 | element 2 |
| 3 | -317.8 | d3 | air |  |
| 4 | -223.978 | 1.93 | 1.79952 / 42.24 | element 3 |
| 5 | 108.014 | 2.59 | air |  |
| 6 | -63.567 | 1.7 | 1.713 / 53.84 | element 4 |
| 7 | 53.561 | 1.45 | air |  |
| 8 | 51.086 | 4.78 | 1.78472 / 25.68 | element 5 |
| 9 | -109.47 | 1 | air |  |
| 10 | -112.818 | 2.03 | 1.7725 / 49.66 | element 6 |
| 11 | 110.794 | d11 | air |  |
| 12 | 182.968 | 3.97 | 1.713 / 53.84 | element 7 |
| 13 | -96.002 | 0.1 | air |  |
| 14 | 49.847 | 7.56 | 1.51633 / 64.15 | element 8 |
| 15 | -65.388 | 1.88 | 1.78472 / 25.71 | element 9 |
| 16 | 151.999 | 0.3 | air |  |
| 17 | 37.734 | 5.2 | 1.51633 / 64.15 | element 10 |
| 18 | 139.1 | 29.41 | air |  |
| 19 | 71.29 | 6.97 | 1.60342 / 38.01 | element 11 |
| 20 | -86.764 | 5.09 | air |  |
| 21 | -26.785 | 1.7 | 1.7725 / 49.66 | element 12 |
| 22 | -157.126 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.43 | mm | 0.29 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 118.25 | mm | 0.473 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 193.2 | mm | 0.773 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is in the third lens group, which begins with surface 12.
